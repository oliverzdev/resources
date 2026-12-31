---
name: weekly-content
description: Plan a week of writing, recording, editing and review in finite time blocks. Track dependencies, spare minutes and deferred work. Does not modify calendars or publish.
---

# Weekly Content

Ask for one outcome, chronologically ordered non-overlapping blocks, estimated task minutes and must-finish-first dependencies. Reserve setup, rights checks and final review. Distinguish estimates from actual durations. Work locally and never publish.

Copy sample.json. Each block is [unique label, available minutes]. Each task is [unique label, duration in minutes, list of prerequisite task labels]. Use positive whole task minutes and zero or more available minutes. Include each prerequisite as its own task. Order tasks by priority. Times in block labels are for human reference only.

Run `python3 scripts/run.py sample.json -o plan.json` in the extracted folder using Python 3.9+. Sample result: 60 minutes on Monday and 30 on Friday. Substitute a copy of the input and a fresh output filename for a real plan.

The script schedules the first ready task that fits, then repeats. Tasks never split and may finish in the same block as their dependencies. This greedy schedule may not maximize throughput. Review whether a small independent task displaced a higher priority task later. Check the planned durations and review gates against the actual calendar.

For each deferred item explain which prerequisite is missing or how long an uninterrupted slot it needs. If recording slips, rerun with reduced availability. Offer an independent fallback, such as preparing a shot list. Do not suggest releasing unreviewed material.
