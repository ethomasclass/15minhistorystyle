"""Ep 3 Declaration pieces (port of ep2/tools/decl_ep2.py, Dec 2, 2026; Ep 2's file untouched): Ep 1's declaration
module pointed at Ep 3's narration and ep3/build, renders to C:/15minhistory_renders/ep3/renders/2d/decl/. Ported and
re-keyed: decl_consent (#2, ch 2, same frame and camera as Eps 1-2). decl_armies and ledger2 are kept below as the
Ep 2 references for #68 decl_he_has and #80 ledger3 (they still name Ep 2 lines, so they are not in PIECES); the new
Ep 3 pieces (#4, #14, #23, #66, #71, #74, #79, #80) are built here by owner C.

Ep 2 notes: Ep 2 Declaration pieces and the Ledger, on Ep 1's own parchment frame and Ledger page (ep1/tools/declaration.py, imported,
not copied or edited: same W. J. Stone engraving toned on parchment, same hold camera, same lit band, same teal hand).

  decl_consent  ch 2   "In 1776 ... 'the consent of the governed.' [beat] The people have to say yes." The Ep 1 move from the
                       heading down to the line, held large; on the second sentence it is written under the line in teal.
  decl_armies   ch 9   the George III callback: "He has kept among us, in times of peace, Standing Armies without the Consent
                       of our legislatures." Ep 1's grievance move (dim, the line lights word by word as it is read, the
                       orange wash), then one teal underline under "Standing Armies without the Consent".
  ledger        ch 11  the question, then the Ledger with Ep 1's row already written and Ep 2's row written in as it is said.

  python decl_ep2.py [piece ...]              render -> renders/desk/<piece>.mp4 (+ stills)
  python decl_ep2.py still piece t [t ...]    PNG stills -> build/declaration_stills_ep2/
"""
import math, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex_style3 as X3
from ex_style3 import Words3, stage3, read_time, EP3, BUILD, slot3, out_dir
Words2, stage2, EP2 = Words3, stage3, EP3
import declaration as D
from vkit import *   # noqa: F401,F403
from vkit import _norm
from kit import note, drawn_path, FPS, highlight, text, tag

# point Ep 1's module at Ep 3's narration and build folders (nothing of Ep 1's or Ep 2's is written)
D.Words = Words2
D.stage = lambda name, dur, grain=0.35, bg=True: stage2(name, dur, grain=grain, bg=bg)
D.EP = EP2
D.PARTS = os.path.join(BUILD, 'declaration_parts')
D.STILLS = os.path.join(BUILD, 'declaration_stills_ep3')
for _d in (D.PARTS, D.STILLS):
    os.makedirs(_d, exist_ok=True)
OUT = out_dir('decl')                # never D:


def slot(ch, first, last=None):
    """Ep 3: slots are word times; ch is the chapter's stem"""
    return slot3(ch, first, last)


# ================================================================ ch 2: the consent of the governed
def decl_consent():
    stem, a, b = slot('ch02_the_question', 'In 1776, America', 'say yes')
    Wd = Words2(stem, t0=a)
    tc = Wd.at('the consent of the governed')
    t_hold = Wd.end('governed') + 0.3
    t_p0, t_p1 = Wd.at('The people have'), Wd.end('say yes')
    a_end = b
    PEOPLE = 'The people have to say yes.'
    # read along from its first spoken word (Ellis, Nov 28), and never less than 1.5 s after the last word
    dur = max(b - a, t_p0 + read_time(PEOPLE), t_p1 + 1.5)
    cx, cy, z = D.HOLD
    k = lambda t: t - t_hold
    intro = Camera([(k(0.0), D.HEAD[0], D.HEAD[1] + 10, 0.78), (k(Wd.at('1776') + 0.25), D.HEAD[0], D.HEAD[1], 0.95),
                    (k(Wd.at('told') + 0.1), D.HEAD[0] - 60, D.HEAD[1] + 30, 0.97), (k(tc - 0.15), cx, cy, 1.32),
                    (-0.35, cx, cy, z * math.exp(-0.35 * D.HOLD_PUSH)), (0.0, cx, cy, z)], wobble=1.0)

    def marks(t):
        if t < t_p0 - 0.05:
            return ''
        p = (step12(t) - t_p0 + 0.05) / max(0.4, t_p1 - t_p0)
        return f'<g transform="rotate(-2 640 1478)">' + note(640, 1478, PEOPLE, 40, TE, prog=p) + '</g>'
    S, frame = D.line_piece('decl_consent', stem, a, dur, t_hold, marks, intro,
                            dim=lambda t: D.DIM * ease_out(clamp((t - tc + 0.1) / 0.6)))
    # the lit hole stretches down over the written line once it starts
    return S, frame, [(stem, a, a_end), ('', max(0.0, dur - (a_end - a)))], dur, b - a


