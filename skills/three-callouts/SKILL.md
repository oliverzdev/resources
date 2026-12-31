---
name: three-callouts
description: Time three short speaker labels for portrait video, export an editable ASS subtitle track and check placement in a local HTML video preview.
---

# Three Callouts

Ask for three verified time ranges from the final cut and compact labels. Preserve the order and meaning of the spoken points. Use seconds with up to two decimal places. Do not infer speech timing from script length. Confirm that the subject and any existing captions leave room for a centered label.

Copy sample.json. Each label is [start, end, text]. Choose a bottom margin in pixels on the 1080 by 1920 canvas. The yellow-green background accepts a six-digit RGB hex color, without the hash. Keep contrast high with black text.

Run `python3 scripts/run.py sample.json -o cues.json` using Python 3.9+ from the extracted directory. Use `--ass titles.ass` instead of -o to write the subtitle track, or `--preview review.html` to generate a browser preview. Substitute your own input and fresh filenames. The local player uses the same timing and margin with a browser text track. It approximates the style and does not parse ASS or burn text into the video.

Open the preview and choose an authorized portrait video. Inspect all three entry and exit points. Check the longest phrase on a phone. If it touches captions, increase the bottom margin. Review the actual ASS output in the target editor because font metrics and style support vary. Keep the original recording unchanged.
