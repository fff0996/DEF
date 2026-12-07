#!/bin/bash
# FluoCLIP module 1: prepare fluorescence microscopy images (or single channels) for focus quality scoring.
# Calls fluoclip-preprocess of the developers (Ewha CVLab) unchanged.
#
# Usage:
#   bash fluoclip_prepare.1.0.sh input_dir="..." output_dir="..." [stain=""] [channel_map=""]
#
# Arguments:
#   input_dir    (required) - Folder of images (png, jpg, tif), with sample_sheet.csv unless stain or channel_map is set
#   output_dir   (required) - Output folder
#   stain        (optional) - One stain for all images: Alexa-488, Hoechst-34580, Alexa-647 or Cy3, default: empty
#   channel_map  (optional) - Stain of each channel, the same for all images, default: empty
#                             (R=Alexa-647,G=Alexa-488,B=Hoechst-34580 or, for OME-TIFF, C0=Alexa-488,C1=Cy3)
#
# sample_sheet.csv (UTF-8): sample_id, image_path (relative to input_dir), stain and, to score one channel, channel.
# Give exactly one of sample_sheet.csv, stain and channel_map.
#
# Outputs: manifest.csv, images/<sample_id>.png (input of fluoclip_inference)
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
		input_dir|output_dir|stain|channel_map) declare "$key=$value" ;;
		*) error_msg "Unknown parameter: $key"; exit 1 ;;
	esac
done
for key in input_dir output_dir; do
	if [[ -z "${!key:-}" ]]; then error_msg "Required parameter '$key' is missing"; exit 1; fi
done
stain="${stain:-}"
channel_map="${channel_map:-}"

for cmd in fluoclip-preprocess python3 tee find xargs realpath; do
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
sources=0
[[ -f "$input_dir/sample_sheet.csv" ]] && sources=$((sources + 1))
[[ -n "$stain" ]] && sources=$((sources + 1))
[[ -n "$channel_map" ]] && sources=$((sources + 1))
if [[ "$sources" -eq 0 ]]; then
	error_msg "no stain information: put sample_sheet.csv in input_dir, or set stain or channel_map"; exit 1
elif [[ "$sources" -gt 1 ]]; then
	error_msg "use only one of sample_sheet.csv (in input_dir), stain and channel_map"; exit 1
fi

# ---- output folder and logs
mkdir -p "$output_dir/logs" || { error_msg "cannot create output_dir: $output_dir"; exit 1; }
find "$output_dir" -mindepth 1 -maxdepth 1 ! -name "logs" -print0 | xargs -0 -r rm -rf
stamp="$(date '+%Y%m%d_%H%M%S')_$$"
log_file="$output_dir/logs/$stamp.log"
err_file="$output_dir/logs/$stamp.error.log"
: > "$err_file"
log()  { echo "$*" | tee -a "$log_file"; }
fail() { echo "Error: $*" | tee -a "$err_file" >&2; exit 1; }

log "############################## fluoclip_prepare"
log "Log files: $log_file (stdout), $err_file (stderr)"
log "Start time: $(date '+%Y-%m-%d %H:%M:%S')"
log ""
log "parameters:"
log "  input_dir   = $input_dir"
log "  output_dir  = $output_dir"
log "  stain       = ${stain:-(not set)}"
log "  channel_map = ${channel_map:-(not set)}"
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

args=(--input-dir "$input_dir" --output-dir "$output_dir")
[[ -n "$stain" ]] && args+=("--stain=$stain")
[[ -n "$channel_map" ]] && args+=("--channel-map=$channel_map")
run_tool fluoclip-preprocess "${args[@]}"

# ---- check the result
rows="$(python3 -c 'import csv, sys; print(sum(1 for _ in csv.DictReader(open(sys.argv[1], encoding="utf-8"))))' "$output_dir/manifest.csv" 2>> "$err_file")" || fail "manifest.csv was not written"
images="$(find "$output_dir/images" -name "*.png" | wc -l)"
[[ "$rows" -gt 0 && "$rows" -eq "$images" ]] || fail "manifest.csv has $rows rows but $images images were written"
log ""
log "############################## Summary"
log "Prepared images: $images"
log "############################## Done"
log "Results: $output_dir/manifest.csv, $output_dir/images"
log "End time: $(date '+%Y-%m-%d %H:%M:%S')"