# ================================================================ ch 9: the grievance (George III callback)
# where the words are on the engraving (world px = scan px), measured off the 5000 px scan
A_LINES = {1: dict(band=(2572, 2648), xh=(2594, 2628)), 2: dict(band=(2650, 2728), xh=(2676, 2708))}
A_WORDS = [('He', 1, 4250, 4324), ('has', 1, 4358, 4436), ('kept', 1, 4464, 4562), ('among', 1, 4570, 4712),
           ('us,', 2, 288, 352), ('in', 2, 364, 396), ('times', 2, 408, 496), ('of', 2, 500, 542), ('peace,', 2, 548, 712),
           ('Standing', 2, 718, 952), ('Armies', 2, 978, 1132), ('without', 2, 1178, 1342), ('the', 2, 1350, 1422),
           ('Consent', 2, 1432, 1612), ('of', 2, 1618, 1662), ('our', 2, 1668, 1742), ('legislatures.', 2, 1748, 2042)]
A_Y0, A_Y1 = 1800, 3500
UNDER_A = (720, 2722, 1610, 2718, 6)          # one teal underline: "Standing Armies without the Consent"


def decl_armies():
    stem, a, b = slot(9, '')
    Wd = Words2(stem, t0=a)
    S = D.stage('decl_armies', 10, bg=False)
    S.world.append(f'<rect x="-6000" y="-3000" width="17000" height="11000" fill="{D.PAPER}"/>')
    S.world.append(f'<image href="{S.img(D.toned(A_Y0, A_Y1))}" x="0" y="{A_Y0}" width="5000" height="{A_Y1 - A_Y0}"/>')
    S.world.append('<g id="wash"></g>')
    S.defs.append('<mask id="gm"><rect x="-6000" y="-3000" width="17000" height="11000" fill="#fff"/><g id="holes"></g></mask>')
    S.world.append('<rect id="dim" x="-6000" y="-3000" width="17000" height="11000" fill="#0d0c09" mask="url(#gm)" opacity="0"/>')
    S.world.append('<g id="marks"></g>')
    S.over.append('<g id="ov"></g>')
    i0 = Wd._find('He has kept among us')[0]
    ws = [(Wd.w[i0 + k]['s'] - a, Wd.w[i0 + k]['e'] - a) for k in range(len(A_WORDS))]
    for k, (w, *_r) in enumerate(A_WORDS):
        assert _norm(Wd.w[i0 + k]['w']) == _norm(w), (Wd.w[i0 + k]['w'], w)
    t_end = ws[-1][1]
    t_u0 = t_end + 0.15
    dur = max(b - a, t_u0 + 0.6 + 1.8)            # the underline, then Ep 1's held silence on the marked line
    S.dur = dur

    def lit(t):
        edge = {1: None, 2: None}
        for (w, ln, x0, x1), (s, e) in zip(A_WORDS, ws):
            if t < s - 0.04:
                break
            u = clamp((t - s + 0.04) / max(0.12, e - s))
            start = edge[ln] if edge[ln] is not None else x0 - 14
            edge[ln] = max(start, x0 + (x1 - x0) * u + (14 if u >= 1 else 0))
        return edge
    L0 = {1: A_WORDS[0][2] - 18, 2: A_WORDS[4][2] - 18}
    t_one = Wd.at('this was one')
    t_l1, t_l2 = ws[0][0], ws[4][0]
    x_l2 = (A_WORDS[4][2] + A_WORDS[-1][3]) / 2
    cam = Camera([(0.0, 3300, 2500, 0.62), (t_one, 3700, 2560, 0.80), (t_l1 - 0.1, 4480, 2610, 1.05), (ws[3][1], 4520, 2614, 1.08),
                  ((ws[3][1] + t_l2) / 2, 2600, 2650, 0.62), (t_l2 + 0.1, 760, 2690, 1.05), (ws[10][0], 1040, 2692, 1.02),
                  (t_end, x_l2, 2694, 0.98), (t_u0 + 0.6, x_l2, 2700, 0.96), (dur, x_l2, 2700, 0.985)], wobble=1.0)

    def frame(t):
        tq = step12(t)
        edge = lit(tq)
        holes, wash = '', ''
        for ln in (1, 2):
            if edge[ln] is None:
                continue
            y0, y1 = A_LINES[ln]['band']
            h0, h1 = A_LINES[ln]['xh']
            x0, x1 = L0[ln], edge[ln]
            holes += f'<rect x="{x0}" y="{y0}" width="{x1 - x0:.0f}" height="{y1 - y0}" rx="30" fill="#000" filter="url(#soft4)"/>'
            wash += (f'<rect x="{x0 + 8}" y="{h0}" width="{max(0, x1 - x0 - 16):.0f}" height="{h1 - h0}" rx="10" fill="{OR}" '
                     f'opacity="0.32" style="mix-blend-mode:multiply"/>')
        marks = ''
        if t >= t_u0:
            x0, y0, x1, y1, bow = UNDER_A
            w = x1 - x0
            d = f'M{x0},{y0} C{x0 + 0.3 * w:.0f},{y0 + bow} {x0 + 0.7 * w:.0f},{y1 + bow * 0.7:.0f} {x1},{y1}'
            marks += drawn_path(d, D.mark_p(t, t_u0, 0.6), TE, 9)
        dim = 0.45 * ease_out(clamp((t - t_one) / 0.6))
        return {'t': {'CAM': cam.transform(t)}, 'o': {'dim': f'{dim:.3f}'},
                'h': {'holes': holes, 'wash': wash, 'marks': marks, 'ov': D.source_tag()}}
    return S, frame, [(stem, a, b), ('', max(0.0, dur - (b - a)))], dur, b - a


