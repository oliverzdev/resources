---
name: shorts-select
description: Find complete question and answer spans in a tagged transcript, preserve qualifying statements and optionally render one 9:16 preview from a local MP4 with audio.
---

# Shorts Select

Work from authorized footage and matching timestamps. If only a transcript without timestamps is supplied, ask for timings. Read a complete passage before tagging. Identify a self-contained question, the answer and the evidence. Keep qualifications even if that disqualifies the clip. Never cut off a condition to meet a time limit.

Prepare a JSON file like sample.json. Each row is [start seconds, end seconds, tag, transcript text]. Use question for the opening, detail for setup, answer for a complete answer, qualifier for necessary context immediately following the answer, break for unrelated content. Include the entire qualifying passage and mark unrelated sections explicitly. Rows must be chronological and non-overlapping. Untagged gaps inside a selected range remain in the clip.

Run `python3 scripts/run.py sample.json -o cuts.json` in the extracted directory with Python 3.9+. Expect the 8–29 second candidate. Use a new filename for every run. The script relies on your labels, not speech recognition. Rank the returned candidates by clarity without the introduction and how well the footage supports the answer.

For a local MP4 with video and audio, install FFmpeg and ffprobe. Run `python3 scripts/run.py actual.json --video input.mp4 --pick 1 --preview short.mp4` with matching data. Pick numbers start at one. The 540 by 960 preview fits the full picture on black. Add --crop only when the center is safe. Use standard zero-start footage. Check the first and last spoken words, audio sync, faces, subtitles and qualifiers in the rendered result. A preview is not a publication. Never upload it.
