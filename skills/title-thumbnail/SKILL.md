---
name: title-thumbnail
description: Develop complementary video title and thumbnail text options, detect duplicates, and preview the supplied copy over a local image at phone size.
---

# Title and Thumbnail

If given a topic, ask for the intended viewer, a specific obstacle and the evidence shown in the video. Propose two distinct angles, each with a full title, one focal subject, a crop suggestion and a complementary overlay of up to four words. Do not imply unverified results. For an existing shortlist retain the supplied wording and explain rejected options.

Save candidates in sample.json format. Each item is [title, overlay, focal subject or crop note]. Use English or another whitespace-separated language for the word limit. The checker handles case, spacing and punctuation, not semantic similarity. Read each combination aloud and check the first frame delivers on the promise.

From the extracted folder run `python3 scripts/run.py sample.json -o checks.json` and `python3 scripts/run.py sample.json --preview pairs.html` with Python 3.9+. Substitute a copy of the sample and new filenames for real work. Review the reasons for rejection. A blank accepted list needs revisions. The offline script needs candidate text and does not create images.

Open the generated HTML in a browser. Select an authorized local PNG or JPEG to preview it behind every overlay. Use the text position menu under each card to move the overlay away from a face. Only the browser tab holds that image. Closing the tab clears it. Compare legibility at 320 pixels, title truncation risk and subject overlap. Choose a pair for a test, never promise improved click-through or upload a thumbnail automatically.
