# Shared brief for the Ep 3 scene agents (research, shot plan, Flow plates, sprites)

Dec 1, 2026. Read this whole file, then your scene's part of the launch prompt. Ellis wants the remaining 3D scenes
started in parallel, "making sure we are developing enough sprite facings to get good looking animated movement."

## Your job, in order
1. **Research the staging** (what the place, people, clothes and objects looked like at that date). Use the facts already
   gathered first: `../FACTS.md`, `../research_v2/*.md`, `../research/sources/`. Add what's missing with web searches
   (prefer primary sources, museums, government history offices). Write `research_v2/FACTS_<scene>.md`: each fact with
   its source URL, and a "Staging use" line. Flag anything unconfirmed. **No likeness of real people** (generic figures,
   simplified faces), period-accurate clothing, no caricature, **no violence shown** (the script's rules).
2. **Write the director's shot plan** `scenes/<scene>_SHOTS.md`, modelled on `../KAWIT_SHOTS.md` and
   `../COLD_OPEN_SHOTS.md`: the director's read (what the scene must make the viewer feel), accuracy notes, then one row
   per shot with **the VO line it plays under** (from `../script/SCRIPT.md`), lens, camera rig and move, focus, light,
   life and sound. Cut on motion, a soft foreground layer in every shot, eased moves with no dead stops, light that tells
   the time. List the plates and the sprites each shot needs.
3. **Flow plates** (set inspiration, before any Blender build): 3-5 plates per set, x1 each, the series style block (below).
   At least: an establishing view, the hero angle of the key shot, a reverse if the plan has one, and a modelling detail
   sheet on cream.
4. **Sprites, facing v3** (`FACINGS_V3.md`, read it): concepts first, then the full kit for every character that moves,
   T1-T3 + poses for background figures. **Reuse existing sets** where the era and look fit (render repo
   `tests/lookdev/assets/sprites/c_*`; e.g. `c_us_inf` 1898 US infantry, `c_spanish`, `c_us_c9` 1901 9th Infantry,
   `c_marine`, `c_seaman`, `c_ph_man/woman/child` 1898 villagers, `c_nyc_gent/woman/clerk`, `c_gentleman`, `c_townsman`,
   `c_preacher`, `c_businessman`). A reused set still needs the v3 top-up sheets it lacks (T1-T3, missing walks): use one of
   its cut cells (or its old Flow sheet, `ep2/flow/in/`) as the concept.
5. **File and log.** Plates to `flow/in/<scene>/`, sprite sheets to `flow/in/sprites/sprite_<id>_<code>.jpg`, concepts as
   `flow/in/<scene>/concept_<id>.jpg`. Keep `scenes/<scene>_LOG.md` as you go (what's done, takes, problems, a table of
   every sprite sheet with its figures left to right). **Do not cut sprites or edit render-repo code**: cutting happens later
   in one pass, and Blender builds are queued one at a time.

**Generation budget:** about 35 Flow generations per agent. Spend them on the hero characters' full kits first. If you run
out, list what's left in your log.

## Paths
- Project: `C:\15minhistorystyle\projects\American_Imperialism\` (here `../` from this folder is `ep3/`).
- Render repo (read only for you): `C:\Imperialism-Video\.claude\worktrees\american-imperialism-ep3-plan-068eb9`.
- Never use the D: drive (its file system is corrupted). Don't commit anything.

## Pose guides
- Existing walk guides in Flow: `PG_front_a`, `PG_q_front_a`, `PG_profile_a`, `PG_q_back_a`, `PG_back_a` (plus `_b`),
  `PG_TURN_a`, `PG_SIT_a`. Colour code: the character's RIGHT arm/leg dark, LEFT light; frames 1-3 = left contact, down,
  passing.
- A guide library for the v3 turnarounds (T1-T3 at 22.5-degree steps) and common poses (pointing, waving, hat raised,
  applauding, hand on heart, holding up, reading, carrying, pulling a rope, rifle at rest / on shoulder, looking up,
  kneeling, sitting, arms crossed) is being built right now. When it's ready, `flow_templates/pose_guides/GUIDES_READY.md`
  will list the Flow asset names.
- **Order of work:** research, shot plan, plates and concepts first. Then check for `GUIDES_READY.md`:
  - **If it exists,** make every sprite sheet with **the concept + the matching guide** attached.
  - **If it doesn't,** make the walk sheets with the existing walk guides, and leave T1-T3 and the poses until it does.
    Check again before you finish, and note in your log anything left waiting on guides.

## Google Flow (Claude in Chrome)
- Load the Chrome tools in one ToolSearch call: `select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__find,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__browser_batch,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__file_upload,mcp__claude-in-chrome__tabs_close_mcp`.
- **Other agents are using Flow at the same time.**
  - **Open your own new tab** (tabs_create_mcp) at the project `https://flow.google.com/project/b09be65b-1ecc-4a38-9ce9-e5ca9009fa8f`
    ("EP3 · Cold Open", which holds the style reference, the templates and the pose guides). Work only in your tab and close it
    when done.
  - Prefer clicking by ref (`find`) and JavaScript over coordinate clicks. Screenshots can show another tab if yours isn't
    in front.
- **Collections:** create your own in the left Library panel ("Create collection" button, then type the name), prefixed with
  your scene code, e.g. `EP3 CH9 · 01 Plates`, `EP3 CH9 · 02 Concepts`, `EP3 CH9 · 03 Sprites · marine00`. Collections list
  newest first, so create 01 first.
- **Assistant side panel:** start a fresh session ("Open session history", then "Create new session"): one for plates, and one per
  character for sprites. **One image per message, x1, Nano Banana 2.1** (the default).
  - Attach with "Add ingredients to the prompt box", then type in "Search assets", then "Add to prompt". Max two attachments:
    the plates take the style reference `1_style_reference.jpg` + `concept_ph_town_1901.jpg` (or another plate of yours);
    the sprite sheets take `TEMPLATE_v3_three_figures` or a pose guide, + the concept.
  - After a send, attachments clear; follow-ups in the same session say "same style / same character / same rules".
- **Helpers** (inject in your tab once, and again after any reload):
```js
window.__panelImgs = () => [...document.querySelectorAll('img')].filter(i=>i.getBoundingClientRect().left>1280 && i.naturalWidth>300 && (i.alt||'')!=='Ingredient image');
window.__sendBtn = () => [...document.querySelectorAll('button')].filter(x=>(x.getAttribute('aria-label')||x.innerText||'').includes('Start generation')).pop();
window.__box = () => [...document.querySelectorAll('textarea,[contenteditable="true"],[role="textbox"]')].filter(e=>{const r=e.getBoundingClientRect(); return r.left>1200 && r.width>50;}).pop();
window.__tok = 0; window.__seenP = new Set();
window.__lastPanelT = async (nm, tok)=>{ const p=window.__panelImgs(); if(!p.length) return null; const i=p[p.length-1]; const u=(i.currentSrc||i.src); if(window.__seenP.has(u)) return null; if(tok!==window.__tok) return 'stale'; window.__seenP.add(u); const b=await fetch(u.replace(/=s\d+-rw$/,'=s0')).then(r=>r.blob()); const a=document.createElement('a'); a.href=URL.createObjectURL(b); a.download=nm; document.body.appendChild(a); a.click(); a.remove(); return nm;};
window.__go = (nm) => { const b = window.__sendBtn(); if(!b || b.disabled) return 'button-disabled'; window.__tok++; const tok=window.__tok; window.__seenP = new Set(window.__panelImgs().map(i=>i.currentSrc||i.src)); b.click(); window.__grabResult='pending'; (async()=>{ const t0=Date.now(); while(Date.now()-t0<240000 && tok===window.__tok){ const r=await window.__lastPanelT(nm, tok); if(r){ if(r!=='stale') window.__grabResult=r; return; } await new Promise(r=>setTimeout(r,3000)); } })(); return 'sent'; };
```
  - **Each generation:**
    1. `window.__box().focus()` (javascript_tool).
    2. Type the prompt (computer `type`), wait 1 s.
    3. `window.__go('<unique_name>.jpg')`; if it returns 'button-disabled', wait 1 s and retry.
    4. Wait about 60-70 s, then read `window.__grabResult`. The file lands in `C:\Users\ellis\Downloads\`.
    5. Move it into place, and LOOK at it (Read the image) before going on.
  - **Name every file with your scene prefix** so parallel agents never collide.
  - If the grab misses, fetch the last panel image by hand: its URL with `=s0`.
- **Gotchas:**
  - The side panel can collapse after a result. A coordinate click then opens a grid image in the editor: press the
    page's back arrow.
  - Flow follows the concept's background colour, so always say "flat pure #00FF00, NOT cream or grey".
  - Flow sometimes draws template box lines or a corner label (the cutter strips them).
  - Flow sometimes draws four figures, or returns the concept itself. Keep what works and log it.
  - Flow sometimes skips a request and labels the next one its own way. Match files by what's in them.
  - A clicked asset row in the search list can open a "report content" tab: close it.
- **Uploading a local image** (e.g. an old cut cell as a concept):
  1. Copy it into the session scratchpad first.
  2. Patch the input: `if(!window.__patched){const o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){if(!this.isConnected){this.style.display='none';document.body.appendChild(this);}this.setAttribute('data-claude-file','1');return;}return o.call(this)};window.__patched=true;}`
  3. Click "Upload media" in the asset menu.
  4. Find `input[data-claude-file]` and use file_upload on its ref.

**Series style block** (paste at the start of a plates session; later messages say "same style as before"):
```
Style for every image in this session: a mid-century retro travel-poster illustration made of flat, faceted shapes, matching the first attached image for style and the second attached image (a plate already made for this series) for palette and level of detail. Every shape one flat colour with crisp, slightly angular edges, lit from one side with a lighter plane and a darker plane. No outlines, no gradients, no airbrushing, no brushstrokes, no photographic or 3D-render look. A faint aged-paper grain. Palette: paper cream, dusty sky blue, sea teal-grey, olive and moss greens, warm stone, slate grey, wood browns, brick red, ink; one small spot colour of burnt orange, dusty pink or mustard. Rules: historically accurate for the year and place given; no text, letters, numbers or symbols anywhere; no frame, border or margin; no people unless the item says so; no violence. 16:9 landscape at the highest resolution. These are references for 3D models: show the place clearly and completely.
```
**Character sheets:** flat pure #00FF00 background, no shadows, no ground line, no boxes, lines or labels, the series' flat
poster figures with simplified faces, full figure, same size, wide gaps so nothing touches.

**Sprite-sheet attachments (lesson, Dec 1, from the first round of scene agents):**
- With a multi-view concept sheet attached, Flow copies its layout and ignores the guide.
- So attach a **single-figure crop** of the concept (the front view only, cropped locally and uploaded) plus **one guide**.
  Add to every prompt: "Do NOT copy the concept sheet's layout or views: the directions come ONLY from the attached guide."
- Flow rarely draws a true 22.5-degree view (it comes out about 35-50). Log each figure's actual bearing for the cutter rather
  than spending edits on it.
- A drawn rope in a rope-pull pose fights the 3D rope: the cutter erases it (`officer_rope_cells.py`).

**Body proportions (rule, Dec 1, after Ellis noticed the Kawit sprites looked short and big-headed):**
- Every character concept and every sprite-sheet prompt must say: **"realistic adult proportions, about 7.5 heads tall, a
  normal adult head size (not big-headed, not chibi or cartoon-cute), long legs."** (Children: say their age and "child
  proportions".)
- Flow defaults to stocky ~6-head figures when this is missing. The Kawit batch came out 5.2-6.4 heads against about 7 for
  the earlier soldier sets.
- **Measure before accepting a concept:** head height = top of the head (or hat) to the narrowest point of the neck; total
  height divided by that should be **7-7.5** (a hat adds a little). If it's under 6.8, regenerate the concept with the
  proportions stated more strongly. Fix it at the concept stage: the sprite sheets copy the concept.
- **One adult scale for every group in a shared scene:** no ethnicity drawn or scaled visibly shorter or bigger-headed than
  another.

## Report (under 300 words)
- What you researched (key facts, and anything unresolved).
- The shot plan path.
- Plates made, and the sprite sets with the sheets done per set.
- What's left (including anything waiting on guides).
- Problems.
