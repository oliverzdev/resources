---
name: script-scenes
description: Turn spoken lines and shot lengths into a frame-accurate 30 fps storyboard, check missing still images and optionally render a local MP4 animatic with a WAV narration.
---

# Script Scenes

Start with approved wording and authorized images. Split at action changes. Match each verb to a visible action. Measure narration rather than estimating it from a word count. Confirm the target duration and any missing assets before producing a preview.

Copy sample.json. Enter total seconds, available PNG or JPEG basenames and shots as [spoken line, image basename, duration in seconds]. Use plain ASCII image names without paths. Frame boundaries round cumulative times to the nearest frame at 30 fps. Check the resulting table, particularly shots shorter than a second. Keep asset instructions and filenames separate from narration.

Run `python3 scripts/run.py sample.json -o shots.json` from this folder with Python 3.9+. The sample does not include pictures. To render, provide the matching stills in a local directory, install FFmpeg and ffprobe, and run `python3 scripts/run.py actual.json --images stills --preview board.mp4`. Add `--voice take.wav` for recorded narration of matching duration. Use a new output filename. The renderer produces a 960 by 540 still-image sequence. It does not synthesize speech, generate artwork, or burn in the transcript.

Compare the shot list with the final narration. Call out missing files and unclear timing. Watch each cut at full speed and inspect the last frame before delivering. Do not upload or publish.
