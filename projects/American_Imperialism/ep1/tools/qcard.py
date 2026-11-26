# The Ep 1 quote card, for any quote in the script. One spec per card (CARDS below):
#   a portrait traced from the period image pops in at centre, the name lands on the strip (bone strip in the quiet
#   palette), then the group glides left and the quote builds word by word on the narrator's own timing, laid out with
#   real font measurements; teal underlines draw under the key words as they are spoken; an optional teal handwritten
#   note (a translation, a gloss) writes on as it is said; optional traced signature; a slow push over the whole card.
#   python3 tools/qcard.py [key ...]      (renders each card, then renders/tests/quote_cards.mp4)
import math, os, subprocess, sys
from PIL import Image, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vkit import *   # noqa: F401,F403
from vkit import EP, KIT
from kit import note
from vtrace import trace, trace_ink

ARC = lambda f: os.path.join(EP, 'img', 'archival', f)
RAW = lambda f: os.path.join(EP, 'img', 'raw', f)
FONT = os.path.join(KIT, '..', 'fonts', 'Inter-800-full.ttf')
PARTS = os.path.join(EP, 'build', 'qcard_parts')
os.makedirs(PARTS, exist_ok=True)

CARDS = {
    'jefferson': dict(stem='ch03_the_old_guard', start='Thomas Jefferson put it', name_at='Jefferson', end='with none', hold=1.6,
                      quote='entangling alliances with none.', underline=['with none'],
                      portrait=dict(path=RAW('loc_jefferson_1887.jpg'), box=(190, 235, 860, 1060)), name='THOMAS JEFFERSON',
                      source='FIRST INAUGURAL ADDRESS, MARCH 4, 1801', source_at='first speech',
                      credit='PORTRAIT: T. JOHNSON AFTER GILBERT STUART, 1887 · LIBRARY OF CONGRESS (TRACED)',
                      signature=dict(path=RAW('loc_jefferson_1887.jpg'), box=(240, 1360, 720, 1515), thresh=175)),
    'mahan': dict(stem='ch04_the_pitch_meeting', start='Mahan wrote that', name_at='Mahan wrote', end='You need both', hold=1.0,
                  quote='it is equally vain to acquire distant coaling stations without maintaining a powerful navy.',
                  underline=['without maintaining a powerful navy'], bg='teal',
                  note=dict(at='Translation', to='without the navy', text='translation: the stations are no use without the navy'),
                  portrait=dict(path=ARC('ch04_mahan_portrait_nh126.jpg'), frac=(0.15, 0.08, 0.88, 0.70)), name='CAPTAIN A. T. MAHAN',
                  source='THE INFLUENCE OF SEA POWER UPON HISTORY, 1890', source_at='Mahan wrote',
                  credit='PORTRAIT: NAVAL HISTORY AND HERITAGE COMMAND NH 126 (TRACED)'),
    'spencer': dict(stem='ch04_the_pitch_meeting', start='Herbert Spencer took', name_at='Herbert Spencer', end='survival of the fittest', hold=1.4,
                    quote='survival of the fittest.', underline=['the fittest'],
                    portrait=dict(path=ARC('ch04_herbert_spencer.jpg'), frac=(0.12, 0.04, 0.92, 0.70), cuts=[30, 55, 80]), name='HERBERT SPENCER',
                    source='PRINCIPLES OF BIOLOGY, 1864', source_at='coined a phrase',
                    credit='PORTRAIT: HERBERT SPENCER, BEFORE 1903 · WIKIMEDIA COMMONS (TRACED)'),
    'strong': dict(stem='ch04_the_pitch_meeting', start="Josiah Strong's own book", name_at="Josiah Strong's", end='called them a race', hold=1.2,
                   quote='the final competition of races, for which the Anglo-Saxon is being schooled.', underline=['final competition of races'],
                   note=dict(at='By Anglo-Saxon', to='peoples', text='his words: "all English-speaking peoples"'),
                   portrait=dict(path=ARC('ch04_josiah_strong.jpg'), frac=(0.14, 0.04, 0.92, 0.72)), name='REV. JOSIAH STRONG',
                   source='OUR COUNTRY, 1885', source_at='own book',
                   credit='PORTRAIT: JOSIAH STRONG, PUBLISHED 1907 · WIKIMEDIA COMMONS (TRACED)'),
    'yield': dict(stem='ch06_the_heist', start='The Queen would not start', name_at='The Queen would', end='United States of America', hold=1.8,
                  quote='I yield to the superior force of the United States of America.', underline=['superior force'], bg='coral',
                  portrait=dict(path=ARC('ch01_liliuokalani_c1898_prince.jpg'), frac=(0.12, 0.07, 0.88, 0.80), cuts=[22, 48, 78]), name='LILIʻUOKALANI',
                  source='STATEMENT UNDER PROTEST, JANUARY 17, 1893', source_at='under protest',
                  credit='PORTRAIT: LILIʻUOKALANI, ABOUT 1898 · LIBRARY OF CONGRESS (TRACED)'),
    'cleveland': dict(stem='ch06_the_heist', start='then he told Congress', name_at='told Congress', end='substantial wrong', hold=1.2,
                      quote='act of war, committed with the participation of a diplomatic representative of the United States and without authority of Congress.',
                      underline=['act of war', 'without authority of Congress'], bg='teal',
                      note=dict(at='He called it', to='substantial wrong', text='and: "a substantial wrong"'),
                      portrait=dict(path=ARC('ch06_grover_cleveland_1893.jpg'), frac=(0.38, 0.16, 0.78, 0.52), cuts=[30, 55, 78], clahe=3.5), name='GROVER CLEVELAND',
                      source='MESSAGE TO CONGRESS, DECEMBER 18, 1893', source_at='told Congress',
                      credit='PORTRAIT: GROVER CLEVELAND, 1893 · LIBRARY OF CONGRESS (TRACED)'),
    'prison': dict(stem='ch08_under_protest', start='She later put it simply', name_at='She later', end='was my prison', hold=2.0,
                   quote='My palace was my prison.', underline=[], quiet=True,
                   portrait=dict(path=ARC('ch01_liliuokalani_c1898_prince.jpg'), frac=(0.12, 0.07, 0.88, 0.80), cuts=[22, 48, 78]), name='LILIʻUOKALANI',
                   source="HAWAII'S STORY BY HAWAII'S QUEEN, 1898", source_at='put it simply',
                   credit='PORTRAIT: LILIʻUOKALANI, ABOUT 1898 · LIBRARY OF CONGRESS (TRACED)'),
    'honest': dict(stem='ch08_under_protest', start='she wrote to Americans directly', name_at='she wrote to', end='they love theirs', hold=2.2,
                   quote=('Oh, honest Americans, as Christians hear me for my down-trodden people! Their form of government is as dear to them '
                          'as yours is precious to you. Quite as warmly as you love your country, so they love theirs.'), underline=[], quiet=True,
                   portrait=dict(path=ARC('ch01_liliuokalani_c1898_prince.jpg'), frac=(0.12, 0.07, 0.88, 0.80), cuts=[22, 48, 78]), name='LILIʻUOKALANI',
                   source="HAWAII'S STORY BY HAWAII'S QUEEN, 1898", source_at='she wrote to',
                   credit='PORTRAIT: LILIʻUOKALANI, ABOUT 1898 · LIBRARY OF CONGRESS (TRACED)'),
    'seward': dict(stem='ch03_the_old_guard', start='one nickname stuck', name_at='the Secretary of State', end='made the deal', hold=0.5,
                   quote="Seward's Folly", underline=['Folly'],
                   portrait=dict(path=ARC('ch03_seward_brady.jpg'), frac=(0.30, 0.22, 0.80, 0.56), cuts=[28, 52, 78], clahe=2.0), name='WILLIAM H. SEWARD',
                   source='SECRETARY OF STATE, 1861 TO 1869', source_at='Secretary of State',
                   credit='PORTRAIT: BRADY STUDIO, ABOUT 1860 TO 1865 · LIBRARY OF CONGRESS (TRACED)'),
    'sentence': dict(stem='ch08_under_protest', start='Then a military court', name_at='military court', end='five years', hold=0.3,
                     quote='a fine of $5,000, and imprisonment at hard labor for five years.', underline=[], quiet=True,
                     portrait=dict(path=ARC('ch08_throne_room_trial_1898book.jpg'), rotate=180, frac=(0.11, 0.13, 0.90, 0.80), print=True, w=640),
                     name='THE THRONE ROOM', source='WHERE THE MILITARY COMMISSION TRIED HER, 1895', source_at='sentenced her',
                     credit="PLATE: THE THRONE ROOM, ʻIOLANI PALACE · HAWAII'S STORY BY HAWAII'S QUEEN, 1898"),
    # name cards: no quote, the portrait holds at centre with the name and a role line (optional gag)
    # head=<colour>: the card opens on a full frame of that flat colour, which shrinks into the name strip (join 15:
    # the Pearl Harbor pin tablet's orange fills the frame, then becomes the strip)
    'kalakaua': dict(stem='ch06_the_heist', start='King Kalākaua', name_at='King Kalākaua', end='most of his power', hold=0.3, tone='coral',
                     portrait=dict(path=ARC('ch06_king_kalakaua.jpg'), frac=(0.12, 0.06, 0.92, 0.62), cuts=[26, 50, 76]), name='KING KALĀKAUA',
                     source='KING OF HAWAIʻI, 1874 TO 1891', source_at='under threat', head=OR,
                     credit='PORTRAIT: KING KALĀKAUA, 1880s · LIBRARY OF CONGRESS (TRACED)'),
    'liliu': dict(stem='ch06_the_heist', start='a new ruler took the throne', name_at='Liliʻuokalani', end='back to her people', hold=0.5, tone='coral',
                  portrait=dict(path=ARC('ch01_liliuokalani_c1898_prince.jpg'), frac=(0.12, 0.07, 0.88, 0.80), cuts=[22, 48, 78]), name='LILIʻUOKALANI',
                  source='QUEEN OF HAWAIʻI FROM 1891', source_at="Kalākaua's sister",
                  credit='PORTRAIT: LILIʻUOKALANI, ABOUT 1898 · LIBRARY OF CONGRESS (TRACED)'),
    'dole': dict(stem='ch06_the_heist', start="The new government's president", name_at='Sanford Dole', end='Sanford Dole', hold=0.4,
                 portrait=dict(path=ARC('ch06_sanford_dole_1896book.jpg'), rotate=180, frac=(0.20, 0.16, 0.84, 0.74), cuts=[30, 55, 80]), name='SANFORD B. DOLE',
                 source='PRESIDENT OF THE NEW GOVERNMENT, 1893', source_at='a lawyer named',
                 credit='PORTRAIT: S. B. DOLE · W. D. ALEXANDER, 1896 (TRACED)'),   # the fruit-cup joke moved to James (desk_b.dole)
    'mahan_intro': dict(stem='ch04_the_pitch_meeting', start='The Admiral', name_at='Alfred Thayer Mahan', end='got so powerful', hold=0.3,
                        portrait=dict(path=ARC('ch04_mahan_portrait_nh126.jpg'), frac=(0.15, 0.08, 0.88, 0.70)), name='ALFRED THAYER MAHAN',
                        source='U.S. NAVY CAPTAIN', source_at='a navy captain',
                        retitle=dict(at='The Admiral', old='the Admiral', strike='Technically', new='captain'),
                        side=dict(path=ARC('ch04_mahan_sea_power_title_1890.jpg'), frac=(0.0, 0.0, 1.0, 1.0), at='wrote a book', w=380,
                                  tag='FIRST U.S. EDITION, 1890 · INTERNET ARCHIVE'),
                        credit='PORTRAIT: NAVAL HISTORY AND HERITAGE COMMAND NH 126 (TRACED)'),
    'strong_intro': dict(stem='ch04_the_pitch_meeting', start='Josiah Strong was', name_at='Josiah Strong was', end='owed them to the world', hold=0.4,
                         portrait=dict(path=ARC('ch04_josiah_strong.jpg'), frac=(0.14, 0.04, 0.92, 0.72)), name='REV. JOSIAH STRONG',
                         source='PROTESTANT MINISTER', source_at='Protestant minister',
                         side=dict(path=ARC('ch04_strong_our_country_title.jpg'), frac=(0.0, 0.0, 1.0, 1.0), at='a bestseller called', w=380,
                                   tag='OUR COUNTRY, 1885, A LATER PRINTING · INTERNET ARCHIVE'),
                         credit='PORTRAIT: JOSIAH STRONG, PUBLISHED 1907 · WIKIMEDIA COMMONS (TRACED)'),
}

