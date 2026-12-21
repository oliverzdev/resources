# Make silence visible

[Lesson](https://oliverz.dev/free/sound-waves) · [Original noise cancellation short](https://oliverz.dev/videos/noise-cancelling)

A silent visual model of two sinusoids at one observation point. The lower trace is the sample-by-sample sum. The percentage is peak amplitude relative to the input. It does not measure loudness or headphone performance.

## Reproduce three shots

| Delay | Gain | Peak of sum | What the viewer sees |
| --- | --- | --- | --- |
| 0° | 100% | 0% | Flat line |
| 0° | 80% | 20% | A smaller copy of the input |
| 180° | 100% | 200% | Two equal waves adding together |

Keep the playhead at 0 seconds for all three PNGs so the input stays aligned. Cut between the frames without rescaling the vertical axis. For a looping animation, one cycle takes two seconds.

## Follow one sample

In project.js the input is sin(θ) and the second trace is −g sin(θ − φ). At t = 0 and x = 25 the input is 1. Select Weak signal and export CSV. The row with x_px = 25 should read 1, −0.8 and 0.2 in the last three columns.

The peak over a full cycle is hypot(1 − g cos φ, g sin φ). The slider is in degrees. Convert to radians before calling sin or cos. A sampled peak can be slightly lower than the continuous peak.

## Challenge and reference answer

Can full-strength anti-noise leave exactly as much amplitude as the original? Set gain to 100% and delay to 60°. The two components of the sum have magnitudes 0.5 and √3/2, giving a peak of 1. Check that the bottom trace has shifted horizontally even though the peak matches.
