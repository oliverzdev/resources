# Direct the signal

[Lesson](https://oliverz.dev/free/animation-prompt) · [Original GPS short](https://oliverz.dev/videos/gps)

A six-second direction and timing study. It illustrates one broadcast path, not a position fix. Neither distance nor time is to scale. The browser draws a deterministic reference. Generating a separate AI take is optional and may require an account or credits.

## Make a reference strip

Use the 0 s, 3 s and 6 s buttons. Save a PNG at each checkpoint. In project.js the emitter is at y = 165 and the receiver at y = 475. The advancing edge is at y = 165, 320 and 475 respectively. Look at the edge, not the size of the arc.

## Run two controlled failures

| Experiment | What to inspect | Repair |
| --- | --- | --- |
| Enable the reversed take and pause at 0 s | The first dot is at the phone. At 3 s the dot alone looks correct in both directions. | Fix the origin at the satellite. Retain the same duration. |
| Turn off reverse and set the light to 4 s | The screen is already lit while the edge is still above it. | Hold the display dark until 6 s. Add the glow in the edit if necessary. |

Restore both checks to enable the prompt download. Use the three images as review targets. If your tool accepts only one reference, use the first frame and compare the other two manually.

## Challenge and reference answer

Retiming to four seconds should change the speed, not the layout. Use checkpoints 0, 2 and 4, with y positions 165, 320 and 475. In the source change the radius denominator, player duration, checkpoint labels and seeks, arrival range and validation, and the prompt times together. A flash at 3 seconds would still be early.