# coloured backgrounds for variety: coral for the story's subject (Hawaiʻi's own voices, never in the quiet chapter),
# teal for explaining voices; type on colour is ink, marks and underlines cream, the portrait traced in the colour's tones
BGS = {'teal': ('#2bd3b8', '#179b86'), 'coral': ('#ff6f61', '#d94c40')}
BG_PORTRAIT = {'teal': [INK, '#0e5d51', '#7fe3d2', CREAM], 'coral': [INK, '#8a2c25', '#ffaaa1', CREAM]}
QX, QW = 900, 860                       # the quote column (text from QX + 60 to 1820)
PW = 520                                # portrait block width


def portrait_svg(key, p, quiet, bg=None, tone=None):
    im = Image.open(p['path'])
    if p.get('rotate'):
        im = im.rotate(p['rotate'], expand=True)
    box = p.get('box') or tuple(int(v * s) for v, s in zip(p['frac'], (im.width, im.height, im.width, im.height)))
    pw = p.get('w', PW)
    if p.get('print'):                       # a real photograph, not traced: toned into the card's palette, as a print
        import base64, io
        from PIL import ImageOps
        ph = im.convert('L').crop(box)
        ph = ph.resize((pw * 2, int(pw * 2 * ph.height / ph.width)), Image.LANCZOS)
        ph = ImageOps.colorize(ImageOps.autocontrast(ph, cutoff=1), black='#1a1916', white=BONE if quiet else CREAM, mid='#7d8580' if quiet else '#8a8378')
        buf = io.BytesIO(); ph.save(buf, 'JPEG', quality=88)
        h = pw * ph.height / ph.width
        return (f'<image href="data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}" width="{pw}" height="{h:.1f}"/>', min(h, 690))
    src = os.path.join(PARTS, f'{key}_src.png')
    im.convert('L').crop(box).save(src)
    cols = ([INK, '#3a4542', '#8fa09a', BONE] if quiet else BG_PORTRAIT[bg] if bg else
            [INK, '#8a2c25', CO_D, '#ffd9d3'] if tone == 'coral' else [INK, '#16675b', TE_D, CREAM])
    svg, (w, h) = trace(src, colors=cols, width=pw, work=520, blur=5, cuts=p.get('cuts', [42, 68, 87]), eps=0.8, min_area=160,
                        clahe=p.get('clahe', 0.0))
    return svg, min(h, 690)


