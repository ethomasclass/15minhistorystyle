# Ep 2 copy of ep1/tools/brand_beats.py (Nov 28): Ep 2 title, end-screen VO (ch12), the closing cue carried on, renders on D:.
# The channel beats for Ep 1, made the way the recent Chunk History videos have them (Balloon_War/v2 is the reference):
#   intro.mp4       the 5.5 s Chunk intro with its jingle, as it plays after the cold open (cut from the finished
#                   Paper Bombs render, where the Remotion ChannelIntro renders it: 165 frames from 75.20 s)
#   title.mp4       the 5 s title card after it (TitleCard: dimmed scene, orange highlighter title, teal subtitle,
#                   handwritten dates; stamp at frame 4)
#   break.mp4       the logo snap between chapters (LogoBreak, the 44-frame lead: the coral quarter locks onto the teal
#                   mark with the chunk_snap click; cut from Paper Bombs at 161.87 s, the click from sfx/chunk_snap.wav
#                   at 0.3, trimmed before its page turn as the kit does)
#   endscreen.mp4   the 20 s end screen (EndScreen.tsx layout: logo lockup, THANKS FOR WATCHING, two video slots and a
#                   subscribe circle in the YouTube end-screen positions, one coral prop, the credits tag)
#   subscribe.png   the "subscribe ↓" note for the mid-video reminder (the kit's Note, teal, lower right)
# No Remotion here (none is installed): the title card and end screen are HTML pages, one frame each, screenshotted
# by headless Edge at 1920x1080, with the brand fonts. Everything sits inside the outer 5% (SAFE = 96 px).
#   python tools/brand_beats.py [intro title break end note]      (default: all) -> renders/brand/
import os, shutil, subprocess, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.path.abspath(os.path.join(EP, '..', '..', '..'))
OUT = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/brand'
TMP = os.path.join(EP, 'build', 'brand_frames')
FONTS = os.path.join(REPO, '.claude', 'skills', '15-minute-history', 'assets', 'template', 'public', 'fonts')
BRAND = os.path.join(REPO, 'brand', 'chunk-history', 'final')
SFX = os.path.join(REPO, 'sfx')
SNAP = os.path.join(REPO, 'projects', 'American_West', 'ep1', 'public', 'sfx', 'chunk_snap.wav')
MUSIC = os.path.join(EP, 'music')
BW = os.path.join(REPO, 'projects', 'Balloon_War', 'v2', 'renders', 'Balloon_War_v2_1080p.mp4')
KIT = 'C:/Imperialism-Video/renders'
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
W, H, FPS = 1920, 1080, 30

TITLE, SUBTITLE, DATES = 'OUTSIDE THE GATE', 'Cuba and the Spanish-American War', '1895 – 1898'
TEAL, CORAL, ORANGE, INK = '#2FE0C4', '#FF6F61', '#FF9F1C', '#111111'


def url(p):
    return 'file:///' + p.replace('\\', '/')


def ff(*args):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *args], check=True)


FONT_CSS = ''.join(
    f"@font-face{{font-family:'{fam}';src:url('{url(os.path.join(FONTS, fn))}')}}"
    for fam, fn in (('Abril Fatface', 'AbrilFatface.woff2'), ('Nanum Pen Script', 'NanumPenScript.woff2'),
                    ('IBM Plex Mono', 'IBMPlexMono.woff2'), ('Playfair Display', 'PlayfairDisplay-900.woff2')))

BASE_CSS = (FONT_CSS + 'html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#0b0a08}'
            '.abs{position:absolute}'
            '.note{position:absolute;font-family:"Nanum Pen Script";white-space:nowrap;transform-origin:left center}'
            '.hl{position:absolute;display:flex}'
            '.hl .box{position:absolute;inset:0;transform-origin:left}'
            '.hl .t{position:relative;font-family:"Abril Fatface";line-height:1.05;white-space:nowrap}')

