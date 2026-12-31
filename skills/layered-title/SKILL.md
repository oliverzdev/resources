---
name: layered-title
description: Plan a timed title behind a foreground subject and optionally render an MP4 using an existing aligned black-and-white matte, an original plate and a local font.
---

# Layered Title

Ask for a local, authorized recording, a matching foreground matte and a font the user can use. The matte must be white on the subject and black elsewhere. It must already track the subject. Never pretend a matte exists. Without one, provide only the frame plan and explain how to place a masked duplicate over the title.

Use a short single-line title. Set seconds, integer fps and a vertical position as a fraction of the frame height. Use Python 3.9+ from the extracted directory. Run `python3 scripts/run.py sample.json -o layers.json` to check the first and exclusive end frames. Time boundaries select the first frame at or after each timestamp.

To make a preview, install FFmpeg with drawtext, alphamerge and overlay, and ffprobe. Use local MP4s of the same size, constant integer rate and frame count, starting at zero without rotation metadata. Run `python3 scripts/run.py sample.json --plate speaker.mp4 --mask matte.mp4 --font bold.ttf --preview title.mp4`. Use a fresh output. No fonts, footage or masks are bundled.

Inspect a frame before entry, the first frame, a fast movement and the first frame after exit. Check the hairline, title bounds and legibility. Move the title or shorten it if important letters are hidden. Keep the original sound and verify playback. The rendered preview is flattened. Keep the source files and JSON for changes.
