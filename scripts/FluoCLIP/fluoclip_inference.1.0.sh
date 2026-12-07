#!/bin/bash
# FluoCLIP module 2 (GPU): predict the focus rank, 0 (sharpest) to 9 (most blurred), of each prepared image.
# Calls fluoclip-infer of the developers (Ewha CVLab) unchanged. One NVIDIA GPU is needed.
#
# Usage:
#   bash fluoclip_inference.1.0.sh input_dir="..." output_dir="..." checkpoint="..." [batch_size="16"]
#
# Arguments:
#   input_dir   (required) - Output folder of fluoclip_prepare
#   output_dir  (required) - Output folder
#   checkpoint  (required) - fluoclip_best.ckpt of the developers (its SHA-256 is checked; other models are refused)
#   batch_size  (optional) - Images scored at a time, default: 16
#
# Outputs: scores.json, manifest.csv (input of fluoclip_report)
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
		input_dir|output_dir|checkpoint|batch_size) declare "$key=$value" ;;
		*) error_msg "Unknown parameter: $key"; exit 1 ;;
	esac
done
for key in input_dir output_dir checkpoint; do
	if [[ -z "${!key:-}" ]]; then error_msg "Required parameter '$key' is missing"; exit 1; fi
done
batch_size="${batch_size:-16}"

for cmd in fluoclip-infer python3 tee find xargs realpath; do
	command -v "$cmd" > /dev/null || { error_msg "required command not found in PATH: $cmd"; exit 1; }
done
[[ -d "$input_dir" ]] || { error_msg "input_dir not found: $input_dir"; exit 1; }
input_dir="$(realpath "$input_dir")"
output_dir="$(realpath -m "$output_dir")"
[[ "$output_dir" != "/" ]] || { error_msg "output_dir must not be /"; exit 1; }
# The previous results in output_dir are removed, so no input may be inside it.
for path in "$input_dir" "$(realpath -m "$checkpoint")"; do
	if [[ "$path/" == "$output_dir/"* ]]; then
		error_msg "input is inside output_dir, which is emptied on each run: $path"; exit 1
	fi
done
[[ -f "$checkpoint" ]] || { error_msg "checkpoint not found: $checkpoint"; exit 1; }
checkpoint="$(realpath "$checkpoint")"
[[ -f "$input_dir/manifest.csv" ]] || { error_msg "manifest.csv not found in input_dir (use the output folder of fluoclip_prepare): $input_dir"; exit 1; }
[[ "$batch_size" =~ ^[1-9][0-9]*$ ]] || { error_msg "batch_size must be a positive integer: $batch_size"; exit 1; }

# ---- output folder and logs
mkdir -p "$output_dir/logs" || { error_msg "cannot create output_dir: $output_dir"; exit 1; }
find "$output_dir" -mindepth 1 -maxdepth 1 ! -name "logs" -print0 | xargs -0 -r rm -rf
stamp="$(date '+%Y%m%d_%H%M%S')_$$"
log_file="$output_dir/logs/$stamp.log"
err_file="$output_dir/logs/$stamp.error.log"
: > "$err_file"
log()  { echo "$*" | tee -a "$log_file"; }
fail() { echo "Error: $*" | tee -a "$err_file" >&2; exit 1; }

log "############################## fluoclip_inference"
log "Log files: $log_file (stdout), $err_file (stderr)"
log "Start time: $(date '+%Y-%m-%d %H:%M:%S')"
log ""
log "parameters:"
log "  input_dir  = $input_dir"
log "  output_dir = $output_dir"
log "  checkpoint = $checkpoint"
log "  batch_size = $batch_size"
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

# matplotlib and torch keep their cache inside output_dir during the run
export MPLCONFIGDIR="$output_dir/.cache/matplotlib" XDG_CACHE_HOME="$output_dir/.cache"
mkdir -p "$MPLCONFIGDIR"
run_tool fluoclip-infer --input-dir "$input_dir" --output-dir "$output_dir" --checkpoint "$checkpoint" --batch-size "$batch_size"
rm -rf "$output_dir/.cache"

# ---- check the result
counts="$(python3 -c 'import csv, json, sys; d = sys.argv[1]; print(sum(1 for _ in csv.DictReader(open(d + "/manifest.csv", encoding="utf-8"))), len(json.load(open(d + "/scores.json"))))' "$output_dir" 2>> "$err_file")" || fail "scores.json or manifest.csv was not written"
[[ "${counts% *}" -gt 0 && "${counts% *}" -eq "${counts#* }" ]] || fail "manifest.csv has ${counts% *} images but scores.json has ${counts#* }"
log ""
log "############################## Summary"
log "Scored images: ${counts#* }"
log "############################## Done"
log "Results: $output_dir/scores.json"
log "End time: $(date '+%Y-%m-%d %H:%M:%S')"