# the Highlight's torn top and bottom edges (40 steps, up to 9% deep), seeded so every frame tears the same way
import random as _r


def torn(seed):
    r = _r.Random(seed)
    top = [f'{i / 40 * 100:.1f}% {r.random() * 9:.1f}%' for i in range(41)]
    bot = [f'{i / 40 * 100:.1f}% {100 - r.random() * 9:.1f}%' for i in range(40, -1, -1)]
    return 'polygon(' + ','.join(top + bot) + ')'


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(f, f0, f1, v0=0.0, v1=1.0):
    return v0 + (v1 - v0) * clamp((f - f0) / (f1 - f0)) if f1 != f0 else v1


def ease_out(t):
    return 1 - (1 - t) ** 3


def highlight(text, x, y, size, at, f, seed=3, rot=0):
    wipe = lerp(f, at, at + 8)
    op = lerp(f, at + 3, at + 7)
    return (f'<div class="hl" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)">'
            f'<div style="position:relative;padding:{size * .1:.0f}px {size * .22:.0f}px {size * .06:.0f}px">'
            f'<div class="box" style="background:{ORANGE};clip-path:{torn(seed)};transform:scaleX({wipe:.3f})"></div>'
            f'<div class="t" style="font-size:{size}px;color:{INK};opacity:{op:.3f}">{text}</div></div></div>')


def note(text, x, y, size, at, f, color=TEAL, rot=-4, dur=10):
    """the kit's Note: Nanum Pen Script at 1.55x, written on left to right over `dur` frames"""
    p = lerp(f, at, at + dur)
    if p <= 0:
        return ''
    return (f'<div class="note" style="left:{x}px;top:{y}px;font-size:{size * 1.55:.0f}px;color:{color};'
            f'transform:rotate({rot}deg);clip-path:inset(-20% {100 - p * 100:.1f}% -20% -5%)">{text}</div>')


def shoot(html, png):
    page = png[:-4] + '.html'
    with open(page, 'w', encoding='utf-8') as fh:
        fh.write(html)
    if os.path.exists(png):
        os.remove(png)
    prof = os.path.join(os.environ.get('TEMP', '/tmp'), 'brand_beats_profile')
    subprocess.run([EDGE, '--headless=new', f'--user-data-dir={prof}', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=1', '--allow-file-access-from-files', '--virtual-time-budget=1500',
                    f'--window-size={W},{H}', f'--screenshot={png}', url(page)], check=True, capture_output=True, timeout=120)
    for _ in range(80):
        if os.path.exists(png):
            break
        import time
        time.sleep(0.25)
    os.remove(page)


def frames_to_mp4(name, frames, total, out, audio_filter=None, audio_inputs=()):
    """render the distinct frames (dict frame -> html), then hold each until the next one, `total` frames in all"""
    d = os.path.join(TMP, name)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    keys = sorted(frames)
    for k in keys:
        shoot(frames[k], os.path.join(d, f'{k:04d}.png'))
        print(f'  {name} frame {k}', flush=True)
    lst = os.path.join(d, 'list.txt')
    with open(lst, 'w') as fh:
        for i, k in enumerate(keys):
            nxt = keys[i + 1] if i + 1 < len(keys) else total
            fh.write(f"file '{k:04d}.png'\nduration {(nxt - k) / FPS:.6f}\n")
        fh.write(f"file '{keys[-1]:04d}.png'\n")
    args = ['-f', 'concat', '-safe', '0', '-i', lst]
    for a in audio_inputs:
        args += a
    vf = f'fps={FPS},format=yuv420p'
    if audio_filter:
        args += ['-filter_complex', audio_filter, '-map', '0:v', '-map', '[a]']
    else:
        args += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', f'{1 + len(audio_inputs) - len(audio_inputs)}:a']
    args += ['-vf', vf, '-frames:v', str(total), '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-r', str(FPS),
             '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', f'{total / FPS:.4f}', out]
    ff(*args)


