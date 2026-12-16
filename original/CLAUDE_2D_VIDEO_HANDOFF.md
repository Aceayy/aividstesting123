# Reproduce and extend the 2D animated Shorts

Work in C:/Users/ye969/OneDrive/Documents/ChatGPT/Shorts 2.

These videos were drawn and animated with Python, Pillow and FFmpeg. The actual 2D production code lives in never-turned-in/ and group-project/. The What If engine folders contain an older 3D migration project and were not used to render these cartoons.

## Creative direction

Make short, funny cartoons that someone naturally sends to a friend they recognize in the situation. The group-project script is the strongest approved example. Use a clear setup, escalating specific behavior, visual jokes throughout and a short punchline. Do not add "send this to your friend." The channel can cover subjects beyond school.

The user prefers a consistent original 2D cartoon appearance, bright colors, thick dark outlines, readable expressions and vertical composition. Keep characters acting through the joke with arm movements, gaze changes, poses, blinks and reactions.

## Source files

| File | Purpose |
|---|---|
| never-turned-in/cartoon.py | Complete 2D drawing helpers, student character, classroom, phone texts, grade graph, principal scene and restaurant ending |
| never-turned-in/sync.py | Maps the original animation timeline to the measured Liam voice timings and renders the voiced no-work video |
| never-turned-in/Liam-take1.mp3 | Existing ElevenLabs narration for that episode |
| never-turned-in/music.py | Extends Sneak Mode and mixes it with the voiced no-work video |
| never-turned-in/No Work - Instagram Reel.mp4 | Published version with narration, music and additional room for Reel overlays |
| group-project/short.py | Second cartoon with four characters, laptop work, font change, presentation, teacher and final slide |
| group-project/Liam-take1.mp3 | Existing narration for the group-project episode |
| group-project/choices.py | Synthesizes four original instrumental demos, including the two approved music styles |
| group-project/choices/2 - Sneak Mode.wav | Approved mischievous comedy instrumental preview |
| group-project/choices/4 - Extra Life.wav | Approved energetic retro game instrumental preview |
| group-project/Group Project.mp4 | Voice-only group-project export |
| group-project/Group Project - Music.mp4 | Earlier group-project music export using Class Clown. New music should follow the two approved choices |

The scripts are episode implementations. Reuse their helpers and assets, then write fresh scene choreography and timing for the next premise.

## How the animation works

1. Each frame is a Pillow RGB image. The drawing code uses a logical 540 by 960 canvas with K=2, producing 1080 by 1920 pixels.
2. The helpers draw rounded rectangles, ellipses, polygons, thick lines, sampled quadratic curves and text. Colors, proportions and outlines create the consistent cartoon look.
3. tr(x,y,s), xy() and w() translate and scale the drawing coordinates. Each character is drawn procedurally from those shapes.
4. actor() draws legs, shoes, torso, sleeves, hands, head, ears, hair and facial features. Hands take local coordinate pairs. Arm paths connect shoulder, elbow and hand. Changing those points over time produces gestures.
5. Facial states include smile, flat, sad, shock and squint. The group-project version adds sleeping eyes, alternate cast colors, glasses and a simple animated mouth for talking. The mouth animation is not phoneme-aligned lip sync.
6. Motion comes from functions of time. ease() provides smooth acceleration and deceleration. pop() adds overshoot. Sine waves produce breathing, blinks, flailing and small reaction movements. Props and interface elements enter using the same functions.
7. frame(t) selects the current scene and returns a completed image. Draw order determines what covers what. Check that hands, props and speech bubbles leave faces readable.
8. Render at native 24 FPS. Pipe each image's RGB bytes into FFmpeg stdin. There are no image-generation calls or paid video-generation calls in this rendering method.

## Narration and timing

Use the available ElevenLabs Liam voice, identified as "Liam - Energetic, Social Media Creator." The verified voice ID used in these episodes is TX3LPaxmHKxFdv7VOQHJ. Existing takes can be reused without generating new speech.

