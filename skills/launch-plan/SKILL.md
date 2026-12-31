---
name: launch-plan
description: Work backward from a product demo date, check release readiness and permission separately, and plan an approved fallback or a hold. Creates a local checklist only.
---

# Launch Plan

Ask for the target date, release owner, approver, primary demo and an optional backup. Use only current, explicit approvals for the exact version, audience and date. Mark incomplete, stale or uncertain approvals false. Never infer readiness from approval or vice versa. If the date, content or channel changes, reconfirm the flags.

Copy sample.json. Dates use YYYY-MM-DD. Set backup to null if unavailable. Each asset needs a name and two JSON booleans, ready and approved. Leave an unknown owner or approver blank. Run `python3 scripts/run.py sample.json -o plan.json` from the extracted folder with Python 3.9+. Use a fresh filename on each run. The sample selects the backup for human review.

The offsets use calendar days, including holidays. Check the local time zone and availability yourself. The tool reads supplied flags and cannot confirm permissions, identities or files. Review the issues for each option. If blocked, identify the missing decision and how to resolve it. Keep a hold in place when neither option qualifies. Do not post, schedule, send or change any platform state.
