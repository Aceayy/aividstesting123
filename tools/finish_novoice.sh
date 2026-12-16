#!/bin/bash
# usage: tools/finish_novoice.sh <episode_folder_name>   copies a no-voice render into no_voice/<ep>/ (voice is added later)
set -e; cd "$(dirname "$0")/.."; EP=$1; O=episodes/$EP/out; F=no_voice/$EP
rm -rf "$F"; mkdir -p "$F"
for f in "$O"/*"video only.mp4"; do cp "$f" "$F/"; done
for f in "$O"/*.mp4; do case "$f" in *"video only"*) ;; *) cp "$f" "$F/$(basename "$f" .mp4) - music only, no voice.mp4";; esac; done
cp "$O/music.wav" "$F/music only.wav"
cp episodes/$EP/script.txt "$F/narration script.txt"
cp episodes/$EP/timings_est.txt "$F/estimated timings.txt"
cp "$O/check.jpg" "$F/contact sheet.jpg" 2>/dev/null || true
ls "$F"