# ================================================================ ch 11: the question, then the Ledger
LEDGER2 = D.LEDGER[:1] + [dict(ep='EP 2', years='1895–1898',
                               said='“leave … the island to its people”',
                               did="took Spain's islands in 4 months, and stayed",
                               back='Calixto García, José Martí')]
SPANS = dict(said=('America said it', 'its people'), did=("It took Spain's", 'army stayed'), back=('Calixto García and', 'answered back'))


def ledger2():
    stem, a, b = slot(11, 'So was it')
    _, _, b2 = slot(11, 'America said it')        # the row is said on the next line: the Ledger runs on through it
    Wd = Words2(stem, t0=a)
    t_q = Wd.at('So was it')
    t_bet, t_exp, t_cuba, t_gate = Wd.at('betrayal'), Wd.at('expression of them'), Wd.at('For Cuba'), Wd.at('up to the gate')
    t_row = Wd.at('America said it')
    spans = {k: (Wd.at(s0), Wd.end(s1)) for k, (s0, s1) in SPANS.items()}
    dur = max(b2 - a, spans['back'][1] + 2.0)
    S = D.stage('ledger_ep2', dur)
    S.over.append('<g id="ov"></g>')
    ri = 1
    plans = {}
    for key, head, x0, x1 in D.COLS:
        plans[key] = D._wrap(LEDGER2[1][key], x1 - x0)

    def row_svg(r, i, t, live):
        y = D.ROW_Y + i * D.ROW_H
        o = ''
        rp = pop(t, t_row - 0.4, 0.3) if live else 1.0
        if rp > 0:
            o += g(190, y + 58, rp, text(0, 0, r['ep'], 44, 'Abril', INK))
            o += g(190, y + 92, rp, text(0, 0, r['years'], 19, 'Plex', '#5d574e', extra='letter-spacing="1"'))
        for key, head, x0, x1 in D.COLS:
            lines = D._wrap(r[key], x1 - x0)
            if live:                               # written on across the clause that says it
                s0, s1 = spans[key]
                n = sum(len(l) + 1 for l in lines) * clamp((step12(t) - s0) / max(0.4, s1 - s0))
                prog = []
                for l in lines:
                    prog.append(clamp(n / (len(l) + 1)))
                    n -= len(l) + 1
            else:
                prog = [1.0] * len(lines)
            y0 = y + 68 - (len(lines) - 1) * 23
            for li, (ln, pp) in enumerate(zip(lines, prog)):
                if pp > 0:
                    o += note(x0, y0 + li * 46, ln, D.HAND, TE, prog=pp)
        return o

    def frame(t):
        tq = step12(t)
        o = D.ledger_page(1)
        for key, head, x0, x1 in D.COLS:
            th = spans[key][0]
            if t >= th:
                p = clamp((tq - th) / 0.25)
                wd = len(head) * 13.6 + 30
                o += f'<rect x="{x0 - 14}" y="{D.HEAD_Y - 27}" width="{wd * p:.0f}" height="38" fill="{OR}" filter="url(#tear)"/>'
            o += text(x0, D.HEAD_Y, head, 19, 'Plex', INK, extra='letter-spacing="2"')
        for i, r in enumerate(LEDGER2):
            o += row_svg(r, i, t, live=(i == ri))
        t_pg = t_row - 0.7                         # the page comes in as the row is about to be said (Ep 1's place and size)
        if t >= t_pg + 0.15:
            o += highlight(176, 232, 'THE LEDGER', 54, prog=(tq - t_pg - 0.15) / 0.27)
        page = ''
        if t >= t_pg:
            s_ = pop_s(t, t_pg, 0.45, 1.3)
            zt = 1 + 0.08 * ease_io(clamp((t - t_row) / max(1, dur - t_row)))
            page = (f'<g transform="translate(960,{430 + 40 * (1 - ease_out(clamp((t - t_pg) / 0.45))):.1f}) scale({s_ * zt:.4f}) '
                    f'rotate({-0.6 - 1.4 * (1 - clamp((t - t_pg) / 0.45)):.2f}) translate(-960,-430)">{o}</g>')
        # before it: the question, large, and the answer for Cuba in the teal hand
        q = ''
        qa = clamp((t - t_q) / 0.3) * (1 - clamp((t - t_pg) / 0.3))
        if qa > 0:
            zq = 1 + 0.03 * clamp((t - t_q) / max(1, t_pg - t_q))
            q += f'<g opacity="{qa:.3f}" transform="translate(960 500) scale({zq:.4f}) translate(-960 -500)">'
            q += text(960, 470, 'BETRAYAL OR EXPRESSION?', 96, 'Abril', CREAM, 'middle')
            if t >= t_exp:
                q += drawn_path('M1000,500 C1200,510 1400,507 1560,498', D.mark_p(t, t_exp, 0.35), TE, 9)
            if t >= t_cuba:
                q += note(960, 640, 'For Cuba: an expression, right up to the gate.', 40, TE,
                          prog=(tq - t_cuba) / max(0.5, Wd.end('the gate') - t_cuba), anchor='middle')
            q += '</g>'
        return {'h': {'ov': q + page}}
    return S, frame, [(stem, a, b2), ('', max(0.0, dur - (b2 - a)))], dur, b2 - a


