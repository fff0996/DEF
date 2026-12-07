#!/bin/bash
# Public example input for the Somatic_Copy_Number_Variation_Pipeline with mutations in the oncoprint: whole-exome FASTQ of
# 12 cutaneous squamous cell carcinoma (cSCC) tumor-normal pairs from SRA BioProject PRJNA743078 (GEO
# GSE179296; open access, ENA mirror, no login). Study: Lee CS et al., "Mutant collagen COL11A1 enhances
# cancerous invasion", Oncogene 2021, PMC8566234 (CC BY). Capture: Agilent SureSelect Human All Exon V5
# (51 Mb), HiSeq 2x100. GEO also gives the somatic mutations of all 33 patients as a GRCh38 MAF-style table
# (GSE179296_mutations.txt.gz: Hugo_Symbol, Variant_Classification, ..., patient).
#
# Choice of the 12 pairs (fixed before any CNV result was seen, 2026-11-23): of the 33 pairs, tumors with
# fewer than 500 published somatic mutations were left out as a sign of low tumor content (1004, 1013,
# 1014, 1030: 214, 150, 297, 437 mutations); of the rest, the 12 with the most tumor sequence (base count).
# They are renamed C01-C12 (C01 = most tumor sequence); _T = tumor, _N = matched normal.
# GEO sample -> MAF patient: Sample 10xx Tumor = T<id>, Normal = CTR<id>, MAF patient<id> (GEO descriptions).
#
# Each FASTQ is cut to its first PAIRS read pairs while streaming (default 20,000,000; every selected file
# holds more, 26-67 M pairs). Read order in a FASTQ is unrelated to genome position, so this is effectively a
# random subsample, and R1 and R2 keep the same reads. A cut stream cannot resume: a dropped transfer is
# started again (up to 10 attempts) and the read count is checked. PAIRS=0 downloads whole files with md5
# checks and resume instead.
#
# Writes <output folder>/fastq/<ID>_1.fastq.gz and _2.fastq.gz, sample_data.csv (SampleID,NormalID,Sex;
# Sex empty = inferred by cnvkit_call), mutations.maf (the 12 tumors, Tumor_Sample_Barcode = C01_T ...;
# input maf of cnv_summary), SOURCE.tsv (ID -> SRA run, GEO sample number, MAF patient).
# Next step on CLOSHA: fastp -> bwa_mem (GRCh38) -> SAMtools_sort -> GATK_MarkDuplicates, then the CNV
# pipeline. The target BED (SureSelect V5 on hg38) is prepared separately.
#
# KEEP_RAW=1 (recommended, 176 GB): whole files go to <output folder>/raw with md5 checks and resume, and the
# fastq/ files are cut from them.
#
# Usage: [KEEP_RAW=1] [PAIRS=20000000] [JOBS=6] bash tools/cnv/fetch_prjna743078_pairs.sh <output folder>
set -euo pipefail
O=${1:?usage: fetch_prjna743078_pairs.sh <output folder>}
KEEP_RAW=${KEEP_RAW:-0}
mkdir -p "$O/fastq"
[ "$KEEP_RAW" = 1 ] && mkdir -p "$O/raw"
ENA_HOST=${ENA_HOST:-ftp.ebi.ac.uk}   # same files as ftp.sra.ebi.ac.uk; the CLOSHA login node resolves only this one
PAIRS=${PAIRS:-20000000}
JOBS=${JOBS:-6}
GEO_MAF=https://ftp.ncbi.nlm.nih.gov/geo/series/GSE179nnn/GSE179296/suppl/GSE179296_mutations.txt.gz
# ID  SRA_run  GEO_sample  MAF_patient  read_pairs  read1_url  read1_md5  read2_url  read2_md5
TABLE="
C01_T SRR15017175 1028 patient514 67356965 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/075/SRR15017175/SRR15017175_1.fastq.gz 3e0ddb6fb8eb7064074c0bdb6c929826 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/075/SRR15017175/SRR15017175_2.fastq.gz 6540a59adab2ceecc4c714320914db82
C01_N SRR15017174 1028 patient514 31035297 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/074/SRR15017174/SRR15017174_1.fastq.gz 18dd374a07980d55a67e44cb5d4f7397 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/074/SRR15017174/SRR15017174_2.fastq.gz d535117f02b5ac8119abd3dd9d2022ed
C02_T SRR15017163 1022 patient505 61187646 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/063/SRR15017163/SRR15017163_1.fastq.gz 994a0fad0cc7641a43b38250738f6688 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/063/SRR15017163/SRR15017163_2.fastq.gz 9bf50e3f491bcb9e51a54458989d8299
C02_N SRR15017162 1022 patient505 32404878 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/062/SRR15017162/SRR15017162_1.fastq.gz a9c121e93390cba6a89fe28b542f92f7 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/062/SRR15017162/SRR15017162_2.fastq.gz 7050550e57780f6b76318d8c3c26b6a2
C03_T SRR15017177 1029 patient515 59451874 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/077/SRR15017177/SRR15017177_1.fastq.gz e45366dd5299500ce83be774beb090cf ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/077/SRR15017177/SRR15017177_2.fastq.gz 01bcf2e0689b1cd3e3a6cd6cf21f6539
C03_N SRR15017176 1029 patient515 27068392 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/076/SRR15017176/SRR15017176_1.fastq.gz 2c873af9391d4952299c8755616d98bb ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/076/SRR15017176/SRR15017176_2.fastq.gz e34d48b6fef8d50b9aabbf7bc71b56c6
C04_T SRR15017153 1017 patient253 59336349 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/053/SRR15017153/SRR15017153_1.fastq.gz f46f73f4de1ae94a387e09d5f866dbce ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/053/SRR15017153/SRR15017153_2.fastq.gz ea244e13e55d0d830606fd25945e3028
C04_N SRR15017152 1017 patient253 28270951 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/052/SRR15017152/SRR15017152_1.fastq.gz 57aabfe9fa632a75da9275175b9d28c5 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/052/SRR15017152/SRR15017152_2.fastq.gz 3f920023ca3d61fefa96f8dd427d8e8c
C05_T SRR15017159 1020 patient502 58844323 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/059/SRR15017159/SRR15017159_1.fastq.gz 2cfc9a54b1b7e81ed32961b77c89c189 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/059/SRR15017159/SRR15017159_2.fastq.gz bda6e48b3603236240f3fdc1b15a557e
C05_N SRR15017158 1020 patient502 31122400 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/058/SRR15017158/SRR15017158_1.fastq.gz 6569300c227ca5a6896fdb715a20a1f1 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/058/SRR15017158/SRR15017158_2.fastq.gz 6b5c024d03fbf55bebc3784275b6c213
C06_T SRR15017161 1021 patient503 58502006 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/061/SRR15017161/SRR15017161_1.fastq.gz c9f87b097c5ea71daad8d4cc84efe4a6 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/061/SRR15017161/SRR15017161_2.fastq.gz daa44af9cf9102d7092393ea94814556
C06_N SRR15017160 1021 patient503 27305675 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/060/SRR15017160/SRR15017160_1.fastq.gz 04ca3da4f3c5427fcfdec36905073f74 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/060/SRR15017160/SRR15017160_2.fastq.gz ca3f20e1b248190d7cd3f430c07cb57a
C07_T SRR15017135 1008 patient203 57364035 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/035/SRR15017135/SRR15017135_1.fastq.gz 1b886522ff17ebfb618637588c4cd246 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/035/SRR15017135/SRR15017135_2.fastq.gz 5a6874efbbd9223cdaebfa3d976cddba
C07_N SRR15017134 1008 patient203 27087017 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/034/SRR15017134/SRR15017134_1.fastq.gz 270fd89de4e152fc78760a889846246e ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/034/SRR15017134/SRR15017134_2.fastq.gz e633cfd9176aa6aadfa661c85bb1cc92
C08_T SRR15017143 1012 patient247 56332355 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/043/SRR15017143/SRR15017143_1.fastq.gz 4b02f29ed19de8fcfe31b4b2a9ee3929 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/043/SRR15017143/SRR15017143_2.fastq.gz af3b3257d042c0a397f8fae090065bcb
C08_N SRR15017142 1012 patient247 30674197 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/042/SRR15017142/SRR15017142_1.fastq.gz 251d80c2aaffa37d72355afd53c724d8 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/042/SRR15017142/SRR15017142_2.fastq.gz b516078855ff5b385fd9547afd9494ec
C09_T SRR15017167 1024 patient508 55330481 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/067/SRR15017167/SRR15017167_1.fastq.gz f598eb65a56daafb69d11651e9090bf6 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/067/SRR15017167/SRR15017167_2.fastq.gz 47b48a12f66521f48bd2e5c822a2e39b
C09_N SRR15017166 1024 patient508 26281518 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/066/SRR15017166/SRR15017166_1.fastq.gz 5cc1baa0d54ada026e265e5a54655f96 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/066/SRR15017166/SRR15017166_2.fastq.gz 222b60d0a61ec26a619fd59a788898df
C10_T SRR15017157 1019 patient501 55078366 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/057/SRR15017157/SRR15017157_1.fastq.gz b38df7223d7d262a6549e769c67cb3a5 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/057/SRR15017157/SRR15017157_2.fastq.gz 4862166e37bb49331f1dddcff27e06f0
C10_N SRR15017156 1019 patient501 29546556 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/056/SRR15017156/SRR15017156_1.fastq.gz 131834682b4a1f0ac32b7051502fb0de ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/056/SRR15017156/SRR15017156_2.fastq.gz 960ead9cebd5f6fd5b3cce1c67d41744
C11_T SRR15017149 1015 patient251 54969680 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/049/SRR15017149/SRR15017149_1.fastq.gz 259e51ca6e7f991f69bb2325afec4a3e ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/049/SRR15017149/SRR15017149_2.fastq.gz a52aa1f2fd36512342e9ebf16b5c33b4
C11_N SRR15017148 1015 patient251 27243124 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/048/SRR15017148/SRR15017148_1.fastq.gz 414f9e8aff5d87d04261970fe631598c ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/048/SRR15017148/SRR15017148_2.fastq.gz 0dafb9e050c880be321037baa94adc07
C12_T SRR15017169 1025 patient509 54569800 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/069/SRR15017169/SRR15017169_1.fastq.gz 2525b86ba9f22e4e3acce9ec29a6a867 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/069/SRR15017169/SRR15017169_2.fastq.gz 64d55f895bda9d5c07a8024d56c4cfd1
C12_N SRR15017168 1025 patient509 31111029 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/068/SRR15017168/SRR15017168_1.fastq.gz 1ee522343b5e90f64743712cfbfb3d59 ftp.sra.ebi.ac.uk/vol1/fastq/SRR150/068/SRR15017168/SRR15017168_2.fastq.gz 94bc6532a3dde50f0a99025271cecc9d
"
printf 'ID\tSRA_run\tGEO_sample\tMAF_patient\n' > "$O/SOURCE.tsv"
echo "$TABLE" | while read -r id run geo pat np u1 m1 u2 m2; do
	[ -n "$id" ] || continue
	printf '%s\t%s\t%s\t%s\n' "$id" "$run" "$geo" "$pat" >> "$O/SOURCE.tsv"
	echo "$O/fastq/${id}_1.fastq.gz ${u1#*/} $m1 $PAIRS"
	echo "$O/fastq/${id}_2.fastq.gz ${u2#*/} $m2 $PAIRS"