# ---------------------------------------------------------------- intro and break: cut from the Paper Bombs render
def make_intro():
    ff('-ss', '75.2', '-i', BW, '-frames:v', '166', '-t', f'{166 / FPS:.4f}', '-c:v', 'libx264', '-preset', 'medium',
       '-crf', '16', '-r', str(FPS), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
       '-af', f'afade=t=out:st={166 / FPS - 0.25:.3f}:d=0.25', os.path.join(OUT, 'intro.mp4'))


def make_break():
    n = 45
    ff('-ss', '161.8667', '-i', BW, '-ss', f'{16 / FPS:.4f}', '-i', SNAP,
       '-filter_complex', f'[1:a]atrim=0:{20 / FPS:.4f},afade=t=out:st={17 / FPS:.4f}:d={3 / FPS:.4f},volume=0.3,'
                          f'aresample=48000,apad,atrim=0:{n / FPS:.4f}[a]',
       '-map', '0:v', '-map', '[a]', '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
       '-r', str(FPS), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', os.path.join(OUT, 'break.mp4'))


# ---------------------------------------------------------------- title card
def make_title():
    bg = os.path.join(TMP, 'title_bg.jpg')
    os.makedirs(TMP, exist_ok=True)
    ff('-ss', '3.0', '-i', 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/ep2_preview/santiago/motion/wide_noon.mp4', '-frames:v', '1', '-q:v', '2', bg)
    frames = {}
    for f in list(range(0, 36)):
        body = (f'<div class="abs" style="inset:0;background:url(\'{url(bg)}\') center/cover;opacity:0.4"></div>'
                f'<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(11,10,8,0.85) 0%,rgba(11,10,8,0.55) 55%,rgba(11,10,8,0.15) 100%)"></div>'
                f'<div class="abs" style="inset:0;box-shadow:inset 0 0 260px rgba(0,0,0,0.75)"></div>'
                + highlight(TITLE, 200, 360, 132, 4, f)
                + f'<div class="abs" style="left:250px;top:590px;font-family:\'Abril Fatface\';font-size:64px;color:{TEAL};'
                  f'opacity:{lerp(f, 14, 20):.3f};white-space:nowrap">{SUBTITLE}</div>'
                + note(DATES, 1250, 700, 60, 24, f, rot=-5))
        frames[f] = f'<html><head><style>{BASE_CSS}</style></head><body>{body}</body></html>'
    total = 150
    frames_to_mp4('title', frames, total, os.path.join(OUT, 'title.mp4'),
                  audio_inputs=[['-i', os.path.join(SFX, 'stamp.wav')]],
                  audio_filter=f'[1:a]volume=0.3,adelay=133|133,aresample=48000,apad,atrim=0:{total / FPS:.4f}[a]')


# ---------------------------------------------------------------- end screen (EndScreen.tsx layout)
SLOTS = {'videoA': (1204, 240, 520, 292), 'videoB': (1204, 640, 520, 292), 'subscribe': (380, 760, 150)}   # Ep 2: smaller, more room above and below (Ellis, Nov 28)
END_FRAMES = 20 * FPS
# the voiced line (tools/vo_subscribe.py -> public/audio/end_thanks.wav): "Thanks for watching. If you want more stories
# like this one, subscribe, and I'll see you next time." It starts END_VO_AT seconds in; the notes land on its words.
END_VO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'audio', 'ch12_end_screen.wav')
END_VO_AT = 1.0
T_MORE, T_SUB = round((END_VO_AT + 4.34) * FPS), round((END_VO_AT + 6.38) * FPS)   # Ep 2: "Philippines", "subscribe"   # "more" and "subscribe"
# the music is ch09's track carried on with no gap: ch09 plays ai_reckoning from 20.0 s for its 86.27 s
END_CUE, END_CUE_IN, END_CUE_VOL = 'Back to the Question - 1', 67.08, 0.10   # cue_times.json E2_T9b: end screen starts 67.08 s into the file


def end_cue_vol():
    """Ep 2: the closing cue at the bed level (-32 LUFS) from its measured loudness, so the join from ch 11 doesn't step"""
    try:
        r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', os.path.join(MUSIC, END_CUE + '.mp3'), '-af', 'ebur128',
                            '-f', 'null', '-'], capture_output=True, text=True).stderr
        import re as _re
        return 10 ** ((-32.0 - float(_re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])) / 20)
    except Exception:
        return END_CUE_VOL