def layout(words):
    """font size and line breaks for the quote column (real Inter 800 metrics); long quotes get a wider column"""
    def wrap(f, sp, width):
        lines, cur, wcur = [], [], 0.0
        for i, w in enumerate(words):
            ww = f.getlength(w)
            if cur and wcur + sp + ww > width:
                lines.append(cur); cur, wcur = [], 0.0
            cur.append((i, w, ww)); wcur += (sp if len(cur) > 1 else 0) + ww
        lines.append(cur)
        return lines
    for size in (120, 104, 92, 80, 70, 62, 56, 52, 48, 44, 42):
        f = ImageFont.truetype(FONT, size)
        sp = f.getlength(' ')
        lines = wrap(f, sp, QW)
        # balance: narrow the measure as long as the line count holds, so no line ends on a lone word
        n0, width = len(lines), QW
        while width > 200:
            trial = wrap(f, sp, width - 10)
            if len(trial) > n0:
                break
            lines, width = trial, width - 10
        lh = size * 1.2
        if len(lines) * lh <= 700 and len(lines) <= 8:
            pos = []
            top = 470 - len(lines) * lh / 2 + size * 0.8
            for li, line in enumerate(lines):
                x = 0.0
                for i, w, ww in line:
                    pos.append((i, w, x, top + li * lh, ww))
                    x += ww + sp
            return size, sorted(pos), len(lines), top
    raise ValueError('quote too long')


