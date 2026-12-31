---
name: brand-position
description: Turn an audience, recurring task and reviewed demonstration into two homepage copy options. Withhold candidate claims without a matching evidence record.
---

# Brand Position

Ask for the people served, the recurring job and a public artifact a visitor can actually inspect. Record the artifact's exact scope and limitations. Keep names, private metrics and customer material out unless authorized. Use only customer-facing wording reviewed by the owner. Never mark evidence reviewed on the owner's behalf.

Supply the people and task in sample.json format. Use a short imperative for action, an audience noun phrase, a task that fits after "when you" and a public artifact label. Each claim is [sentence, support ID]. Each evidence entry supplies a label, a specific observation and an explicit reviewed boolean. A true value means the owner checked that particular statement, not simply that a URL exists. For unsupported guarantees or unverified savings, use a missing reference or mark reviewed false.

Run `python3 scripts/run.py sample.json -o options.json` from the extracted directory with Python 3.9+. Substitute a redacted JSON file and a new destination for your own exercise. Compare the action-first and audience-first versions. Confirm that every visible sentence, including action and task, matches what the artifact actually demonstrates. The script checks supplied mappings and cannot prove factual truth or detect every misleading claim.

Show one version to a reader. Ask who it helps, what they can finish and what they would click. Record the answer before showing the second version. Return the chosen wording, unresolved claims and the next test. Never edit or publish the live site.
