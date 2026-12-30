# One shot, 16 creator effects

[Watch the 16 video previews](https://oliverz.dev/free/creator-effects) · [Installation guide](#install-a-creator-effect) · [Browse the Skills](skills/) · [Download the ZIP](https://github.com/oliverzdev/resources/archive/refs/heads/main.zip)

A Skill is a short recipe your editing assistant can follow. Pick the look you want and give the assistant your clip and the matching recipe. You can start without installing anything.

## Install a creator effect

A Skill gives your assistant editing instructions. Start with [Clone Row](https://oliverz.dev/free/creator-effects#clone-row) to turn one speaker into five. Choose the app you use below. You can check the setup without sharing a video. To render a clip, your assistant also needs an editor or a video tool.

### Codex

1. Open Codex on your computer. Start a chat and paste the request below.
2. Review the source and approve the installation if prompted. If the Skill is missing, restart Codex.
3. Type `$clone-row` and select it from the suggestions. Ask for a plan first.

```text
$skill-installer Install this one Skill from https://github.com/oliverzdev/resources/tree/main/creator-effects/skills/clone-row
```

```text
$clone-row Explain when the two pairs of copies appear. Do not edit any files yet.
```

To add all 16, paste this into Codex instead. Skip any folders you already installed.

```text
$skill-installer Install the 16 individual Skill folders under creator-effects/skills from https://github.com/oliverzdev/resources on main. Skip existing Skills and list what you installed.
```

### Claude on the web

1. [Download clone-row.zip](https://raw.githubusercontent.com/oliverzdev/resources/main/creator-effects/downloads/clone-row.zip). Keep this small ZIP intact. The full repository contains multiple Skills and is for manual installation.
2. In Claude settings, enable **Create and edit files** (also called **Code execution and file creation**). If this option is managed by your team, check with your admin.
3. Open [Plugins](https://claude.ai/plugins) → **Add** → **Upload plugin** and choose the ZIP. If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**.
4. Check that Clone Row is enabled. Start a new chat and paste the request below. For another effect, [choose its individual ZIP](https://github.com/oliverzdev/resources/tree/main/creator-effects/downloads) and click **Download raw file**.

```text
Use the Clone Row Skill. Explain when the two pairs of copies appear. Do not edit any files yet.
```

### Claude Code

1. [Download the full ZIP](https://github.com/oliverzdev/resources/archive/refs/heads/main.zip) and extract it. Open **resources-main → creator-effects → skills**.
2. Copy the **clone-row** folder to the location below. To install all 16, copy all 16 folders side by side. Keep any existing customizations.
3. In Claude Code, type `/skills` to check the list. If the new folder is missing, run `/reload-skills`. Then try the request below.

```text
/clone-row Explain when the two pairs of copies appear. Do not edit any files yet.
```

### Folder locations for manual setup

On Mac, open Finder, press **Shift + Command + G** and paste the folder path. On Windows, paste it into the File Explorer address bar. If needed, open your home folder and create the missing folders, including the leading dot.

| App | Mac | Windows |
| --- | --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `%USERPROFILE%\.claude\skills\` |
| Codex (default) | `~/.codex/skills/` | `%USERPROFILE%\.codex\skills\` |

For manual Codex setup, follow the same download and copy steps as Claude Code, using the Codex row above. If you set a custom CODEX_HOME, use its skills folder. Check that the folder looks like this, with no extra ZIP folder in between.

```text
skills/
├── clone-row/
│   ├── SKILL.md
│   └── agents/
│       └── openai.yaml
└── blade-slice/
    └── SKILL.md
```

### Check your first result

The assistant should describe the inner pair moving first and the outer pair following **0.18 seconds later**. If it gives generic advice, check that the Skill is listed, then try the exact request above in a fresh chat.

When ready, select a short clip in your editor and try this.

> Make two copies appear behind each shoulder. Keep me centered and play my voice only once. Show a three-second preview on a copy of the clip.

Official instructions for [Codex](https://developers.openai.com/codex/skills/), [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [Claude Code](https://code.claude.com/docs/en/skills).

## Choose a look

| Preview | Skill | Claude ZIP | What to ask for |
| --- | --- | --- | --- |
| [Blade Slice](https://oliverz.dev/free/creator-effects#blade-slice) | [`blade-slice`](skills/blade-slice/SKILL.md) | [Download](downloads/blade-slice.zip) | Cut a portrait into sliding diagonal strips. |
| [Clone Row](https://oliverz.dev/free/creator-effects#clone-row) | [`clone-row`](skills/clone-row/SKILL.md) | [Download](downloads/clone-row.zip) | Clone a speaker into a row of five. |
| [Code Body](https://oliverz.dev/free/creator-effects#code-body) | [`code-body`](skills/code-body/SKILL.md) | [Download](downloads/code-body.zip) | Turn a moving portrait into ASCII art. |
| [Comic Hit](https://oliverz.dev/free/creator-effects#comic-hit) | [`comic-hit`](skills/comic-hit/SKILL.md) | [Download](downloads/comic-hit.zip) | Freeze a punchline in a comic book panel. |
| [Day Dial](https://oliverz.dev/free/creator-effects#day-dial) | [`day-dial`](skills/day-dial/SKILL.md) | [Download](downloads/day-dial.zip) | Animate a clock behind a speaker. |
| [Dolly Zoom](https://oliverz.dev/free/creator-effects#depth-push) | [`depth-push`](skills/depth-push/SKILL.md) | [Download](downloads/depth-push.zip) | Fake a dolly zoom with a locked camera. |
| [Head Stack](https://oliverz.dev/free/creator-effects#head-stack) | [`head-stack`](skills/head-stack/SKILL.md) | [Download](downloads/head-stack.zip) | Stack a list above a talking head. |
| [Layer Explode](https://oliverz.dev/free/creator-effects#layer-explode) | [`layer-explode`](skills/layer-explode/SKILL.md) | [Download](downloads/layer-explode.zip) | Pull a shot apart into three layers. |
| [Letter Dive](https://oliverz.dev/free/creator-effects#letter-dive) | [`letter-dive`](skills/letter-dive/SKILL.md) | [Download](downloads/letter-dive.zip) | Zoom through a letter into live footage. |
| [Live Cursor](https://oliverz.dev/free/creator-effects#live-cursor) | [`live-cursor`](skills/live-cursor/SKILL.md) | [Download](downloads/live-cursor.zip) | Drag a person across the screen with a cursor. |
| [Orbit Ring](https://oliverz.dev/free/creator-effects#orbit-ring) | [`orbit-ring`](skills/orbit-ring/SKILL.md) | [Download](downloads/orbit-ring.zip) | Wrap moving text around a face. |
| [Particle Drift](https://oliverz.dev/free/creator-effects#particle-drift) | [`particle-drift`](skills/particle-drift/SKILL.md) | [Download](downloads/particle-drift.zip) | Dissolve a person into particles. |
| [Post Wall](https://oliverz.dev/free/creator-effects#post-wall) | [`post-wall`](skills/post-wall/SKILL.md) | [Download](downloads/post-wall.zip) | Build a wall of posts from one take. |
| [Press Cover](https://oliverz.dev/free/creator-effects#press-cover) | [`press-cover`](skills/press-cover/SKILL.md) | [Download](downloads/press-cover.zip) | Turn a portrait into a magazine cover. |
| [Rack Shift](https://oliverz.dev/free/creator-effects#rack-shift) | [`rack-shift`](skills/rack-shift/SKILL.md) | [Download](downloads/rack-shift.zip) | Shift focus from a headline to a face. |
| [Studio Note](https://oliverz.dev/free/creator-effects#studio-note) | [`studio-note`](skills/studio-note/SKILL.md) | [Download](downloads/studio-note.zip) | Make an engraved milestone ticket. |

## Edit by hand

Record a second take of the empty room if you plan to move the speaker. Keep one voice track.

## 01 Blade Slice

1. Mark the syllable you want to emphasize. Zoom the shot to 126% so there’s room to slide it.
2. Mask four copies of the shot into diagonal strips. Line up the edges while the image is still.
3. On the accent, slide alternating strips left and right by about 11% of the frame width. Hold for a beat, then slide them home.

**Try it.** Pause at maximum separation. If you see empty corners, shorten the slide or zoom in a little more.

## 02 Clone Row

1. Cut out the speaker and keep the original centered on top.
2. Make four smaller, muted copies. Hide them behind the original in two pairs.
3. Slide the first pair out past the shoulders. Start the wider pair 0.18 seconds later, then pull everyone back before the next line.

**Try it.** Mute all copies. Check that the center face stays clear and there is only one voice.

## 03 Code Body

1. Isolate the speaker and track the outline through the shot.
2. Divide the cutout into a grid. Measure the brightness of each cell and assign denser characters to darker cells.
3. Refresh the letters three times a second. Update the outline every frame so the type stays inside the moving figure.

**Try it.** Try your initials as the alphabet. Squint at the preview and check whether the face still reads.

## 04 Comic Hit

1. Find the frame where the speaker lands the joke. Freeze it on the stressed syllable.
2. Turn the portrait into a halftone by filling shadows with larger dots and highlights with smaller ones.
3. Point thin rays toward the shoulders. Pop a short word into the space below the chin, then resume the shot.

**Try it.** Use one syllable. Check the rays do not cross the eyes and the caption clears the subtitles.

## 05 Day Dial

1. Cut out the speaker and tuck a clock face behind the head.
2. Space 60 ticks around the dial, making every fifth tick longer. Anchor the hands at the center.
3. Rotate the hands between two times. Slow down as they arrive so the viewer can read the final hour.

**Try it.** Try morning to evening. Check that the hands and the hour can be read together.

## 06 Dolly Zoom

1. Lock the camera. Record the speaker, then have them step out and film the empty room.
2. Place the cutout above the empty room. Set the room’s zoom center between the speaker’s eyes.
3. Scale only the room from 100% to 115%. Hold the speaker still and reverse the zoom on the last beat.

**Try it.** Watch the hairline as the room moves. A second outline means the background still contains part of the speaker.

## 07 Head Stack

1. Frame the speaker low enough to leave five lines of space above their hair.
2. Land the bottom label first. Stack four more above it, giving each a small bounce as it lands.
3. Hold the complete list long enough to read. Lift the labels off in reverse order.

**Try it.** Use five short verbs. Pause after the fifth landing and make sure every line can be read.

## 08 Layer Explode

1. Build the shot in three layers with the room at the back, the speaker in the middle and the title in front.
2. Save their starting positions. Pull the title forward, then separate the speaker from the room a beat later.
3. Pause when all three layers are visible. Reverse the move to rebuild the shot.

**Try it.** Use a one-word title. Check the joined frame against the untouched original.

## 09 Letter Dive

1. Set a short word in a heavy font and use the letters as a window onto the footage.
2. Put the zoom center inside the widest solid part of a letter.
3. Enlarge the mask until that stroke covers the entire frame. Remove the mask while the footage continues.

**Try it.** Try the letter O. If the screen goes blank, move the anchor off the hole and onto the stroke.

## 10 Live Cursor

1. Film a matching empty background. Place the speaker cutout above it and group the cutout with a selection box.
2. Animate the cursor toward a corner of the box. Pause for the click before anything moves.
3. Move the cursor and group together. Stop the group on release and let the cursor travel on alone.

**Try it.** Scrub to the middle of the drag. The box must follow the presenter while the room stays fixed.

## 11 Orbit Ring

1. Draw a wide ellipse around the speaker and repeat a short phrase along its path.
2. Split the ellipse at its left and right edges. Place the far half behind the cutout and the near half above it.
3. Move the letters at the same speed on both halves. Keep each one upright as it rounds the corners.

**Try it.** Move the front arc below the mouth. Pause at both edges and look for upside-down letters.

## 12 Particle Drift

1. Place a word behind the speaker. Divide the cutout into a grid of small tiles.
2. Start the tiles on the right edge first. Delay each column slightly as you move left.
3. Give each tile a consistent direction. Fade it as it moves until the word underneath is clear.

**Try it.** Replay the same second twice. The same tile should travel along the same path.

## 13 Post Wall

1. Choose several distinct gestures from one take. Freeze a different gesture for each card.
2. Arrange the cards in rows, then place the moving speaker cutout above them.
3. Slide the rows into place one at a time. Hold the grid once the last row lands.

**Try it.** Use one continuous clip. Make sure the cards show different moments and the foreground stays sharp.

## 14 Press Cover

1. Pick a portrait frame with room on both sides of the face.
2. Place a short magazine name across the top. Fit two columns of cover lines around the cheeks.
3. Start with the cover slightly enlarged and tilted. Rotate it upright as it shrinks to reveal the page edges.

**Try it.** Use your own series name. Make sure the page edges stay visible at the final angle.

## 15 Rack Shift

1. Put a crisp headline over a blurred portrait. Keep the text and footage on separate layers.
2. At the first spoken word, bring the face into focus while blurring the headline and moving it down.
3. Finish the move early enough to leave half a second on the sharp face.

**Try it.** Stop halfway and check that the title moves out of the eyes. Leave half a second of clear footage.

## 16 Studio Note

1. Crop a portrait inside an oval and add a second oval as a border.
2. Use close ink lines for shadows and wider spacing for highlights. Leave room below the portrait for a number.
3. Animate the number up to your milestone. Use equal-width digits and hold the final count.

**Try it.** Use a fictional studio ticket with a custom label. Check that the last digit does not shift the line.

[MIT license](LICENSE)