PIECES = dict(decl_consent=decl_consent)     # Ep 3 pieces go here (decl_armies / ledger2: Ep 2 references)


# ================================================================ owner C, Dec 2 (added): the Ep 3 Declaration pieces
# Every return to the consent line is Ep 1's hold frame (D.HOLD, D.hold_cam): #4 and #79 add the two orange question
# strips under it; the marks build up over the episode: #23 one underline, #66 two, #74 two + the loop, #79 all three.
Q1, Q2 = 'LIVING UP TO IT?', 'WALKING AWAY?'
QPOS = {Q1: (470, 800), Q2: (1010, 900)}          # screen px, under the lit line (same place in #4 and #79)


def q_strips(t, t1, t2, dim2=None, dim1=None):
    """the two question strips; dim1/dim2(t) -> 0..1 dims a strip (the answer in #79)"""
    o = ''
    for s_, t0, dm in ((Q1, t1, dim1), (Q2, t2, dim2)):
        if t0 is None or t < t0:
            continue
        x, y = QPOS[s_]
        drop = ease_out(clamp((t - t0) / 0.35))
        op = 1 - 0.65 * (dm(t) if dm else 0.0)
        o += (f'<g opacity="{op:.3f}" transform="translate(0,{-26 * (1 - drop):.1f})">'
              + highlight(x, y, s_, 64, prog=(step12(t) - t0) / 0.27) + '</g>')
    return o


def _add_ov(frame, extra):
    def f2(t):
        fr = frame(t)
        fr['h']['ov'] = extra(t) + fr['h']['ov']
        return fr
    return f2


def decl_question():
    """#4 ch 2: back on the line, lit; LIVING UP TO IT? / WALKING AWAY? drop under it as the question is asked"""
    stem, a, b = slot('ch02_the_question', 'So when the United States', 'walking away from it')
    Wd = Words2(stem, t0=a)
    t1, t2 = Wd.at('living up to'), Wd.at('walking away')
    dur = max(b - a, t1 + read_time(Q1), t2 + read_time(Q2) - 0.6, b - a + 0.6)
    S, frame = D.line_piece('decl_question', stem, a, dur, 0.0, lambda t: '')
    frame = _add_ov(frame, lambda t: q_strips(t, t1, t2))
    return S, frame, [(stem, a, b), ('', max(0.0, dur - (b - a)))], dur, b - a