def build(key):
    c = CARDS[key]
    if 'quote' not in c:
        return build_name(key)
    quiet = c.get('quiet', False)
    W0 = Words(c['stem'])
    a = W0.at(c['start']) - 0.35
    b = W0.end(c['end']) + c.get('hold', 1.2)
    Wd = Words(c['stem'], t0=a)
    S = stage('qc_' + key, b - a)
    bg = c.get('bg')
    if bg:                                   # a flat field of colour with a soft darker edge, instead of the desk
        S.world.clear()
        hi, lo = BGS[bg]
        S.defs.append(f'<radialGradient id="cbg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="{hi}"/><stop offset="0.75" stop-color="{hi}"/>'
                      f'<stop offset="1" stop-color="{lo}"/></radialGradient>')
        S.world.append('<rect width="1920" height="1080" fill="url(#cbg)"/>')
    psvg, PH = portrait_svg(key, c['portrait'], quiet, bg)
    pw = c['portrait'].get('w', PW)
    S.defs.append(f'<clipPath id="pclip"><path d="{slab(pw, PH, 34)}"/></clipPath><g id="portrait">{psvg}</g>')
    if c.get('signature'):
        sg = c['signature']
        sig, (SW, SH) = trace_ink(sg['path'], sg['box'], 430, BONE if quiet else CREAM, thresh=sg.get('thresh', 150))
        S.defs.append(f'<g id="sig">{sig}</g>')
    S.over.append('<g id="ov"></g>')

    words = [w.strip('"') for w in c['quote'].split()]
    i0 = Wd._find(' '.join(words[:3]))[0]
    wt = [Wd.w[i0 + k]['s'] - a for k in range(len(words))]
    we = [Wd.w[i0 + k]['e'] - a for k in range(len(words))]
    size, pos, nlines, top = layout(words)
    # centre the portrait and the quote as one block, inside the 5% safe frame even after the slow 3% push:
    # block = portrait + gap + the widest line + the closing mark
    qw = max(x + ww for (i, w, x, y, ww) in pos) + size * 0.62
    block = pw + 130 + qw
    PX = max(150.0, (1920 - block) / 2)
    QL = PX + pw + 130                        # the quote's left edge
    pos = [(i, w, x + QL, y, ww) for (i, w, x, y, ww) in pos]
    PY = max(130, 470 - PH / 2 - 60)
    CX1, CY1 = PX + pw / 2, PY + PH / 2
    t_in = Wd.at(c['start'])
    t_q = wt[0]
    t_slide = max(t_in + 0.55, t_q - 0.8)
    strip_fill = BONE if quiet else CREAM if bg else OR
    mark = TE if quiet else CREAM if bg else OR
    txt = BONE if quiet else INK if bg else CREAM
    line = CREAM if bg else TE                # underlines
    frame_col = INK if bg else TE             # the portrait block's border
    shade = BGS[bg][1] if bg else '#0d0c09'
    tagc = '#2a2522' if bg else TAG
    unders = []
    for ph in c.get('underline', []):
        uw = [_ for _ in ph.split()]
        for k in range(len(words) - len(uw) + 1):
            if [w.strip('.,!').lower() for w in words[k:k + len(uw)]] == [x.lower() for x in uw]:
                unders.append((k, k + len(uw) - 1))
                break

    def frame(t):
        tq = step12(t)
        o = ''
        s = pop_s(t, t_in, 0.45)
        if s > 0:
            u = ease_io((t - t_slide) / 0.7)
            cx, cy = 960 + (CX1 - 960) * u, 450 + (CY1 - 450) * u
            sc = (1.1 - 0.1 * u) * s
            rot = -4 * (1 - clamp((t - t_in) / 0.45)) + 2.0 * math.sin(u * math.pi)
            grp = (f'<path d="{slab(pw, PH, 34)}" fill="{shade}" transform="translate({PX + 10},{PY + 12})"/>'
                   f'<g transform="translate({PX},{PY})"><g clip-path="url(#pclip)"><use href="#portrait"/></g>'
                   f'<path d="{slab(pw, PH, 34)}" fill="none" stroke="{frame_col}" stroke-width="6"/></g>')
            tn = Wd.at(c['name_at'])
            if t >= tn:
                grp += highlight(PX - 10, PY + PH + 80, c['name'], 44 if len(c['name']) > 16 else 50, prog=(tq - tn) / 0.27, fill=strip_fill)
            ts = Wd.at(c['source_at'])
            if t >= ts:
                grp += f'<g opacity="{clamp((t - ts) / 0.3):.3f}">' + tag(PX, PY + PH + 132, c['source'], 19, tagc) + '</g>'
            o += f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.2f}) scale({sc:.4f}) translate({-CX1:.1f},{-CY1:.1f})">{grp}</g>'
        # the opening mark swings in just before the first word
        tm = t_q - 0.3
        if t >= tm:
            uu = clamp((t - tm) / 0.4)
            ms = pop_s(t, tm, 0.4, 2.2 if not quiet else 1.2)
            o += (f'<g transform="translate({QL - 70},{top - size * 0.95 - 60 * (1 - ease_out(uu)):.1f}) rotate({-24 * (1 - back_out(uu, 2.4)):.2f}) scale({ms:.3f})">'
                  f'<text x="-40" y="{size * 1.3:.0f}" font-family="\'Abril\'" font-size="{size * 2.3:.0f}" fill="{mark}">“</text></g>')
        # the words, on the narrator's timing
        for (i, w, x, y, ww) in pos:
            tw = wt[i]
            if t >= tw - 0.04:
                u = clamp((t - tw + 0.04) / (0.32 if not quiet else 0.45))
                scw = 0.78 + 0.22 * (back_out(u, 1.8) if not quiet else ease_out(u))
                dx = (50 if not quiet else 0) * (1 - ease_out(u))
                dy = (0 if not quiet else 14) * (1 - ease_out(u))
                o += (f'<g opacity="{clamp(u * 2.5):.3f}" transform="translate({x + dx:.1f},{y + dy:.1f}) scale({scw:.4f})">'
                      + text(0, 0, w, size, 'Inter8', txt) + '</g>')
        # the closing mark
        i_last, w_last, xl, yl, wl = pos[-1]
        cs = pop_s(t, we[-1] - 0.1, 0.35, 2.2 if not quiet else 1.2)
        if cs > 0:
            o += (f'<g transform="translate({xl + wl + 8:.1f},{yl:.1f}) scale({cs:.3f})"><text x="0" y="{size * 0.1:.0f}" '
                  f'font-family="\'Abril\'" font-size="{size * 1.25:.0f}" fill="{mark}">”</text></g>')
        # teal underlines, drawn while the words are spoken (one stroke per line they cross)
        for k0, k1 in unders:
            if t < wt[k0]:
                continue
            p = ease_out(clamp((t - wt[k0]) / max(0.3, we[k1] - wt[k0])), 2)
            segs = {}
            for (i, w, x, y, ww) in pos:
                if k0 <= i <= k1:
                    s0, s1 = segs.get(y, (x, x + ww))
                    segs[y] = (min(s0, x), max(s1, x + ww))
            total = sum(s1 - s0 for s0, s1 in segs.values())
            done = p * total
            for y, (s0, s1) in sorted(segs.items()):
                L = min(s1 - s0, done)
                done -= L
                if L > 1:
                    uy = y + size * 0.2
                    o += (f'<path d="M{s0:.1f},{uy:.1f} Q{s0 + (s1 - s0) / 2:.1f},{uy + 9:.1f} {s1:.1f},{uy - 3:.1f}" fill="none" stroke="{line}" '
                          f'stroke-width="{max(7, size * 0.09):.1f}" stroke-linecap="round" stroke-dasharray="{L:.1f} 4000"/>')
        # a teal handwritten note under the quote (a translation, a gloss), written as it is said
        if c.get('note'):
            n = c['note']
            t0, t1 = Wd.at(n['at']), Wd.end(n['to'])
            if t >= t0:
                yb = top + (nlines - 1) * size * 1.2 + 120
                parts, cur = [], ''
                for w in n['text'].split():
                    if cur and len(cur) + 1 + len(w) > 34:
                        parts.append(cur); cur = w
                    else:
                        cur = (cur + ' ' + w).strip()
                parts.append(cur)
                prog = (tq - t0) / max(0.4, t1 - t0)
                total = sum(len(x) for x in parts)
                done = prog * total
                for li, part in enumerate(parts):
                    pp = clamp(done / len(part))
                    done -= len(part)
                    if pp > 0:
                        o += note(QL, yb + li * 62, part, 36, CREAM if bg else TE, prog=pp)
        # the signature writes on after the quote
        if c.get('signature') and t >= we[-1] + 0.25:
            p = ease_io(clamp((t - we[-1] - 0.25) / 0.9))
            ys = top + (nlines - 1) * size * 1.2 + 70
            o += (f'<clipPath id="sw"><rect x="{QL - 10}" y="{ys - 10:.0f}" width="{(SW + 20) * p:.0f}" height="{SH + 40}"/></clipPath>'
                  f'<g clip-path="url(#sw)"><use href="#sig" transform="translate({QL},{ys:.0f})"/></g>')
        z = 1 + 0.03 * clamp(t / (b - a))
        o = f'<g transform="translate(960,540) scale({z:.4f}) translate(-960,-540)">{o}</g>'
        o += tag(112, 996, c['credit'], 16, '#3a302c' if bg else '#8d857a')
        return {'h': {'ov': o}}
    return S, frame, c['stem'], a, b


