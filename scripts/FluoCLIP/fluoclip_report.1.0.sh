#!/bin/bash
# FluoCLIP module 3: focus quality table, Good (rank 0-2), Moderate (3-5) or Bad (6-9) for each image or channel.
# Calls fluoclip-visualize of the developers (Ewha CVLab) unchanged.
#
# Usage:
#   bash fluoclip_report.1.0.sh input_dir="..." output_dir="..."
#
# Arguments:
#   input_dir   (required) - Output folder of fluoclip_inference
#   output_dir  (required) - Output folder
#
# Outputs: results.csv (Image, Stain, Result)
# Logs (output_dir/logs): <time>_<pid>.log holds the progress, <time>_<pid>.error.log the messages of the tool.
# Everything else in output_dir is removed at the start of a run.
#
set -u
set -o pipefail

error_msg() { echo "Error: $*" >&2; }

# ---- arguments (key=value)
for arg in "$@"; do
	if [[ "$arg" != *=* ]]; then
		error_msg "Invalid argument format: $arg (must be key=value format)"; exit 1
	fi
	key="${arg%%=*}"; value="${arg#*=}"
	value="${value%\"}"; value="${value#\"}"; value="${value%\'}"; value="${value#\'}"
	case "$key" in
		input_dir|output_dir) declare "$key=$value" ;;
		*) error_msg "Unknown parameter: $key"; exit 1 ;;
	esac
done
for key in input_dir output_dir; do
	if [[ -z "${!key:-}" ]]; then error_msg "Required parameter '$key' is missing"; exit 1; fi
done

for cmd in fluoclip-visualize python3 tee find xargs realpath; do
	command -v "$cmd" > /dev/null || { error_msg "required command not found in PATH: $cmd"; exit 1; }
done
[[ -d "$input_dir" ]] || { error_msg "input_dir not found: $input_dir"; exit 1; }
input_dir="$(realpath "$input_dir")"
output_dir="$(realpath -m "$output_dir")"
[[ "$output_dir" != "/" ]] || { error_msg "output_dir must not be /"; exit 1; }
# The previous results in output_dir are removed, so no input may be inside it.
for path in "$input_dir"; do
	if [[ "$path/" == "$output_dir/"* ]]; then
		error_msg "input is inside output_dir, which is emptied on each run: $path"; exit 1
	fi
done
for name in manifest.csv scores.json; do
	[[ -f "$input_dir/$name" ]] || { error_msg "$name not found in input_dir (use the output folder of fluoclip_inference): $input_dir"; exit 1; }
done

# ---- output folder and logs
mkdir -p "$output_dir/logs" || { error_msg "cannot create output_dir: $output_dir"; exit 1; }
find "$output_dir" -mindepth 1 -maxdepth 1 ! -name "logs" -print0 | xargs -0 -r rm -rf
stamp="$(date '+%Y%m%d_%H%M%S')_$$"
log_file="$output_dir/logs/$stamp.log"
err_file="$output_dir/logs/$stamp.error.log"
: > "$err_file"
log()  { echo "$*" | tee -a "$log_file"; }
fail() { echo "Error: $*" | tee -a "$err_file" >&2; exit 1; }

log "############################## fluoclip_report"
log "Log files: $log_file (stdout), $err_file (stderr)"
log "Start time: $(date '+%Y-%m-%d %H:%M:%S')"
log ""
log "parameters:"
log "  input_dir  = $input_dir"
log "  output_dir = $output_dir"
log ""

# ---- run the developers' command
# Its stderr goes to the .error.log: notices of a normal run must not mark the job as failed on the
# platform. When the command fails, the last lines (the cause) are printed on stderr.
run_tool() {
	log "Command: $*"
	"$@" 2>> "$err_file" | tee -a "$log_file"
	local code="${PIPESTATUS[0]}"
	if [[ "$code" -ne 0 ]]; then
		grep -v '^[[:space:]]*$' "$err_file" | tail -n 5 | cut -c1-500 >&2
		[[ "$code" -ne 137 ]] || fail "$1 was stopped by the system (status 137), usually out of memory"
		fail "$1 failed (status $code): $(grep -v '^[[:space:]]*$' "$err_file" | tail -n 1 | cut -c1-500)"
	fi
}

run_tool fluoclip-visualize --input-dir "$input_dir" --output-dir "$output_dir"

# ---- check the result
counts="$(python3 -c 'import collections, csv, sys; c = collections.Counter(r["Result"] for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"))); assert c, "results.csv is empty"; print("Good %d, Moderate %d, Bad %d, total %d" % (c["Good"], c["Moderate"], c["Bad"], sum(c.values())))' "$output_dir/results.csv" 2>> "$err_file")" || fail "results.csv was not written or is empty"
log ""
log "############################## Summary"
log "$counts"
log "############################## Done"
log "Results: $output_dir/results.csv"
log "End time: $(date '+%Y-%m-%d %H:%M:%S')"