def _silent_mark(name, marks, dur=2.3, dip=0.0):
    """a hard cut to the line, a mark draws, silence (the gag cuts #23, #66, #74)"""
    S, frame = D.line_piece(name, 'ch02_the_question', 0.0, dur + dip, 0.0, marks)
    if dip:
        frame = _add_ov(frame, lambda t: '')
        f0 = frame

        def frame(t):
            fr = f0(t)
            k = ease_io(clamp((t - dur) / dip))
            if k > 0:
                fr['h']['ov'] += f'<rect x="-10" y="-10" width="1940" height="1100" fill="#000" opacity="{k:.3f}"/>'
            return fr
    return S, frame, [('', dur + dip)], dur + dip, 0.0


def decl_mark1():
    """#23 ch 5, free after 'nobody asked the Filipinos': one teal underline draws, silence"""
    return _silent_mark('decl_mark1', lambda t: D.underline(0, D.mark_p(t, 0.35, 0.6)))


def decl_mark2():
    """#66 ch 11, free after 'partly to stop it': the first underline is there, a second draws"""
    return _silent_mark('decl_mark2', lambda t: D.underline(0, 1.0) + D.underline(1, D.mark_p(t, 0.35, 0.6)))


LOOP_D = D.hand_loop(**D.LOOP)


def decl_mark3():
    """#74 ch 13, free after 'chosen in Washington': two underlines, the line is circled; silence; dip to black"""
    return _silent_mark('decl_mark3', lambda t: D.underline(0, 1.0) + D.underline(1, 1.0) + drawn_path(LOOP_D, D.mark_p(t, 0.35, 0.8), TE, 8),
                        dur=2.5, dip=0.5)


# the six League tabs (#26) under the line in #79: they slide in on "some Americans said so", tip over on "They lost."
TABS6 = ['PRINCIPLE', 'MONEY', 'CONSCIENCE', 'JOBS', 'RACE', 'HOME']


def tabs6(t, t_in, t_lost):
    o = ''
    x = 250
    for i, s_ in enumerate(TABS6):
        w = len(s_) * 17 + 40
        ti = t_in + 0.12 * i
        if t < ti:
            x += w + 18
            continue
        u = ease_out(clamp((t - ti) / 0.35))
        tl = t_lost + 0.08 * i
        f = ease_io(clamp((t - tl) / 0.45)) if t >= tl else 0.0
        y = 1010 - 60 * u
        o += (f'<g opacity="{u * (1 - 0.55 * f):.3f}" transform="translate({x + w / 2:.1f},{y + 30 * f:.1f}) rotate({-3 + 78 * f:.1f}) translate({-w / 2:.1f},-24)">'
              f'<rect x="4" y="6" width="{w}" height="46" rx="6" fill="#000" opacity="0.4"/>'
              f'<rect width="{w}" height="46" rx="6" fill="{CREAM}"/><rect width="{w}" height="8" rx="3" fill="{OR}"/>'
              + tag(w / 2, 36, s_, 24, INK, 'middle') + '</g>')
        x += w + 18
    return o


def decl_answer():
    """#79 ch 15: the line with all three marks; the two strips return on the question; on 'it was a betrayal' WALKING AWAY?
    stays lit and the other dims; the six League tabs slide in on 'some Americans said so' and tip over on 'They lost.'"""
    stem, a, b = slot('ch15_back_to_the_question', 'So was it a betrayal', 'They lost')
    Wd = Words2(stem, t0=a)
    t1, t2 = Wd.at('betrayal of American'), Wd.at('or an expression')
    t_ans, t_some, t_lost = Wd.at('it was a betrayal'), Wd.at('some Americans said'), Wd.at('They lost')
    dur = max(b - a + 1.0, t_lost + 1.4)
    marks = lambda t: D.underline(0, 1.0) + D.underline(1, 1.0) + drawn_path(LOOP_D, 1.0, TE, 8)
    S, frame = D.line_piece('decl_answer', stem, a, dur, 0.0, marks)
    dim1 = lambda t: clamp((t - t_ans) / 0.4)
    frame = _add_ov(frame, lambda t: q_strips(t, t1, t2, dim1=dim1) + tabs6(t, t_some, t_lost))
    return S, frame, [(stem, a, b + 0.15), ('', max(0.0, dur - (b + 0.15 - a)))], dur, b - a


# ---------------------------------------------------------------- ch 12: the grievance, and "We have"
# measured off the 5000 px scan (world px = scan px): "He has plundered our seas, ravaged our Coasts, burnt our towns, and
# destroyed the Lives / of our people."
P_LINES = {1: dict(band=(3212, 3300), xh=(3240, 3278)), 2: dict(band=(3300, 3390), xh=(3328, 3364))}
P_WORDS = [('He', 1, 2855, 2935), ('has', 1, 2965, 3040), ('plundered', 1, 3055, 3245), ('our', 1, 3255, 3315),
           ('seas,', 1, 3330, 3435), ('ravaged', 1, 3445, 3600), ('our', 1, 3605, 3665), ('Coasts,', 1, 3670, 3870),
           ('burnt', 1, 3875, 3990), ('our', 1, 4000, 4060), ('towns,', 1, 4065, 4230), ('and', 1, 4255, 4330),
           ('destroyed', 1, 4345, 4545), ('the', 1, 4560, 4620), ('lives', 1, 4635, 4740),
           ('of', 2, 285, 325), ('our', 2, 325, 385), ('people.', 2, 385, 560)]