done > "$O/files.txt"
export ENA_HOST KEEP_RAW
# Count the intact reads of a gzipped ENA FASTQ: every record must be @<run>.<i> with i = 1, 2, 3 ... in order,
# a '+' line and a quality line as long as the sequence. Prints the count, or -1 at the first broken record.
# Bytes damaged during the transfer garble a stretch of the decompressed text, gzip often carries on, and a cut
# stream never reaches its CRC, so a line count alone does not see it (2026-12-07: 11 of 46 files). Damage of a
# few bases inside a record still passes; only whole files with md5 (KEEP_RAW=1 or PAIRS=0) rule that out.
fq_check() {
	gzip -dc "$1" 2>/dev/null | awk '
		NR % 4 == 1 { i++; n = $1; sub(/^@[^.]*\./, "", n); if ($0 !~ /^@/ || n != i) { print -1; bad = 1; exit } }
		NR % 4 == 2 { len = length($0) }
		NR % 4 == 3 && !/^\+/ { print -1; bad = 1; exit }
		NR % 4 == 0 && length($0) != len { print -1; bad = 1; exit }
		END { if (!bad) print (NR % 4 ? -1 : NR / 4) }'
}
export -f fq_check
# Whole file with resume, accepted only when its md5 is the one ENA lists
fetch_whole() {
	local w=$1 u=$2 m=$3 attempt
	[ -s "$w.md5ok" ] && return 0
	for attempt in $(seq 1 30); do
		echo "start $(basename "$w") (whole file, attempt $attempt)"
		if curl -sS -fL -C - --retry 5 --retry-delay 20 -o "$w" "https://$ENA_HOST/$u"; then got=all; else got=part; fi
		# also checked after a failed call: resuming a file that is already complete is an error for curl
		if [ -s "$w" ] && echo "$m  $w" | md5sum -c --status -; then echo ok > "$w.md5ok"; echo "md5ok $(basename "$w")"; return 0; fi
		if [ "$got" = all ]; then echo "md5 mismatch $(basename "$w") (attempt $attempt): fetching again"; rm -f "$w"
		else echo "interrupted $(basename "$w") (attempt $attempt): resuming in 30 s"; fi
		sleep 30
	done
	echo "FAILED download $(basename "$w") after 30 attempts (run again)"; return 1
}
export -f fetch_whole
fetch_one() {
	f=$1; u=$2; m=$3; n=$4
	if [ "$n" -gt 0 ] && [ "$KEEP_RAW" = 1 ]; then
		w=$(dirname "$(dirname "$f")")/raw/$(basename "$f")
		fetch_whole "$w" "$u" "$m" || return 1
		[ -s "$f.subok" ] && return 0
		( set +o pipefail; gzip -dc "$w" 2>/dev/null | head -n $((4 * n)) | gzip -1 > "$f.part" )
		got=$(fq_check "$f.part")
		if [ "$got" -eq "$n" ]; then mv "$f.part" "$f"; echo "$n reads" > "$f.subok"; echo "done  $(basename "$f")"; return 0; fi
		echo "FAILED cut $(basename "$f") ($got of $n reads; disk full?)"; rm -f "$f.part"; return 1
	fi
	if [ "$n" -gt 0 ]; then
		[ -s "$f.subok" ] && return 0
		for attempt in $(seq 1 10); do
			echo "start $(basename "$f") (first $n read pairs, attempt $attempt)"
			( set +o pipefail; curl -sS -fL "https://$ENA_HOST/$u" 2>/dev/null | gzip -dc 2>/dev/null |
				head -n $((4 * n)) | gzip -1 > "$f.part" )
			got=$(fq_check "$f.part")
			if [ "$got" -eq "$n" ]; then mv "$f.part" "$f"; echo "$n reads" > "$f.subok"; echo "done  $(basename "$f")"; return 0; fi
			echo "short $(basename "$f") ($got of $n reads): starting again in 30 s"; rm -f "$f.part"; sleep 30
		done
		echo "FAILED $(basename "$f") after 10 attempts (run again)"; return 1
	fi
	fetch_whole "$f" "$u" "$m"
}
export -f fetch_one
status=0
xargs -P "$JOBS" -L 1 bash -c 'fetch_one "$0" "$1" "$2" "$3"' < "$O/files.txt" || status=1

