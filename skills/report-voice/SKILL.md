---
name: report-voice
description: Turn dated pairs of nonnegative counts into an editable report outline, chart slides and a timed narration draft. Preview slides locally with optional browser speech.
---

# Report Voice

Select mutually comparable periods and one count per point. Ask for metric definitions, dated sources and caveats. Never treat trials as sales, use invented values or combine rates with counts. Use only public or approved material.

Enter one row per metric in sample.json format. Each row contains a plain label, previous count, current count, source reference and limitation. Use two non-overlapping periods with the same number of calendar days. Supply the speaker's measured words per minute.

Run `python3 scripts/run.py sample.json -o outline.json` for the timing, narration and slide data or `python3 scripts/run.py sample.json --preview slides.html` for a standalone browser deck. Use Python 3.9+ and new filenames. Edit a copy of the input and regenerate to revise. The bars share one scale within each slide, not across metrics. Rate change from a zero baseline stays unavailable.

Read the transcript against the source. Estimates exclude pauses. If the user chooses to hear a preview, use the optional local system voice in a supported browser. On macOS only, when requested, run `python3 scripts/run.py sample.json --narrate audio` to write one AIFF per slide with the default system voice. Use a new directory. Review each recording and measure its actual duration. Do not start speech automatically, use remote voices, clone a person or claim recordings are included in the ZIP. Verify pronunciation and dates before presenting. Never upload the deck.