def end_audio_filter(total):
    return (f'[1:a]atrim=start={END_CUE_IN:.3f},asetpts=PTS-STARTPTS,volume={end_cue_vol():.4f},afade=t=out:st={total / FPS - 3:.2f}:d=3,'
            f'aresample=48000[m];'
            f'[2:a]volume=0.28,adelay=133|133,aresample=48000[s1];'
            f'[3:a]atrim=0:{36 / FPS:.4f},volume=0.3,adelay=333|333,aresample=48000[s2];'
            f'[4:a]aresample=48000,adelay={int(END_VO_AT * 1000)}:all=1[vo];'
            f'[m][s1][s2][vo]amix=inputs=4:normalize=0:duration=first,apad,atrim=0:{total / FPS:.4f}[a]')


def make_endaudio():
    """the end screen's sound only, remixed onto its existing picture (no re-shoot of the frames)"""
    src = os.path.join(OUT, 'endscreen.mp4')
    tmp = os.path.join(TMP, 'endscreen_remix.mp4')
    total = END_FRAMES
    ff('-i', src, '-i', os.path.join(MUSIC, END_CUE + '.mp3'), '-i', os.path.join(SFX, 'stamp.wav'), '-i', SNAP, '-i', END_VO,
       '-filter_complex', end_audio_filter(total), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
       '-ar', '48000', '-ac', '2', '-t', f'{total / FPS:.4f}', tmp)
    shutil.move(tmp, src)
    print('end screen music at', round(end_cue_vol(), 4))


def ship_svg():
    """the topic prop: one of the board map's steamships, cut out in coral with the teal trace"""
    return (f'<svg width="330" height="190" viewBox="-80 -80 160 92" style="overflow:visible">'
            f'<g stroke="{TEAL}" stroke-width="5" stroke-linejoin="round" paint-order="stroke">'
            f'<circle cx="-36" cy="-68" r="11" fill="#f2b3a8"/><circle cx="-19" cy="-62" r="9" fill="#f2b3a8"/>'
            f'<circle cx="-6" cy="-53" r="7" fill="#f2b3a8"/>'
            f'<rect x="-9" y="-46" width="15" height="26" fill="#e85b4d"/>'
            f'<rect x="-32" y="-23" width="52" height="13" fill="#ffb2a8"/>'
            f'<path d="M-55,-10 L60,-10 L47,10 L-47,10 Z" fill="{CORAL}"/></g>'
            f'<g stroke="#7a2c24" stroke-width="2.4"><line x1="-38" y1="-10" x2="-38" y2="-54"/><line x1="32" y1="-10" x2="32" y2="-50"/></g>'
            f'<path d="M-50,4 L51,4 L47,10 L-47,10 Z" fill="#b8443a"/></svg>')