# Sample sheet (Sex empty: cnvkit_call infers it from coverage)
{ echo "SampleID,NormalID,Sex"; for i in $(seq -w 1 12); do echo "C${i}_T,C${i}_N,"; done; } > "$O/sample_data.csv"

# Somatic mutations of the 12 tumors as a MAF for cnv_summary (Tumor_Sample_Barcode added in front)
curl -sS -fL --retry 5 -o "$O/GSE179296_mutations.txt.gz" "$GEO_MAF"
awk -F'\t' 'NR>1 && $1 ~ /_T$/ {print $4"\t"$1}' "$O/SOURCE.tsv" > "$O/.maf_ids"
gzip -dc "$O/GSE179296_mutations.txt.gz" | awk -F'\t' -v OFS='\t' '
	NR==FNR {id[$1]=$2; next}
	FNR==1 {for (i=1;i<=NF;i++) if ($i=="patient") pc=i; print "Tumor_Sample_Barcode", $0; next}
	($pc in id) {print id[$pc], $0}' "$O/.maf_ids" - > "$O/mutations.maf"
rm -f "$O/.maf_ids"
echo "mutations.maf: $(($(wc -l < "$O/mutations.maf") - 1)) mutations of $(cut -f1 "$O/mutations.maf" | tail -n +2 | sort -u | wc -l) tumors"
ls -lh "$O/fastq"
[ "$status" = 0 ] || { echo "some files failed: run the same command again" >&2; exit 1; }
echo "all files downloaded and checked"