def fruit_cup():
    """a plain fruit cup (no brand): clear cup, fruit, the foil lid peeling up at one corner; base at 0,0"""
    cubes = ''.join(f'<rect x="{x}" y="{y}" width="46" height="40" rx="9" fill="{c}" transform="rotate({r} {x + 23} {y + 20})"/>'
                    for x, y, c, r in ((-98, -88, OR, -8), (-46, -80, '#ffc857', 6), (6, -92, OR, 12), (54, -84, '#ffc857', -5),
                                       (-80, -136, '#ffc857', 15), (-24, -130, OR, -10), (30, -138, '#ffc857', 4), (70, -128, OR, 18),
                                       (-60, -180, OR, 3), (0, -176, '#ffc857', -14), (48, -184, OR, 9)))
    return (shadow(150, 4)
            + f'<path d="M-104,0 L104,0 L134,-226 L-134,-226 Z" fill="{CREAM}" opacity="0.16"/>'
            + f'<clipPath id="cupc"><path d="M-104,0 L104,0 L134,-226 L-134,-226 Z"/></clipPath><g clip-path="url(#cupc)">{cubes}'
            + f'<rect x="-140" y="-200" width="280" height="200" fill="{OR}" opacity="0.12"/></g>'
            + f'<path d="M-104,0 L104,0 L134,-226 L-134,-226 Z" fill="none" stroke="{CREAM}" stroke-width="6" stroke-linejoin="round"/>'
            + f'<path d="M-150,-226 L150,-226 L150,-246 L-150,-246 Z" fill="{CREAM}"/><rect x="-150" y="-240" width="300" height="7" fill="{OR}"/>'
            + f'<path d="M110,-246 L170,-300 L186,-282 L150,-246 Z" fill="{BONE_D}"/>')


