---
name: agent-cursors-build
description: Make a premium HyperFrames motion-graphics loop where several AI-agent mouse cursors (each with its own colour and role label) collaborate to construct something live, such as an isometric wireframe building, a bridge, a product, a diagram or a UI, drawing lines exactly where they click and drag, beside a brand logo and an agent status legend. Use this whenever someone wants a video, loop, reel or LinkedIn/X announcement showing "multiple AI agents working together", "agents building X", collaborative cursors, multiplayer-cursor style motion, or an AI-workflow brand film, even if they don't say "cursors" or "HyperFrames".
---

# Agent cursors build

A square, seamless HyperFrames loop: brand logo and an agent legend on the left, an
isometric workspace on the right. Agent cursors enter and visibly build the model. Each
line grows from the exact point a cursor presses and drags. Then the model holds, clears
and the loop restarts.

`assets/build.html` is a working, polished scene (a BIDZEST commercial building, 4 agents,
10 s, 1080×1080). `assets/index.html` is its root. Start from these files and adapt them;
don't rebuild from scratch. Read `/hyperframes` first for the render contract and CLI.

## Workflow

1. `npx hyperframes init <dir> --skip-skills`, then copy `assets/index.html` and
   `assets/build.html` (into `compositions/`).
2. **Logo:** put the real logo in `assets/`. If it sits on white, key it for dark with
   `python3 scripts/key_logo.py in.png assets/logo.png --brand <hex> --ink <hex>`. This keeps
   the brand colour exact and lightens the dark ink. Show the logo as-is; never redraw it.
3. **Subject:** replace the geometry section (boxes, `columns/slabs/panels/mullions`) with
   the user's subject. Keep the `P(x,y,z)` isometric projection and the layer order.
4. **Agents:** set each agent's role, colour and choreography (see below).
5. Run `npx hyperframes check --json`, snapshot the key moments and look at them. Render
   with `--quality high`. Check that the first and last frames match (the loop).

## How the build reads as real work

- **Every line reveals at a cursor (the user insists on this).** A line uses `pathLength=1`
  and `stroke-dashoffset` 1→0, and runs with the same start, duration and `sine.inOut` ease
  as the cursor tween from A to B, so its tip stays under the cursor. Chain segments with a
  `path(id, [[line, toPoint, dur], ...], t)` helper, and trace a box's outline corner to
  corner. Its posts and base edges draw only at the corner the cursor is on. Don't let
  lines sprout or grow on their own away from a cursor. Plan the time budget around this:
  pipeline the agents (B starts on a part as soon as A finishes it).
- **Real text instead of placeholder lines:** to lay text on an iso face, put an SVG `<text>`
  in a `<g transform="matrix(C,0.5,-C,0.5,x,y)">` (C = cos 30°, x,y = `P()` of the
  baseline start). Reveal it with a `clipPath` rect whose width grows in lockstep with the
  cursor along the baseline. Add `data-layout-allow-overlap` on the group, because
  rotated text boxes trip the overlap check. `website-agents` (an agents-build-a-website
  example, `assets/website-build.html`) uses this for a hero headline and card titles.
- **Keep tags apart:** order the work so agents operate on opposite sides at the same moment
  (for example, build a row right to left while another agent writes on the left).
- **Press:** the arrow scales to 0.82 and a small colour ring expands at the click point.
- **Division of labour:** structure → floors and walls → details → review. The agents
  overlap in time but never draw the same element at once. The reviewer makes one visible
  correction: a part is placed slightly off on purpose and gets dragged into place. Then it
  adds a dimension line and its tag changes to "VALIDATED".
- **Painter's layers:** grid → back lines (dim) → semi-opaque faces → front lines →
  details. Faces at ~0.88 alpha give an x-ray look with hidden structure faintly visible.
- **Loop out:** about 0.9 s before the end, cursors exit to their off-frame start points.
  Faces fade, lines retract top-down (`strokeDashoffset` back to 1), and every changed
  state is `tl.set` back by `duration - 0.05`.

## Look (the user's standing corrections, so respect them)

- Background `#08090a`. Use the **Inter** font only. White wireframe lines and restrained
  agent colours; the brand colour is the first agent's colour.
- Cursor tags show the **role only** (no "01" numbers), in the agent's colour, with the box
  sized to fit the text. When a tag's text changes, swap its `display` so the box resizes,
  instead of stacking hidden spans.
- Near the right edge, flip a tag to the cursor's left (`xPercent:-100, x:-24`) so it never
  clips. Flip it back when the cursor moves left, toward the legend.
- Legend statuses (IDLE / DRAWING… / DONE ✓) all use **one colour**. The text already
  carries the meaning.
- Leave out unless asked: progress or percent HUDs, a tagline, dashed cursor-to-model
  link lines, selection or corner brackets, and stray ticks on a single label.
- Keep it calm: no neon, particles, glows or gradients. Use smooth eases and short holds.

## Adapting

- **Other subjects:** a bridge (piers → deck → cables → review), a product exploded view,
  a floor plan, or a UI being laid out (frames → components → copy → QA). The same four
  beats work.
- **Length:** 8–10 s works best. About 0.75 s enter, 6 s build, about 1.8 s hold, about
  0.9 s clear.
- **Aspect:** 1:1 at 1080 suits LinkedIn. For 16:9 or 9:16, move the legend above or below
  the workspace and re-centre the projection origin `OX/OY`.
- **Shift the whole workspace** with the `#stage` wrapper's `left`; don't edit every
  coordinate.
