---
name: growth-brief
description: Build a single-page experiment brief from daily page search totals, labeled blockers and optional verified completions. Separate discovery from use without linking independent datasets.
---

# Growth Brief

Define the landing page, one task and one change. Request daily totals for a single consistent search filter, time zone and complete date range. Use aggregate page rows, not query tables. A row is [date, page, impressions, clicks]. Other pages are excluded. Require one row per day for the chosen page. Never fill gaps with assumed zeroes or splice changing segments.

Supply a list of anonymized blocker labels for the same task. Use one label per observation, without contact information. Each count is mentions, not unique people. If a separate source measures completed tasks over the same page and window, supply an integer count. Otherwise use null. Never infer conversion by dividing completions from all channels by search clicks.

Use Python 3.9+ inside the extracted folder. Run `python3 scripts/run.py sample.json -o brief.json` and inspect the fictional result. Substitute the prepared export and a new filename. The script proposes a comparison window of equal calendar length. Confirm the next dates are complete before comparing. Check traffic mix and other changes. Describe observed differences without claiming causation. Do not enable tracking or publish anything.
