# Oliver Zhang’s free resources

[Creator Effects Lab](creator-effects/) includes [16 Skills](creator-effects/skills/), editable examples and an offline demo. [Watch the video previews](https://oliverz.dev/free/creator-effects).

## Silence Cuts

[Download the Skill](downloads/silence-cuts.zip) · [Read the instructions and source](skills/silence-cuts/)

Find long quiet gaps in a talking-head MP4 and review a cut list before making a separate preview. Quiet speech can trigger a cut. Review every join before using it.

Unzip, open the silence-cuts folder and run `python3 scripts/run.py` with Python 3.9 or later. The sample keeps the short pause and removes 4.15–5.05 seconds. For a local MP4 with audio, install FFmpeg and ffprobe, then run `python3 scripts/media.py input.mp4`. Add `--preview edit.mp4` to create a new file. No account is required.

To verify the ZIP against this repository and test the media workflow, run `python3 tests/silence-cuts.py` from the repository root.
