---
name: channel-review
description: Compare two video retention checkpoints from aggregate counts with the same format, age, audience and metric. Use prepared counts, not raw watch time or view totals alone.
---

# Channel Review

Ask which two videos and which retention checkpoint the creator wants to compare. Request verified aggregate counts of eligible starts and starts still watching at the checkpoint. Both counts must use the same counting unit and observation rules. Do not recover counts by multiplying a rounded percentage by views. If the source only has percentages, describe them separately and skip this calculation.

Prepare JSON like sample.json. Each row contains a distinct label, format, complete days since publication, checkpoint in seconds, audience segment, eligible starts and retained starts. Each start must contribute at most once to each count. Use only observations with the full measurement window, identical traffic definitions and clips at least as long as the checkpoint. Do not use replay-inclusive percentages or treat this as a direct YouTube CSV importer.

Run `python3 scripts/run.py sample.json -o comparison.json` in this folder with Python 3.9+. For real data replace the input and choose a new output. Compare the second selected video to the first. Check denominators, excluded rows and the percentage-point difference. A single additional retained start moves a small sample more. The one-start step is not a confidence interval.

Inspect both openings before proposing one specific change. Keep topic, length and traffic source comparable in the next test. Record the same checkpoint at the same age and avoid claiming the opening caused the difference.