P_Y0, P_Y1 = 2500, 4100
UNDER_P = (3870, 3292, 4232, 3288, 6)        # "burnt our towns"
HEHAS_P = (2850, 3212, 3045, 3290)            # "He has" of the grievance


def _grievance_stage(name, dur):
    S = D.stage(name, dur, bg=False)
    S.world.append(f'<rect x="-6000" y="-3000" width="17000" height="11000" fill="{D.PAPER}"/>')
    S.world.append(f'<image href="{S.img(D.toned(P_Y0, P_Y1))}" x="0" y="{P_Y0}" width="5000" height="{P_Y1 - P_Y0}"/>')
    S.world.append('<g id="wash"></g>')
    S.defs.append('<mask id="gm"><rect x="-6000" y="-3000" width="17000" height="11000" fill="#fff"/><g id="holes"></g></mask>')
    S.world.append('<rect id="dim" x="-6000" y="-3000" width="17000" height="11000" fill="#0d0c09" mask="url(#gm)" opacity="0"/>')
    S.world.append('<g id="marks"></g>')
    S.over.append('<g id="ov"></g>')
    return S


def _lit_holes(edge):
    L0 = {1: P_WORDS[0][2] - 18, 2: P_WORDS[15][2] - 18}
    holes, wash = '', ''
    for ln in (1, 2):
        if edge[ln] is None:
            continue
        y0, y1 = P_LINES[ln]['band']
        h0, h1 = P_LINES[ln]['xh']
        x0, x1 = L0[ln], edge[ln]
        holes += f'<rect x="{x0}" y="{y0}" width="{x1 - x0:.0f}" height="{y1 - y0}" rx="30" fill="#000" filter="url(#soft4)"/>'
        wash += (f'<rect x="{x0 + 8}" y="{h0}" width="{max(0, x1 - x0 - 16):.0f}" height="{h1 - h0}" rx="10" fill="{OR}" '
                 f'opacity="0.32" style="mix-blend-mode:multiply"/>')
    return holes, wash


def decl_he_has():
    """#68 ch 12: Ep 1/Ep 2's grievance move: the parchment fades up from black, dims, the line lights word by word as read
    with the orange wash; 'burnt our towns' gets the teal underline on the words"""
    stem, a, b = slot('ch12_he_has_we_have', 'The Declaration of Independence', 'lives of our people')
    Wd = Words2(stem, t0=a)
    dur = b - a + 1.0
    S = _grievance_stage('decl_he_has', dur)
    i0 = Wd._find('He has plundered our seas')[0]
    ws = [(Wd.w[i0 + k]['s'] - a, Wd.w[i0 + k]['e'] - a) for k in range(len(P_WORDS))]
    for k, (w, *_r) in enumerate(P_WORDS):
        assert _norm(Wd.w[i0 + k]['w']) == _norm(w), (Wd.w[i0 + k]['w'], w)

    def lit(t):
        edge = {1: None, 2: None}
        for (w, ln, x0, x1), (s, e) in zip(P_WORDS, ws):
            if t < s - 0.04:
                break
            u = clamp((t - s + 0.04) / max(0.12, e - s))
            start = edge[ln] if edge[ln] is not None else x0 - 14
            edge[ln] = max(start, x0 + (x1 - x0) * u + (14 if u >= 1 else 0))
        return edge
    t_one, t_l1, t_l2, t_end = Wd.at('One of them'), ws[0][0], ws[15][0], ws[-1][1]
    tb0, tb1 = ws[8][0], ws[10][1]
    cam = Camera([(0.0, 3400, 3150, 0.55), (t_one, 3150, 3240, 0.80), (t_l1 - 0.1, 3050, 3255, 1.02),
                  (ws[7][1], 3550, 3258, 1.0), (tb1, 4050, 3262, 1.05), (ws[14][1], 4300, 3266, 0.98),
                  ((ws[14][1] + t_l2) / 2, 2400, 3300, 0.42), (t_l2 + 0.05, 600, 3330, 0.95), (t_end + 0.3, 700, 3330, 0.93),
                  (dur, 700, 3332, 0.95)], wobble=1.0)

    def frame(t):
        holes, wash = _lit_holes(lit(step12(t)))
        marks = ''
        if t >= tb0:
            x0, y0, x1, y1, bow = UNDER_P
            w = x1 - x0
            d = f'M{x0},{y0} C{x0 + 0.3 * w:.0f},{y0 + bow} {x0 + 0.7 * w:.0f},{y1 + bow * 0.7:.0f} {x1},{y1}'
            marks += drawn_path(d, D.mark_p(t, tb0, tb1 - tb0), TE, 9)
        dim = 0.45 * ease_out(clamp((t - t_one) / 0.6))
        fade = 1 - ease_out(clamp(t / 0.6))
        ov = D.source_tag() + (f'<rect x="-10" y="-10" width="1940" height="1100" fill="#000" opacity="{fade:.3f}"/>' if fade > 0 else '')
        return {'t': {'CAM': cam.transform(t)}, 'o': {'dim': f'{dim:.3f}'}, 'h': {'holes': holes, 'wash': wash, 'marks': marks, 'ov': ov}}
    return S, frame, [(stem, a, b + 0.2), ('', max(0.0, dur - (b + 0.2 - a)))], dur, b - a


