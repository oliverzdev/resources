---
name: b-roll-match
description: Build a source-to-timeline B-roll cut list from labeled narration windows and reviewed footage ranges. Use only when shot tags, durations and clearance are available.
---

# B-roll Match

Ask for the final voice timeline and a shot inventory. Inspect the visible action and describe it with a consistent tag. Confirm whether the clip is illustrative or documents a specific event. Never pass off unrelated footage as evidence. Mark uncertain rights false and confirm scope before using a shot.

Use the format in sample.json. Each window is [timeline start, timeline end, action]. Each clip is [unique ID, action, usable source in, usable source out, cleared]. Times are seconds with up to three decimal places. The tool accepts only literal JSON true for permission. IDs represent distinct source clips. Do not give one clip several IDs to bypass the reuse rule.

Run `python3 scripts/run.py sample.json -o plan.json` in the extracted folder with Python 3.9+. Use a copy of sample.json for your project and a new output. Verify the longest requests first. Matching uses exact labels, ignoring case and surrounding spaces. The shortest cleared source range that fits wins. Each ID is used once. The tool cannot watch footage, verify licenses or render an edit.

Return the cut list in timeline order. Place inserts on the picture track above the original video. Preserve the voice, mute insert audio and review action timing at the actual project frame rate. For gaps return a shot request rather than substituting an unapproved clip. Recheck every cut in context.
