#!/bin/bash
# Aspera download of the 48 whole FASTQ files of fetch_prjna743078_pairs.sh (file table read from that script,
# kept in the same folder): <output folder>/raw/<ID>_<1|2>.fastq.gz with a .md5ok mark once the ENA md5 matches.
# Afterwards run KEEP_RAW=1 fetch_prjna743078_pairs.sh <output folder>: it skips the marked files, cuts fastq/
# and writes the sample sheet and MAF. Interrupted files resume; run the same command again after a stop, never
# two runs at once. ENA refused ascp 4.0.0 with every key (2026-12-07); ascp 4.4.7 with the RSA key works.
# Encrypted with aes128gcm because it authenticates the data: with -T (no encryption) 2 of the first 9 files
# arrived damaged (md5 mismatch, fine when fetched again).
#
# Usage: [ASCP=~/.aspera/sdk/ascp] [KEY=~/.aspera/sdk/aspera_bypass_rsa.pem] [JOBS=3] [RATE=100m] bash tools/cnv/fetch_prjna743078_aspera.sh <output folder>
set -euo pipefail
O=${1:?usage: fetch_prjna743078_aspera.sh <output folder>}
export ASCP=${ASCP:-$HOME/.aspera/sdk/ascp} KEY=${KEY:-$HOME/.aspera/sdk/aspera_bypass_rsa.pem} RATE=${RATE:-100m}
TABLE=$(dirname "$0")/fetch_prjna743078_pairs.sh
[ -x "$ASCP" ] && [ -r "$KEY" ] && [ -r "$TABLE" ] || { echo "ERROR: ascp, key or fetch_prjna743078_pairs.sh not found" >&2; exit 1; }
mkdir -p "$O/raw"
get() {
	w=$1; u=$2; m=$3; b=$(basename "$w")
	[ -s "$w.md5ok" ] && return 0
	for attempt in $(seq 1 20); do
		echo "$(date '+%F %T') start $b (attempt $attempt)"
		[ -s "$w" ] || "$ASCP" -q -c aes128gcm -k 1 -l "$RATE" -P 33001 -i "$KEY" "era-fasp@fasp.sra.ebi.ac.uk:$u" "$w" < /dev/null || true
		if [ -s "$w" ]; then
			if echo "$m  $w" | md5sum -c --status -; then echo ok > "$w.md5ok"; echo "$(date '+%F %T') md5ok $b"; return 0; fi
			echo "md5 mismatch $b: fetching again"; rm -f "$w"
		fi
		sleep 30
	done
	echo "FAILED $b after 20 attempts (run again)"; return 1
}
export -f get
awk -v o="$O" '/^C[0-9][0-9]_[TN] SRR/ {for (r = 1; r <= 2; r++) {u = $(4 + 2 * r); sub(/^[^\/]*\//, "", u); print o "/raw/" $1 "_" r ".fastq.gz", u, $(5 + 2 * r)}}' "$TABLE" |
	xargs -P "${JOBS:-3}" -L 1 bash -c 'get "$0" "$1" "$2"' || { echo "some files failed: run the same command again" >&2; exit 1; }
echo "all 48 whole files downloaded and checked"