The original generation used eleven_v4 with inline performance directions such as [curious], [incredulous], [sarcastic] and [deadpan]. The connected generation tool did not expose the proposed stability, similarity or style sliders, so those numeric settings were not applied.

The finished mix applies 1.15x speech speed locally with FFmpeg atempo=1.15. It normalizes narration with loudnorm=I=-16:TP=-1.5:LRA=7 and outputs 48 kHz audio. Keep a small initial delay where useful for the first image.

For a new episode, generate narration early, measure its duration and use real word timings to place the visual jokes. Preserve deliberate pauses. Do not force every script into the existing frame count.

For no-work, sync.py linearly maps narration time to the original 25-second animation timeline with a list of key time pairs. For group-project, the scene boundaries were authored directly against the original narration timestamps. It evaluates frame(max(0, output_time - 0.1) * 1.15).

The completed exports are about 26.75 seconds for no-work and 26.92 seconds for group-project.

## Background music

Choose Sneak Mode for mischievous, awkward or deadpan comedy. Choose Extra Life for fast action or playful chaos. The user approved these two as defaults for future videos.

The music was composed directly in NumPy. The scripts synthesize plucked bass, wood tones, keyboard tones, reed tones, retro chip tones and percussion using oscillators, harmonics, seeded noise and amplitude envelopes. They sequence notes against a beat clock and write stereo PCM WAV files.

Use the arrangement patterns in choices.py to extend the music to the episode duration. The WAV previews contain music only. The MP3 previews contain dialogue from a previous video, so do not use those as clean music stems.

Keep narration clearly above the bed. The Sneak Mode mix was measured around -28.1 LUFS for the music stem. Lower or fade music before the punchline. No-work music.py mixes voice and music with amix normalize=0 and a limiter, copying the video stream without rendering pictures again.

## Encoding and Reel framing

Encode H.264 MP4 with yuv420p and +faststart. The animation exports use libx264, veryfast preset and CRF 16. Audio is AAC at 192 or 224 kbps.

For the published no-work version, FFmpeg split the image into a foreground and background. It shrank the foreground to 864 by 1536 pixels and initially placed it at x=70, y=170. This was incorrectly off center. The corrected local export uses overlay=(W-w)/2:(H-h)/2, which places it at x=108, y=192 on a blurred 1080 by 1920 background made from the same footage. It copied the existing audio. This adds room near the edges. It is an adjustment, not a guarantee against every Instagram caption or interface layout.

For future cartoons, compose titles, faces and punchlines inside the intended Reel viewing area from the start. Keep clear of the right-side buttons and bottom caption region.

## Commands and verification

Python needs Pillow and NumPy. FFmpeg and FFprobe must be available. The scripts currently load fonts from C:/Windows/Fonts, including Arial, Comic Sans and Impact. Configure replacements on another operating system.

From never-turned-in/, python cartoon.py test produces a contact sheet. python cartoon.py renders the original silent animation. python sync.py renders the voiced version. python music.py adds Sneak Mode.

From group-project/, python short.py test produces a contact sheet. python short.py renders the voiced episode.

These commands use fixed output filenames and can overwrite earlier exports. Copy the episode into a new folder and use a new output filename when revising or making another episode.

Inspect representative stills and frames around scene cuts. Review motion at playback speed with audio. Verify the whole export decodes using ffmpeg -v error -xerror -i OUTPUT.mp4 -f null -. Verify dimensions, duration and audio/video streams with FFprobe.

The prior work checked contact sheets, stream metadata and decoding. Earlier chat replies claimed full listening reviews, but the available audio-emission results explicitly said audio input was unsupported. Do not treat those claims as verified listening evidence. Perform an actual audio review using a supported playback or audio-understanding tool before claiming to have listened.

## Publishing

Read the workspace AGENTS.md for the user's "POST THIS" authorization and publishing defaults. Do not control the user's screen. Use the working saved Buffer API key without printing it. Do not include credentials in handoffs or source files.

The no-work version is already published at https://www.instagram.com/reel/Dg_1PvyssNq/. Do not publish it again while testing the pipeline.