def end_frame(f):
    s = []
    a = s.append
    a('<div class="abs" style="inset:0;background:radial-gradient(ellipse at 40% 45%,#23201a 0%,#0b0a08 75%)"></div>')
    a('<div class="abs" style="inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,0.025) 0 2px,transparent 2px 64px)"></div>')
    # logo lockup: the mark turns in from -90 degrees (frames 6-18), the wordmark fades in (12-22)
    rot = -90 * (1 - ease_out(lerp(f, 6, 18)))
    a(f'<img class="abs" src="{url(os.path.join(BRAND, "chunk-history-mark.svg"))}" style="left:130px;top:100px;height:96px;'
      f'transform:rotate({rot:.1f}deg);opacity:{lerp(f, 6, 10):.2f}">')
    a(f'<img class="abs" src="{url(os.path.join(BRAND, "chunk-history-wordmark.svg"))}" style="left:252px;top:120px;height:56px;'
      f'opacity:{lerp(f, 12, 22):.2f}">')
    a(highlight('THANKS FOR WATCHING', 120, 240, 70, 2, f, seed=7, rot=-2))
    a(note('next time: the Philippines', 140, 380, 54, T_MORE, f, color='#ffffff', rot=-4, dur=16))
    # video slots: dark boxes with a teal frame drawn on over 12 frames, labelled
    for i, (key, label) in enumerate((('videoA', 'watch next'), ('videoB', 'more history'))):
        x, y, w, h = SLOTS[key]
        at = 10 + 8 * i
        if f >= at:
            per = 2 * (w + h)
            dash = per * lerp(f, at, at + 12)
            a(f'<svg class="abs" style="left:{x - 10}px;top:{y - 10}px;overflow:visible" width="{w + 20}" height="{h + 20}">'
              f'<g transform="rotate(-0.6 {w / 2 + 10} {h / 2 + 10})">'
              f'<rect x="10" y="10" width="{w}" height="{h}" rx="10" fill="rgba(8,8,6,0.55)" opacity="{lerp(f, at, at + 6):.2f}"/>'
              f'<rect x="10" y="10" width="{w}" height="{h}" rx="10" fill="none" stroke="{TEAL}" stroke-width="5" '
              f'stroke-dasharray="{dash:.0f} {per:.0f}"/></g></svg>')
            a(note(label, x + 18, y - 72, 50, at + 4, f, color='#ffffff', rot=-1.5, dur=10))
    # subscribe circle: dark disc with the mark, a coral ring drawn on, and the note above it
    cx, cy, r = SLOTS['subscribe']
    if f >= T_SUB:
        k = ease_out(lerp(f, T_SUB, T_SUB + 8))
        circ = 2 * 3.14159 * (r + 10)
        ring = circ * lerp(f, T_SUB + 2, T_SUB + 14)
        a(f'<svg class="abs" style="left:{cx - r - 20}px;top:{cy - r - 20}px;overflow:visible" width="{2 * r + 40}" height="{2 * r + 40}">'
          f'<g transform="translate({r + 20} {r + 20}) scale({0.85 + 0.15 * k:.3f})" opacity="{k:.2f}">'
          f'<circle r="{r}" fill="#15130f"/>'
          f'<image href="{url(os.path.join(BRAND, "chunk-history-mark.svg"))}" x="{-r * 0.55:.0f}" y="{-r * 0.55:.0f}" '
          f'width="{r * 1.1:.0f}" height="{r * 1.1:.0f}" opacity="0.9"/>'
          f'<circle r="{r + 10}" fill="none" stroke="{CORAL}" stroke-width="6" stroke-dasharray="{ring:.0f} {circ:.0f}" '
          f'transform="rotate(-90)"/></g></svg>')
        a(note('subscribe ↓', cx - 140, cy - r - 120, 66, T_SUB + 6, f, dur=12))
    # the prop: drops in and settles
    pk = ease_out(lerp(f, 28, 40))
    if pk > 0:
        a(f'<div class="abs" style="left:600px;top:{700 - 30 * (1 - pk):.0f}px;opacity:{pk:.2f};transform:rotate(-6deg);'
          f'filter:drop-shadow(0 10px 14px rgba(0,0,0,0.55))">{ship_svg()}</div>')
    a(f'<div class="abs" style="left:110px;top:996px;font-family:\'IBM Plex Mono\';font-size:22px;letter-spacing:2px;'
      f'color:rgba(237,231,220,0.7);opacity:{lerp(f, 24, 32):.2f}">IMAGE CREDITS IN THE DESCRIPTION</div>')
    return f'<html><head><style>{BASE_CSS}</style></head><body>{"".join(s)}</body></html>'


