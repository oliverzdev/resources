---
name: cutout-story
description: Build an offline, scrubbable HTML cutout animation of a first-in-first-out queue with distinct paper tickets, three captions and a timed storyboard.
---

# Cutout Story

Confirm that the example uses a single ordered queue. Use a different diagram if priority reorders work or several jobs leave together. Write three brief captions for arrival, service and advancement. Keep ticket IDs distinct and short. Never enter real order or customer IDs.

Copy sample.json and set title, two to six ticket labels of up to three characters, duration in seconds and three captions. Keep labels legible at phone size. Use Python 3.9+ inside the extracted folder. Run `python3 scripts/run.py sample.json -o beats.json` for the storyboard or `python3 scripts/run.py sample.json --preview queue.html` for an interactive animation. Substitute your own input and fresh output names.

Open the HTML locally, press Play and scrub through the cuts. Check that the first ticket exits before the others advance, that the remaining order is unchanged and that the labels match the example. No external assets, audio or video export are included.
