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