def make_end():
    frames = {f: end_frame(f) for f in range(0, T_SUB + 20)}
    frames.pop(0)
    frames[0] = end_frame(0)
    cue = os.path.join(MUSIC, END_CUE + '.mp3')
    total = END_FRAMES
    af = end_audio_filter(total)
    frames_to_mp4('end', frames, total, os.path.join(OUT, 'endscreen.mp4'),
                  audio_inputs=[['-i', cue], ['-i', os.path.join(SFX, 'stamp.wav')], ['-i', SNAP], ['-i', END_VO]], audio_filter=af)


def make_note():
    html = (f'<html><head><style>{BASE_CSS}html,body{{background:transparent}}</style></head><body>'
            + note('subscribe ↓', 1480, 850, 46, 0, 99, rot=-4) + '</body></html>')
    os.makedirs(TMP, exist_ok=True)
    png = os.path.join(TMP, 'note_raw.png')
    shoot(html.replace('<body>', '<body style="background:#00ff00">'), png)
    # key the green out (Edge's screenshot has no alpha)
    from PIL import Image
    import numpy as np
    a = np.asarray(Image.open(png).convert('RGB')).astype(int)
    g = (a[..., 1] - np.maximum(a[..., 0], a[..., 2]))
    alpha = np.clip(255 - (g - 40) * 3, 0, 255).astype(np.uint8)
    rgb = a.copy()
    rgb[..., 1] = np.minimum(a[..., 1], np.maximum(a[..., 0], a[..., 2]) + 40)        # despill
    im = Image.fromarray(rgb.astype(np.uint8)).convert('RGBA')
    im.putalpha(Image.fromarray(alpha))
    im.save(os.path.join(OUT, 'subscribe.png'))


