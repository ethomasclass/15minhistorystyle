# Ep 3 look-dev audit (Dec 1, 2026)

Scope: the 3D diorama shots (cold open r5, Kawit, ch 3 r1, ch 4-5, ch 6-7) against the Flow plates in `ep3/flow/in/`
and the Ep 1 style reference. The look itself is fixed (soft-lit low-poly sets, flat travel-poster cards). This is about
execution inside it. Desk, map and quote sequences were not reviewed.

- Code: `ep3/blender/look_v2.py` in the render repo (opt-in switches; nothing changes unless a scene asks).
- A/B sheets: `C:\15minhistory_renders\ep3\previews\lookdev\ab_k2.jpg`, `ab_cs2.jpg`, `ab_b1.jpg`, `ab_n1.jpg`
  (copies of `tests/ep3_preview/lookdev/ab_<shot>.jpg`). Each shows before, the adopted set together, a detail crop,
  and every switch alone.
- Log: `ep3/blender/NOTES_lookdev.md`.

## Where the plates are richer than the renders

1. **Figures are lit by the scene.** In the plates a figure in the sun is warm and one in a doorway is in the shade
   colour. Our cards carry their own light (see finding 1).
2. **Two or three values, grouped.** A plate reads as lit / shade / dark accent. The renders have continuous soft
   gradients on the sets and unshaded cards on top.
3. **Paper white and ink black.** No plate reaches pure white or pure black. The renders clip both: the Kawit shirts and
   the Faneuil globes at white, the Faneuil audience at black.
4. **Coloured shadows.** Plate shadows are blue-violet on cream (the ch 4-5 hull). Ours are grey-green.
5. **Designed skies and built-up big planes.** Plates use flat banded skies with large cloud shapes, and break every large
   wall into panels, courses or windows.

## Findings, ranked by impact against cost

| # | Finding | Fix | Cost | Tested | Verdict |
|---|---------|-----|------|--------|---------|
| 1 | Cards are not lit by the scene | `cardlight` | low | yes | adopt |
| 2 | No print stage: pure black and clipped white | `grade` + `levels` | low | yes | adopt |
| 3 | Dark figures merge into one mass | `rim` | low | yes | adopt (interiors and night full, daylight light) |
| 4 | Cards float where there is no sun shadow | `contact` | low | yes | adopt (small gain) |
| 5 | Grey shadows, soft sun | `key` | low | yes | not a default; per-scene colour script |
| 6 | Foreground row as bright as the subject | `fgdark` | low | yes | per shot only |
| 7 | No paper stock | `paper` | low | yes | dropped |
| 8 | Sprite sets differ in range and outline | per-set table | medium | measured | do next |
| 9 | Skies and clouds are the same in every scene | sky kit | medium | no | do next |
| 10 | Large flat fills | per scene | medium-high | no | per scene |
| 11 | Cross-fade ghosts, motion feel | hook | medium | no | do next |
| 12 | Bloom blobs, composition notes | per scene | low | no | per scene |

### 1. Cards are not lit by the scene (highest impact)
- **What's wrong:** `render/cards_hook.py` `_card_material` gives every card a Lambert shader on a camera-facing plane
  plus a flat 0.45 emission. Brightness then depends on the angle between the lens and the sun, not on where the figure
  stands.
  - Kawit K2 f0-f66: the foreground shirts clip to flat yellow-white and lose every fold (sun behind the lens).
  - Kawit K2: Bautista and Aguinaldo glow at full brightness inside a dark hall.
  - ch 6-7 N1-N4 and ch 4-5 SH1: the scenes patch it by hand (`EMIT`, `SHADE` multiply handlers per card name).
- **Fix (`cardlight`):** the card reads the light that reaches it, cast shadows included, with a normal turned to the key
  light, and maps it to two poster tones: a lit tone carrying the light's hue and a shade tone carrying the ambient
  colour. A backlit card is in shade. The lit tone is capped at the sprite's own colour, so it never clips.
- **Result:** K2 shirts keep their drawing; Bautista sits in the room's shade; N1 figures are warm on the lantern side
  with no hand-tuned values; CS2 colours are cleaner.
- **Where:** shared default for `ep3/blender/` through `look_v2.py`. Then delete the per-scene `EMIT` / `SHADE` hacks.
- **Watch:** a hero in shade can read dark (Bautista). Light him with a real lamp in the scene, not a card override.

### 2. No print stage (high impact, near-zero cost)
- **What's wrong:** frames leave through the Standard view transform with only a 1-3% lift/gain. B1's audience is one
  black mass; B1's globes and K2's shirts sit at clipped white.
