# Oliver Zhang’s free resources

[Creator Effects Lab](creator-effects/) includes [16 Skills](creator-effects/skills/), editable examples and an offline demo. [Watch the video previews](https://oliverz.dev/free/creator-effects).

## Silence Cuts

[Download the Skill](downloads/silence-cuts.zip) · [Read the instructions and source](skills/silence-cuts/)

Find long quiet gaps in a talking-head MP4 and review a cut list before making a separate preview. Quiet speech can trigger a cut. Review every join before using it.

Unzip, open the silence-cuts folder and run `python3 scripts/run.py` with Python 3.9 or later. The sample keeps the short pause and removes 4.15–5.05 seconds. For a local MP4 with audio, install FFmpeg and ffprobe, then run `python3 scripts/media.py input.mp4`. Add `--preview edit.mp4` to create a new file. No account is required.

To verify the ZIP against this repository and test the media workflow, run `python3 tests/silence-cuts.py` from the repository root.

## Caption Cues

[Download the Skill](downloads/caption-cues.zip) · [Read the instructions and source](skills/caption-cues/)

Convert a timed transcript into UTF-8 SRT subtitles offline. Bring your own timestamps. This does not transcribe audio. Unzip, open the caption-cues folder and run `python3 scripts/run.py sample.json -o example.srt` with Python 3.9 or later. Check reading-speed warnings and play the subtitles with the final cut.

Run `python3 tests/caption-cues.py` with FFmpeg on PATH to verify the ZIP, invalid-input handling and MP4 subtitle round trip.

## Client Inquiry

[Download the Skill](downloads/client-inquiry.zip) · [Read the instructions and source](skills/client-inquiry/)

Check six requirements in a redacted video brief and prepare clarification questions. You or your assistant must select the source excerpts. The offline checker tests whether the supplied wording occurs in the brief. Review the full context yourself before replying. It never sends mail.

Unzip and run `python3 scripts/run.py sample.json` from the client-inquiry folder with Python 3.9+. The sample asks about delivery and footage permission. Run `python3 tests/client-inquiry.py` from the repository root to exercise missing fields, revisions, unmatched quotes and output protection.

## Weekly Report

[Download the Skill](downloads/weekly-report.zip) · [View the sample CSV and code](skills/weekly-report/)

Compare two complete weeks of new leads and seven-day call bookings. Use the same time zone and counting method for both weeks. Only daily totals are needed. Unzip and run `python3 scripts/run.py sample.csv --through 2026-11-21 --zone UTC -o example.md` inside weekly-report with Python 3.9+. The fictional example shows more bookings with an unchanged rate. Run `python3 tests/weekly-report.py` from the repository root to check the archive and calculations.

## Feedback Themes

[Download the Skill](downloads/feedback-themes.zip) · [View the sample CSV and code](skills/feedback-themes/)

Count unique reporters separately from mentions in an anonymized, tagged feedback export. You or an assistant supply the tags. Unzip and run `python3 scripts/run.py sample.csv -o summary.json` in the feedback-themes folder with Python 3.9+. The sample has four messages from three people. Run `python3 tests/feedback-themes.py` from the repository root to check duplicate rows and inconsistent IDs.

## Weekly Content

[Download the Skill](downloads/weekly-content.zip) · [View the sample schedule and source](skills/weekly-content/)

Fit production tasks into available blocks and see why tasks were deferred. Unzip and run `python3 scripts/run.py sample.json -o plan.json` in weekly-content with Python 3.9+. No calendar access is needed. Run `python3 tests/weekly-content.py` from the repository root to check the ZIP, time limits and dependencies.

## Meeting Actions

[Download the Skill](downloads/meeting-actions.zip) · [View the sample notes and code](skills/meeting-actions/)

Turn redacted English statements into candidate follow-ups for named attendees. Put suggestions and uncertain lines aside for review. Unzip and run `python3 scripts/run.py sample.json -o actions.json` in meeting-actions with Python 3.9+. Run `python3 tests/meeting-actions.py` from the repository root to verify the package.

## Channel Review

[Download the Skill](downloads/channel-review.zip) · [View the matched video example](skills/channel-review/)

Compare the fraction of eligible starts that reached a checkpoint in two videos. Provide counts with matching format, audience, checkpoint and observation window. This is not a YouTube export importer. Run `python3 scripts/run.py sample.json -o comparison.json` from the extracted folder using Python 3.9+. Verify with `python3 tests/channel-review.py` from the repository root.

## Launch Plan

[Download the Skill](downloads/launch-plan.zip) · [Review the sample and source](skills/launch-plan/)

Build a four-day checklist around a product demo. Separate readiness from permission and hold when both options are blocked. The script reads your flags and never releases anything. Run `python3 scripts/run.py sample.json -o plan.json` from launch-plan with Python 3.9+. Run `python3 tests/launch-plan.py` from this repository root to test the package.

## Competitor Notes

[Download the Skill](downloads/competitor-notes.zip) · [Review the example offers and source](skills/competitor-notes/)

Normalize recurring subscription costs for a defined workload. Missing extras stay unknown and different currencies remain separate. Run `python3 scripts/run.py sample.json -o comparison.json` inside competitor-notes with Python 3.9+. Verify the archive with `python3 tests/competitor-notes.py` from the repository root.

## SEO Review

[Download the Skill](downloads/seo-review.zip) · [Inspect the fictional page example and code](skills/seo-review/)

Inspect supplied HTML, heading text, canonical links and optional response evidence offline. The tool does not contact websites or verify search indexing. Unzip and run `python3 scripts/run.py sample.json -o report.json` inside seo-review with Python 3.9+. Check the archive with `python3 tests/seo-review.py` from this repository root.

## Reply Draft

[Download the Skill](downloads/reply-draft.zip) · [Read the sample and instructions](skills/reply-draft/)

Combine approved support snippets, keeping sources and open questions separate from the draft. The script has no email access. With Python 3.9+ run `python3 scripts/run.py sample.json -o review.json` inside reply-draft. Verify the ZIP with `python3 tests/reply-draft.py` from the repository root.

## Evidence Notes

[Download the Skill](downloads/evidence-notes.zip) · [See the research example](skills/evidence-notes/)

Map short quotes to lines in supplied excerpts and separate evidence gaps from traceable passages. No fetching or automatic fact-checking. Run `python3 scripts/run.py sample.json -o ledger.json` from evidence-notes with Python 3.9+. Run `python3 tests/evidence-notes.py` from this repository root to verify the download.

## Title and Thumbnail

[Download the Skill](downloads/title-thumbnail.zip) · [Review the candidate pairs and code](skills/title-thumbnail/)

Check supplied overlays for repetition and open a local thumbnail comparison in your browser. Run `python3 scripts/run.py sample.json --preview pairs.html` from title-thumbnail using Python 3.9+. Choose your own image in the preview and adjust text position per card. The script does not generate images. Run `python3 tests/title-thumbnail.py` from the repository root for archive checks.

## Shorts Select

[Download the Skill](downloads/shorts-select.zip) · [Inspect the transcript format](skills/shorts-select/)

Find tagged question and answer ranges without dropping following qualifiers. Run `python3 scripts/run.py sample.json -o cuts.json` inside shorts-select using Python 3.9+. Optionally render a portrait MP4 preview with FFmpeg and ffprobe. Run `python3 tests/shorts-select.py` from the repository root with those tools on PATH to exercise both framing modes.

## B-roll Match

[Download the Skill](downloads/b-roll-match.zip) · [See the labeled example](skills/b-roll-match/)

Match cleared footage to narration windows and get a shot list for unmatched moments. Run `python3 scripts/run.py sample.json -o plan.json` inside b-roll-match with Python 3.9+. The tool produces edit decisions, not a rendered video. Verify the archive with `python3 tests/b-roll-match.py` from this repository root.

## Script Scenes

[Download the Skill](downloads/script-scenes.zip) · [Inspect the sample timeline](skills/script-scenes/)

Map timed lines to still images and check the total frame count. Run `python3 scripts/run.py sample.json -o shots.json` inside script-scenes with Python 3.9+. Bring your own images and optional WAV for MP4 output. With FFmpeg and ffprobe on PATH, run `python3 tests/script-scenes.py` from this repository root to verify the edit frame and soundtrack.

## Three Callouts

[Download the Skill](downloads/three-callouts.zip) · [Inspect the three timing ranges](skills/three-callouts/)

Use Python 3.9+ to export three timed labels with `python3 scripts/run.py sample.json --ass titles.ass`. Replace the output option with `--preview review.html` to check approximate placement over a local portrait clip. Run `python3 tests/three-callouts.py` with FFmpeg on PATH to check the ZIP and subtitle timing.

## Cutout Story

[Download the Skill](downloads/cutout-story.zip) · [See the paper ticket example](skills/cutout-story/)

Animate a first-in-first-out queue with two to six tickets. Run `python3 scripts/run.py sample.json --preview queue.html` inside cutout-story with Python 3.9+. Open the HTML file locally and scrub through the three beats. Run `python3 tests/cutout-story.py` from this repository root to check the archive.

## Poster Variants

[Download the Skill](downloads/poster-variants.zip) · [Review the bilingual example](skills/poster-variants/)

Build editable text posters from approved copy in square, landscape and portrait sizes. Use Python 3.9+ and run `python3 scripts/run.py sample.json --export posters` inside poster-variants. Run `python3 tests/poster-variants.py` from this repository root to check the archive and SVG content.

## Growth Brief

[Download the Skill](downloads/growth-brief.zip) · [Inspect the fictional page data](skills/growth-brief/)

Compare search totals for one landing page with separate task feedback and completion counts. Run `python3 scripts/run.py sample.json -o brief.json` in growth-brief with Python 3.9+. Verify with `python3 tests/growth-brief.py` from this repository root.

## Landing Review

[Download the Skill](downloads/landing-review.zip) · [See the visitor path example](skills/landing-review/)

Review manually recorded paths from a landing page promise to a completed task. Keep untested steps separate from observed failures. Run `python3 scripts/run.py sample.json -o review.json` in landing-review with Python 3.9+. Verify the archive with `python3 tests/landing-review.py` from the repository root.

## Brand Position

[Download the Skill](downloads/brand-position.zip) · [Inspect the fictional evidence example](skills/brand-position/)

Compare two homepage wording options using supplied, owner-reviewed claim references. Missing or unreviewed evidence holds claims out of the drafts. Run `python3 scripts/run.py sample.json -o options.json` from brand-position with Python 3.9+. Verify with `python3 tests/brand-position.py` from this repository root.

## Hook Lab

[Download the Skill](downloads/hook-lab.zip) · [Compare the sample openings](skills/hook-lab/)

Try three opening patterns with the same demonstrated result. Use your own speaking pace to spot lines that need trimming. Run `python3 scripts/run.py sample.json -o openings.json` inside hook-lab with Python 3.9+. Run `python3 tests/hook-lab.py` from the repository root to verify.

## Social Remix

[Download the Skill](downloads/social-remix.zip) · [Inspect the original excerpt and shot list](skills/social-remix/)

Pair a supplied takeaway and caveat with three timed visuals. Use Python 3.9+ inside social-remix and run `python3 scripts/run.py sample.json --text drafts.txt`. Check the archive with `python3 tests/social-remix.py` from the repository root.

## YouTube Script

[Download the Skill](downloads/youtube-script.zip) · [Review the sample notes](skills/youtube-script/)

Structure a creator demo as spoken lines and screen directions. Run `python3 scripts/run.py sample.json --text script.txt` from youtube-script with Python 3.9+. Verify the archive with `python3 tests/youtube-script.py` from the repository root.

## Report Voice

[Download the Skill](downloads/report-voice.zip) · [Inspect the example counts](skills/report-voice/)

Build a local chart deck and timed speaker notes. Run `python3 scripts/run.py sample.json --preview slides.html` from report-voice with Python 3.9+. Local English voice availability varies by browser. On macOS, use `--narrate audio` instead to export AIFF files. Verify the calculations and HTML with `python3 tests/report-voice.py` from this repository root.

## Layered Title

[Download the Skill](downloads/layered-title.zip) · [Check the timing and rendering instructions](skills/layered-title/)

Plan a title behind a subject with Python 3.9+ using `python3 scripts/run.py sample.json -o layers.json` in layered-title. Rendering requires a matching white-on-black foreground matte, an MP4, a local font, FFmpeg and ffprobe. For the archive and pixel checks, set TEST_FONT to an available bold TTF and run `python3 tests/layered-title.py` from the repository root.
