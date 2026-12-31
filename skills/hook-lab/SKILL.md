---
name: hook-lab
description: Compare question, result and mistake openings for a creator demo using the same observed problem, fix and proof timestamp. Check whether each line fits the opening time.
---

# Hook Lab

Ask for one observed failure, the demonstrated correction, the visible result and the first time the proof appears. Use only supplied details. Avoid invented first-person experiences, guarantees of reach and unmeasured time savings. Keep limitations with the demonstration.

Use short English clauses in sample.json. Enter problem as a complete statement without final punctuation, action as an imperative and result as a statement. Provide a description of the before and after frames, words per minute measured from a practice read, an opening budget, proof time and total duration in seconds.

Run `python3 scripts/run.py sample.json -o openings.json` in the extracted folder with Python 3.9+. Use a new output and a copy of the sample for your own work. The tool applies three fixed writing patterns to the same input. It estimates delivery time by whitespace-separated words. It cannot hear pauses or verify that the footage shows the proof.

Read the three options aloud with the proposed first frame. Shorten over-budget lines without losing the condition. Watch the exact proof frame before choosing an opening. When comparing published versions, keep the audience and observation window comparable and avoid attributing changes to the opening alone.