def decl_we_have():
    """#71 ch 12, free after the crack hold: back on the grievance, still lit; 'He has' is struck through in teal and
    'We have' written above it in the teal hand; then the camera pushes into the parchment's fibres (S1's smoke takes over)"""
    dur = 4.6
    S = _grievance_stage('decl_we_have', dur)
    full = {1: P_WORDS[14][3] + 14, 2: P_WORDS[-1][3] + 14}
    x0, y0, x1, y1 = HEHAS_P
    cx = (x0 + x1) / 2
    cam = Camera([(0.0, 3000, 3250, 0.80), (0.5, 2980, 3238, 0.98), (2.4, 2960, 3215, 1.06),
                  (3.4, 2950, 3200, 2.4), (dur, 2945, 3195, 9.0)], wobble=1.0)

    def frame(t):
        holes, wash = _lit_holes(full)
        hh = clamp((t - 0.2) / 0.4)
        holes += (f'<rect x="{x0 - 22}" y="{y0 - 60}" width="{x1 - x0 + 120}" height="{y1 - y0 + 70}" rx="30" fill="#000" '
                  f'opacity="{ease(hh):.3f}" filter="url(#soft4)"/>')
        marks = drawn_path(f'M{x0 - 6},3262 Q{cx:.0f},3254 {x1 + 8},3246', D.mark_p(t, 0.45, 0.3), TE, 10)
        if t >= 0.9:
            p = (step12(t) - 0.9) / 0.9
            marks += f'<g transform="rotate(-4 {x0} 3196)">' + note(x0 - 12, 3196, 'We have', 50, TE, prog=p) + '</g>'
        dim = 0.45 * (1 - ease_io(clamp((t - 3.0) / 1.2)))
        return {'t': {'CAM': cam.transform(t)}, 'o': {'dim': f'{dim:.3f}'},
                'h': {'holes': holes, 'wash': wash, 'marks': marks, 'ov': D.source_tag() if t < 3.0 else ''}}
    return S, frame, [('', dur)], dur, 0.0


# ---------------------------------------------------------------- ch 15: the Ledger, row 3
LEDGER3 = LEDGER2 + [dict(ep='EP 3', years='1898–1902',
                          said='“equal and impartial trade with all parts of the Chinese Empire”',
                          did='fought its allies; zones for Filipino families; shut the door on Chinese people',
                          back='Emilio Aguinaldo, Wu Tingfang')]
SPANS3 = dict(said=('America said it wanted', 'Chinese Empire'), did=('and to get there', 'its allies'),
              back=('Emilio Aguinaldo and', 'answered back'))


