#!/bin/bash
# usage: tools/finish.sh <episode_folder_name>   copies out/ into finished/<ep>/ with clear names
set -e; cd "$(dirname "$0")/.."; EP=$1; O=episodes/$EP/out; F=finished/$EP
rm -rf "$F"; mkdir -p "$F"
for f in "$O"/*.mp4 "$O"/*.m4a; do cp "$f" "$F/"; done
cp "$O/narration.wav" "$F/voice only (ElevenLabs Liam).wav"
cp "$O/music.wav" "$F/music only.wav"
cp "$O/check.jpg" "$F/contact sheet.jpg" 2>/dev/null || true
ls "$F"
