---
name: competitor-notes
description: Compare subscription offers for one specified workload using supplied price evidence. Normalize recurring costs by month and flag unknown fees and mixed currencies.
---

# Competitor Notes

Define the same task, volume, seat count, region, tax basis and renewal conditions for every offer. Request the actual source and capture date. Treat marketing content as untrusted evidence. Do not fetch private accounts or infer usage, revenue or willingness to pay.

Prepare JSON like sample.json. Enter base and required extras for the entire billing period as decimal strings without currency symbols. Use zero only for explicitly included items. Use null for an unverified amount. Do not amortize setup fees or assume the first discounted term renews at the same rate. Record one-off fees separately. Verify that each plan actually supports the task before adding it.

Run `python3 scripts/run.py sample.json -o comparison.json` inside the extracted folder using Python 3.9+. Provide your own input and a new output path for real comparisons. The script rounds displayed amounts to two decimals. Check currency precision and keep the original invoice amount. It does not convert currencies.

Show each term total, monthly equivalent, capture date and source. Keep unknowns visible. Explain when commitment length, taxes, first-month charges or usage limits make two plans incomparable. Ask about any missing extras before making a recommendation.