def ledger3(v2=False):
    """#80 ch 15: Ep 2's Ledger card (same place and size as Eps 1-2): rows 1 and 2 written, row 3 writes itself in on
    the words; the row runs past the line for its reading time"""
    stem, a, b = slot('ch15_back_to_the_question', 'Every episode of this series', 'answered back')
    Wd = Words2(stem, t0=a)
    t_pg, t_row = Wd.at('Every episode') - 0.1, Wd.at('Line three')
    spans = {k: (Wd.at(s0), Wd.end(s1)) for k, (s0, s1) in SPANS3.items()}
    row = LEDGER3[2]
    longest = max(row['said'], row['did'], key=len)
    dur = max(b - a + 0.3, spans['back'][1] + 1.5, spans['did'][1] + read_time(row['did']) - 1.5)
    if v2:          # Dec 3: fitted to the slot at 1.0x (ends 0.4 s after "answered back."); the page push ends with it
        dur = round(b - a + 0.4, 2)
    S = D.stage('ledger_ep3', dur)
    S.over.append('<g id="ov"></g>')
    ri = 2

    def row_svg(r, i, t, live):
        y = D.ROW_Y + i * D.ROW_H
        o = ''
        rp = pop(t, t_row - 0.2, 0.3) if live else 1.0
        if rp > 0:
            o += g(190, y + 58, rp, text(0, 0, r['ep'], 44, 'Abril', INK))
            o += g(190, y + 92, rp, text(0, 0, r['years'], 19, 'Plex', '#5d574e', extra='letter-spacing="1"'))
        for key, head, x0, x1 in D.COLS:
            lines = D._wrap(r[key], x1 - x0)
            if live:
                s0, s1 = spans[key]
                n = sum(len(l) + 1 for l in lines) * clamp((step12(t) - s0) / max(0.4, s1 - s0))
                prog = []
                for l in lines:
                    prog.append(clamp(n / (len(l) + 1)))
                    n -= len(l) + 1
            else:
                prog = [1.0] * len(lines)
            hand = D.HAND if len(lines) <= 3 else D.HAND * 0.86
            step = 46 if len(lines) <= 3 else 38
            y0 = y + 68 - (len(lines) - 1) * step / 2
            for li, (ln, pp) in enumerate(zip(lines, prog)):
                if pp > 0:
                    o += note(x0, y0 + li * step, ln, hand, TE, prog=pp)
        return o

    def frame(t):
        tq = step12(t)
        o = D.ledger_page(1)
        for key, head, x0, x1 in D.COLS:
            th = spans[key][0]
            if t >= th:
                p = clamp((tq - th) / 0.25)
                wd = len(head) * 13.6 + 30
                o += f'<rect x="{x0 - 14}" y="{D.HEAD_Y - 27}" width="{wd * p:.0f}" height="38" fill="{OR}" filter="url(#tear)"/>'
            o += text(x0, D.HEAD_Y, head, 19, 'Plex', INK, extra='letter-spacing="2"')
        for i, r in enumerate(LEDGER3):
            o += row_svg(r, i, t, live=(i == ri))
        if t >= t_pg + 0.15:
            o += highlight(176, 232, 'THE LEDGER', 54, prog=(tq - t_pg - 0.15) / 0.27)
        page = ''
        if t >= t_pg:
            s_ = pop_s(t, t_pg, 0.45, 1.3)
            zt = 1 + 0.08 * ease_io(clamp((t - t_row) / max(1, dur - t_row)))
            page = (f'<g transform="translate(960,{430 + 40 * (1 - ease_out(clamp((t - t_pg) / 0.45))):.1f}) scale({s_ * zt:.4f}) '
                    f'rotate({-0.6 - 1.4 * (1 - clamp((t - t_pg) / 0.45)):.2f}) translate(-960,-430)">{o}</g>')
        return {'h': {'ov': page}}
    return S, frame, [(stem, a, b + 0.15), ('', max(0.0, dur - (b + 0.15 - a)))], dur, b - a


PIECES.update(decl_question=decl_question, decl_mark1=decl_mark1, decl_he_has=decl_he_has, decl_we_have=decl_we_have,
              decl_mark2=decl_mark2, decl_mark3=decl_mark3, decl_answer=decl_answer, ledger3=ledger3)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == 'still':
        S, frame, segs, dur, slot_len = PIECES[args[1]]()
        for p in D.stills(S, frame, [float(x) for x in args[2:]]):
            print(p)
        sys.exit()
    os.makedirs(OUT, exist_ok=True)
    for n in args or list(PIECES):
        S, frame, segs, dur, slot_len = PIECES[n]()
        S.dur = dur
        clip = D.render(S, frame, segs)
        name = 'desk_ledger' if n == 'ledger' else n
        out = os.path.join(OUT, name + '.mp4')
        shutil.copy(clip, out)
        for k, ts in enumerate([dur * 0.3, dur * 0.65, dur - 0.1]):
            fi = min(int(round(ts * FPS)), int(round(dur * FPS)) - 1)
            shutil.copy(os.path.join(S.dir, 'f', f'{fi:04d}.png'), os.path.join(OUT, f'{name}_{ts:05.2f}.png'))
        msg = f'{name}: {dur:.2f} s against a {slot_len:.2f} s slot ({dur - slot_len:+.2f})'
        print(msg, flush=True)
        open(os.path.join(BUILD, 'render_log.txt'), 'a').write(msg + '\n')