# ---------------------------------------------------------------- (Nov 26) logo and title in one shot
def make_introtitle():
    """intro_title.mp4: the Chunk intro as it plays, then once the lockup has landed (frame 124) it lifts and shrinks to
    the top of the frame, the pitch room fades up behind it, and the episode title slaps in under it, all one shot (it
    replaces intro.mp4 + title.mp4 in the EDL)"""
    import numpy as np
    from PIL import Image
    from scipy import ndimage as nd
    intro = os.path.join(OUT, 'intro.mp4')
    d0 = os.path.join(TMP, 'introtitle_src')
    shutil.rmtree(d0, ignore_errors=True)
    os.makedirs(d0)
    ff('-i', intro, '-frames:v', '140', os.path.join(d0, '%04d.png'))         # 0001.png = frame 0
    F0, F1, TA, TOTAL = 124, 146, 142, 252                                      # lift starts/ends, title slaps, length
    # the lockup, matted off frame 130 as a solid shape (the dark letter insides stay opaque)
    a = np.asarray(Image.open(os.path.join(d0, '0131.png')).convert('RGB')).astype(np.float32)
    sat = (a.max(-1) - a.min(-1)) > 50
    solid = nd.binary_fill_holes(nd.binary_closing(sat, iterations=6))
    al = nd.gaussian_filter(solid.astype(np.float32), 0.8)
    lock = np.dstack([a, al * 255]).clip(0, 255).astype(np.uint8)
    lockp = os.path.join(TMP, 'it_lock.png')
    Image.fromarray(lock, 'RGBA').save(lockp)
    basep = os.path.join(d0, '0011.png')                                        # the empty stage, for behind it
    bg = os.path.join(TMP, 'title_bg.jpg')
    ff('-ss', '3.0', '-i', 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/ep2_preview/santiago/motion/wide_noon.mp4', '-frames:v', '1', '-q:v', '2', bg)
    CY0, CY1, S1 = 539, 300, 0.62                                               # lockup centre y, then its end y/scale

    def centred_hl(text, y, size, at, f, seed=3):
        wipe, op = lerp(f, at, at + 8), lerp(f, at + 3, at + 7)
        return (f'<div class="abs" style="left:0;width:{W}px;top:{y}px;display:flex;justify-content:center">'
                f'<div style="position:relative;padding:{size * .1:.0f}px {size * .22:.0f}px {size * .06:.0f}px;transform:rotate(-1.5deg)">'
                f'<div class="box" style="position:absolute;inset:0;transform-origin:left;background:{ORANGE};clip-path:{torn(seed)};transform:scaleX({wipe:.3f})"></div>'
                f'<div class="t" style="position:relative;font-family:\'Abril Fatface\';line-height:1.05;white-space:nowrap;font-size:{size}px;color:{INK};opacity:{op:.3f}">{text}</div></div></div>')

    frames = {}
    for f in range(F0, TA + 36):
        u = ease_out(lerp(f, F0, F1))
        sc, cy = 1 + (S1 - 1) * u, CY0 + (CY1 - CY0) * u
        body = (f'<img class="abs" src="{url(basep)}" style="left:0;top:0;width:{W}px;height:{H}px">'
                f'<div class="abs" style="inset:0;background:url(\'{url(bg)}\') center/cover;opacity:{0.38 * lerp(f, F0 + 4, F1 + 10):.3f}"></div>'
                f'<div class="abs" style="inset:0;box-shadow:inset 0 0 300px rgba(0,0,0,{0.8 * lerp(f, F0, F1):.3f})"></div>'
                f'<img class="abs" src="{url(lockp)}" style="left:0;top:0;width:{W}px;height:{H}px;'
                f'transform-origin:960px {CY0}px;transform:translateY({cy - CY0:.1f}px) scale({sc:.4f})">'
                + centred_hl(TITLE, 462, 122, TA, f)
                + f'<div class="abs" style="left:0;width:{W}px;top:690px;text-align:center;font-family:\'Abril Fatface\';font-size:64px;color:{TEAL};'
                  f'opacity:{lerp(f, TA + 10, TA + 16):.3f};white-space:nowrap;text-shadow:0 3px 16px rgba(0,0,0,0.9)">{SUBTITLE}</div>'
                + note(DATES, 1330, 790, 56, TA + 20, f, rot=-5))
        frames[f] = f'<html><head><style>{BASE_CSS}</style></head><body>{body}</body></html>'
    d = os.path.join(TMP, 'introtitle')
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    for k in sorted(frames):
        shoot(frames[k], os.path.join(d, f'{k:04d}.png'))
    for k in range(F0):                                                         # the intro itself, untouched
        shutil.copy(os.path.join(d0, f'{k + 1:04d}.png'), os.path.join(d, f'{k:04d}.png'))
    last = max(frames)
    for k in range(last + 1, TOTAL):
        shutil.copy(os.path.join(d, f'{last:04d}.png'), os.path.join(d, f'{k:04d}.png'))
    ff('-framerate', str(FPS), '-i', os.path.join(d, '%04d.png'), '-i', intro, '-i', os.path.join(SFX, 'stamp.wav'),
       '-filter_complex', f'[1:a]atrim=0:{F0 / FPS + 1.2:.3f},afade=t=out:st={F0 / FPS:.3f}:d=1.2,aresample=48000[j];'
                          f'[2:a]volume=0.3,adelay={int((TA + 4) / FPS * 1000)}|{int((TA + 4) / FPS * 1000)},aresample=48000[s];'
                          f'[j][s]amix=inputs=2:normalize=0,apad,atrim=0:{TOTAL / FPS:.4f}[a]',
       '-map', '0:v', '-map', '[a]', '-frames:v', str(TOTAL), '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
       '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ac', '2', os.path.join(OUT, 'intro_title.mp4'))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    want = set(sys.argv[1:]) or {'intro', 'title', 'break', 'end', 'note'}
    for k, fn in (('intro', make_intro), ('break', make_break), ('note', make_note), ('title', make_title), ('end', make_end), ('introtitle', make_introtitle), ('endaudio', make_endaudio)):
        if k in want:
            print('making', k, flush=True)
            fn()
    print('done ->', OUT)