- **Fix (`grade`):** one RGB-curves node built in display space: a mild S-curve between an ink black (#0f1017) and a paper
  white (#fbf4e0), cooler shadows, warmer lights, saturation +7%. Night uses a lower ink and a gentler curve.
- **Fix (`levels`):** the same idea on the sprites before lighting: white to cream, black to ink, so cards share the sets'
  range.
- **Result:** clear on B1 (the audience separates, the hall keeps its warmth) and K2 (thatch and sky gain colour). Subtle
  on CS2. Neutral on N1.
- **Where:** shared default.

### 3. Dark figures merge (high impact on interiors and night)
- **What's wrong:** B1 f0-f208: 300 black coats and hats with no edges between them. N1: figures sink into the ground.
- **Fix (`rim`):** a thin lighter edge on the side of each card that faces the key light, off in shade. It is a flat
  paper-cut edge, not a glow.
- **Result:** B1 is the best single improvement in the test: every hat and shoulder reads. In daylight a strong rim looks
  like a sticker outline (first K2 and CS2 tests), so daylight strength is 0.35 against 0.6 indoors and at night.
- **Where:** shared default, strength by mood.

### 4. Cards float without a sun shadow (medium-low impact)
- **Fix (`contact`):** a soft dark ellipse under each card. Visible on the CS2 stage plank and under the N1 sentries;
  invisible under seated or crowded cards.
- **Where:** shared default. It cannot follow sloped ground; turn it off for cards on steep terrain.

### 5. Shadow colour and sun hardness (taste; not a default)
- **What's wrong:** CS2's hull shadows are grey-green where the plate has blue-violet on cream; suns are 1.8-3 degrees
  wide, so shadow edges are soft where the plates are crisp.
- **Fix (`key`):** a 0.7 degree, slightly warmer sun; the ambient hue pushed to blue-violet at the same luminance.
- **Result:** K2 shows no change. CS2's hull turns from cool grey to warm mauve: closer to the plate's shadow colour, but
  it also removes the navy-grey paint read. It does not clearly help, so it is out of the default set.
- **Where:** set these per scene in each scene's `LOOK` tuple (a colour script: one sun colour, one shadow colour, one
  haze colour per time of day), not as a global switch.

### 6. Foreground staging (per shot)
- **Fix (`fgdark`):** cards nearer than about half the focus distance drop into the shade tone, as the plates' front row
  does. On K2 it calms the shirts but muddies them; with `cardlight` on it is not needed. Keep for shots where a near
  figure frames the subject.

### 7. Paper stock (dropped)
- `paper` adds a static tooth and a 14% vignette. The tooth is invisible at preview size and risks shimmer after video
  compression; the vignette alone does not justify a switch. Dropped.

### 8. Sprite sets differ (measured, not yet fixed)
- Across 96 sets the 98th-percentile brightness runs 0.48 to 1.00 (sd 0.13), median luminance 0.08 to 0.97, and the share
  of dark edge pixels 0 to 0.91 (some sets have ink outlines, some none).
- `levels` narrows the range for free. The proper fix is a per-set table written by the cutter
  (`ep3/tools/cut_cards_ep3.py`): white point, black point and saturation per set, applied in the card material. Outlines
  can only be unified at the Flow prompt (ask for no outline) or by eroding dark edge pixels in the cutter.

### 9. Skies are the same everywhere
- Every scene uses one two-stop gradient and the same puff clouds (ch 3 M1-M5, ch 4-5 CS1/MB1, Kawit K0).
- Recommend a small sky kit in `ep3/blender/`: a three-stop gradient with a warm horizon band, and flat layered cloud
  shapes at two or three depths, chosen per scene with the colour script. Not built here.

### 10. Large flat fills
- ch 3 M3/M4 (fort wall and beach), ch 3 M1/M5 (fields), Faneuil's walls and ceiling (the plate has arched windows and a
  coffered ceiling; the set has a cream wash). `ep1/blender/look.py` facets at 0.06 amplitude barely show.
- Per scene: raise facet amplitude to 0.10-0.14 on planes over a quarter of the frame, add courses or panels, and model
  the plate's large features.

### 11. Motion
- The v3 cross-fade shows as a stippled ghost through hashed alpha (ch 4-5 CS2 around 3 s; SH1 f50). Recommend a
  two-frame fade or a cut on twos.
- Stills cannot prove motion changes; none were tested here.

### 12. Per-scene notes
- Faneuil B1: the gallery globes bloom into white blobs that hide the bunting. Make them warm orange discs as in the plate.
- ch 3 M-shots: the horizon splits the frame and the mid-ground is empty.

## What to adopt series-wide

`LOOK_V2=all` = `cardlight, levels, rim, contact, grade`. Load `ep3/blender/look_v2.py` before `render/cards_hook.py`.
Then remove the per-scene card `EMIT` / `SHADE` handlers, and move shadow and sun colour into a per-scene colour script.

## Render cost (50%, 32 samples, seconds per frame)

| Shot | Cards | Before | `grade` only | Adopted set |
|------|-------|--------|--------------|-------------|
| CS2 | 7 | 0.59 | 0.67 | 0.73 |
| N1 | 3 | 0.65 | 0.73 | 0.77 |
| B1 | ~300 static | 0.97 | 1.04 | 1.72 |
| K2 | 244 | 1.37 | 1.43 | 3.36 |

- `grade`: about +0.07 s per frame.
- The card switches share one material, so they cost the same whether one or all are on: about +0.1 s with a few cards,
  +0.7 s for B1, +2.0 s for K2's crowd. `contact` adds one small object per card.
- The crowd cost has not been profiled (shader or the per-frame Python); it is the first thing to optimise.

## Not verified
- Motion: every test is a still. The card tones under a moving cast shadow, and the rim during cross-fades, are unseen.
- Full resolution, and scenes not tested (cold open, ch 3, stokehold SH1, the Senate).
- N4 was replaced by N1 for the night test, because N4's cards are too small to judge.
