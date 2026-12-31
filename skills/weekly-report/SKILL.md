---
name: weekly-report
description: Compare two weeks of daily lead cohorts and seven-day call bookings, validate completeness and write a Markdown report. Use for lead-to-call reporting, not cash flow or general activity counts.
---

# Weekly Report

Use redacted daily counts only. Never send a report, upload records or invent missing rows. Ask for the source time zone, the last fully observed date and the definition of a booking before comparing.

Use 14 consecutive acquisition dates in ascending order. Each row counts unique new leads and how many of those leads booked at least one call on the acquisition date or the next six calendar days. Count each lead once. Calls made that day across unrelated cohorts are not comparable. A blank day is unknown. Enter zero only if verified.

From this folder run `python3 scripts/run.py sample.csv --through 2026-11-21 --zone UTC -o example.md` using Python 3.9+. For real data substitute a new CSV with the exact sample header, the last complete observation date and a common time zone label. The tool checks date coverage and arithmetic. It cannot inspect the original lead IDs or convert time zones. Use a fresh output path.

Check the sum of qualified leads and bookings against the export. Compare ratios of totals, never average daily percentages. If either denominator is zero, describe counts and leave the rate comparison unavailable. Distinguish arithmetic from causal claims. Ask the owner for known blockers, label hypotheses and propose one measurable follow-up for the same observation window.