def build_name(key):
    """a name card: the traced portrait pops in at centre, the name lands on the strip, the role under it; optional gag"""
    c = CARDS[key]
    W0 = Words(c['stem'])
    a = W0.at(c['start']) - 0.35
    b = W0.end(c['end']) + c.get('hold', 1.0)
    Wd = Words(c['stem'], t0=a)
    S = stage('qc_' + key, b - a)
    psvg, PH = portrait_svg(key, c['portrait'], False, None, c.get('tone'))
    PH = min(PH, 600)
    S.defs.append(f'<clipPath id="pclip"><path d="{slab(PW, PH, 34)}"/></clipPath><g id="portrait">{psvg}</g>')
    S.over.append('<g id="ov"></g>')
    if c.get('retitle'):
        PH = min(PH, 540)
        S.defs[-1] = f'<clipPath id="pclip"><path d="{slab(PW, PH, 34)}"/></clipPath><g id="portrait">{psvg}</g>'
    PX = 960 - PW / 2
    PY = max(230 if c.get('retitle') else 140, 470 - PH / 2 - 70)
    PY = min(PY, 1000 - 60 - (PH + 132))
    CX1, CY1 = PX + PW / 2, PY + PH / 2
    t_in = Wd.at(c['name_at']) - 0.25 if c['name_at'] != c['start'] else Wd.at(c['start'])
    t_in = min(t_in, Wd.at(c['name_at']))
    gag = c.get('gag')
    if gag:                                   # the gag prop: the real can, cut out of its photo (img/raw/dole_can_cutout.png)
        can_href = S.img(RAW('dole_can_cutout.png'))
    side = c.get('side')
    coral = c.get('tone') == 'coral'
    if side:                                  # a period page (title page, document) that joins the portrait, as a real print
        ssvg, SHh = portrait_svg(key + '_side', dict(side, print=True), False)
        if SHh > 600:                         # fit the page's height, scaling its width with it
            k_ = 600 / SHh
            side = dict(side, w=int(side.get('w', 380) * k_))
            ssvg, SHh = portrait_svg(key + '_side', dict(side, print=True), False)
        S.defs.append(f'<g id="side">{ssvg}</g>')
    slide_at = Wd.at(gag['slide']) if gag else Wd.at(side['at']) if side else None
    rt = c.get('retitle')
    head = c.get('head')
    HEAD_T0, HEAD_T1 = 0.07, 0.62                 # the colour field holds two frames, then shrinks into the strip
    nsize = 50 if len(c['name']) <= 16 else 44
    if head:                                  # the portrait waits for the strip to land
        t_in = max(t_in, HEAD_T1 - 0.12)

    def head_field(t):
        """the flat colour field, shrinking from the full frame onto the name strip's rectangle (highlight geometry)"""
        hx, hy = PX - 10, PY + PH + 80
        sw_, sh_ = nsize * 0.62 * len(c['name']) + nsize * 0.5, nsize * 1.18
        u = ease_io(clamp((t - HEAD_T0) / (HEAD_T1 - HEAD_T0)))
        x0, y0, w0, h0 = -40, -40, 2000, 1160
        x1, y1 = hx, hy - sh_ * 0.86
        cx0, cy0, cx1, cy1 = x0 + w0 / 2, y0 + h0 / 2, x1 + sw_ / 2, y1 + sh_ / 2
        w_, h_ = w0 * (sw_ / w0) ** u, h0 * (sh_ / h0) ** u          # sizes in log space, like a camera zoom
        k = (w0 - w_) / max(1e-6, w0 - sw_)                          # the centre follows the size
        cx, cy = cx0 + (cx1 - cx0) * k, cy0 + (cy1 - cy0) * k
        return (f'<g transform="rotate({-2 * u:.3f} {hx + (cx - cx1):.1f} {hy + (cy - cy1):.1f})">'
                f'<rect x="{cx - w_ / 2:.1f}" y="{cy - h_ / 2:.1f}" width="{w_:.1f}" height="{h_:.1f}" fill="{head}"/></g>')

    def frame(t):
        tq = step12(t)
        o = ''
        s = pop_s(t, t_in, 0.45)
        if s > 0:
            u = ease_io((t - slide_at) / 0.7) if slide_at is not None and t >= slide_at else 0.0
            cx = CX1 - 330 * u
            rot = -4 * (1 - clamp((t - t_in) / 0.45)) + 1.5 * math.sin(u * math.pi)
            grp = (f'<path d="{slab(PW, PH, 34)}" fill="#0d0c09" transform="translate({PX + 10},{PY + 12})"/>'
                   f'<g transform="translate({PX},{PY})"><g clip-path="url(#pclip)"><use href="#portrait"/></g>'
                   f'<path d="{slab(PW, PH, 34)}" fill="none" stroke="{CO if coral else TE}" stroke-width="6"/></g>')
            tn = Wd.at(c['name_at'])
            if t >= tn and not head:
                grp += highlight(PX - 10, PY + PH + 80, c['name'], nsize, prog=(tq - tn) / 0.27)
            ts = Wd.at(c['source_at'])
            if t >= ts:
                grp += f'<g opacity="{clamp((t - ts) / 0.3):.3f}">' + tag(PX, PY + PH + 132, c['source'], 19, TAG) + '</g>'
            if rt and t >= Wd.at(rt['at']):         # a handwritten title over the portrait, corrected on its word
                grp += note(PX + 20, PY - 30, rt['old'], 44, TE, prog=(tq - Wd.at(rt['at'])) / 0.6)
                ts_ = Wd.at(rt['strike'])
                if t >= ts_:
                    pk = ease_out(clamp((tq - ts_) / 0.25))
                    grp += f'<path d="M{PX + 8},{PY - 58} L{PX + 8 + 300 * pk:.0f},{PY - 54}" stroke="{TE}" stroke-width="7" stroke-linecap="round"/>'
                    grp += note(PX + 345, PY - 30, rt['new'], 44, TE, prog=(tq - ts_ - 0.25) / 0.5)
            o += f'<g transform="translate({cx:.1f},{CY1:.1f}) rotate({rot:.2f}) scale({s:.4f}) translate({-CX1:.1f},{-CY1:.1f})">{grp}</g>'
        if head:                                  # the strip stays put (it was the frame a moment ago); its name lands on it
            if t < HEAD_T1:
                o += head_field(t)
            else:
                o += highlight(PX - 10, PY + PH + 80, c['name'], nsize, prog=1.0)
        if side and t >= slide_at:
            sw_ = side.get('w', 380)
            sx_, sy_ = 1290, min(max(130, CY1 - SHh / 2 - 20), 1000 - 70 - SHh)
            ss = pop_s(t, slide_at + 0.15, 0.4)
            body = (f'<rect x="10" y="12" width="{sw_}" height="{SHh:.0f}" fill="#0d0c09"/><use href="#side"/>'
                    f'<rect width="{sw_}" height="{SHh:.0f}" fill="none" stroke="{CREAM}" stroke-width="3" opacity="0.5"/>')
            o += f'<g transform="translate({sx_ + sw_ / 2:.0f},{sy_ + SHh / 2:.0f}) rotate({3 - 5 * (1 - clamp((t - slide_at - 0.15) / 0.4)):.2f}) scale({ss:.4f}) translate({-sw_ / 2:.0f},{-SHh / 2:.0f})">{body}</g>'
            if t >= slide_at + 0.5:
                tx_ = min(sx_, 1790 - len(side['tag']) * 17 * 0.62)        # IBM Plex Mono advance ~0.6 em
                o += f'<g opacity="{clamp((t - slide_at - 0.5) / 0.3):.3f}">' + tag(tx_, sy_ + SHh + 40, side['tag'], 17, TAG) + '</g>'
        if gag:
            tp = Wd.at(gag['pop'])
            if t >= tp:
                cw, ch_ = 300, 300 * 720 / 542
                can = (shadow(150, 4) + f'<image href="{can_href}" x="{-cw / 2:.0f}" y="{-ch_:.0f}" width="{cw}" height="{ch_:.0f}"/>')
                o += g(1290, 800, pop(t, tp, 0.32), can, rot=4.0)
        z = 1 + 0.03 * clamp((t - (HEAD_T1 if head else 0)) / (b - a))
        o = f'<g transform="translate(960,540) scale({z:.4f}) translate(-960,-540)">{o}</g>'
        if not head or t >= HEAD_T1:
            o += tag(112, 996, c['credit'], 16, '#8d857a')
        return {'h': {'ov': o}}
    return S, frame, c['stem'], a, b


if __name__ == '__main__':
    keys = sys.argv[1:] or list(CARDS)
    clips = []
    for k in keys:
        S, frame, stem, a, b = build(k)
        S.write(frame)
        clips.append(encode_clip(S.name, stem, a, b, os.path.join(S.dir, 'clip.mp4')))
        print('card', k, round(b - a, 2), 's', flush=True)
    out = os.path.join(EP, 'renders', 'tests', os.environ.get('REEL', 'quote_cards.mp4'))
    inp = []
    for cl in clips:
        inp += ['-i', cl]
    n = len(clips)
    flt = ''.join(f'[{i}:v][{i}:a]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex', flt, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264',
                    '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', out], check=True)
    print('reel', out)
