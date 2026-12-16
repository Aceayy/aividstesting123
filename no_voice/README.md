# Voice pending

These cartoons are built and rendered, but the narration is not recorded yet (ElevenLabs credits ran out on 2026-12-16).
Each folder has the video only, a copy with music only (no voice), the music only, the narration script and estimated timings.

When credits are back, for each episode:
1. Generate Liam (TX3LPaxmHKxFdv7VOQHJ, eleven_v4, one take) from `narration script.txt` into `episodes/<ep>/Liam.mp3`
   (the file there now is a silent placeholder), and write the real `timings.txt`.
2. Move the shot times in `episodes/<ep>/episode.py` to the real word timings, render, run `tools/finish.sh <ep>`.
3. Delete `no_voice/<ep>/` and add the row to the main README table.
