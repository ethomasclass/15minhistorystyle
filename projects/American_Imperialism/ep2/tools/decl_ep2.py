"""Ep 2 Declaration pieces and the Ledger, on Ep 1's own parchment frame and Ledger page (ep1/tools/declaration.py, imported,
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
from ex_style import Words2, stage2, read_time, EP2, BUILD
import declaration as D
from vkit import *   # noqa: F401,F403
from vkit import _norm
from kit import note, drawn_path, FPS, highlight, text, tag

# point Ep 1's module at Ep 2's narration and build folders (nothing of Ep 1's is written)
D.Words = Words2
D.stage = lambda name, dur, grain=0.35, bg=True: stage2(name, dur, grain=grain, bg=bg)
D.EP = EP2
D.PARTS = os.path.join(BUILD, 'declaration_parts')
D.STILLS = os.path.join(BUILD, 'declaration_stills_ep2')
for _d in (D.PARTS, D.STILLS):
    os.makedirs(_d, exist_ok=True)
OUT = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/desk'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit import slot   # noqa: E402


# ================================================================ ch 2: the consent of the governed
def decl_consent():
    stem, a, b = slot(2, 'In 1776, America')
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


PIECES = dict(decl_consent=decl_consent, decl_armies=decl_armies, ledger=ledger2)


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
        open(os.path.join(BUILD, 'desk_kit', 'render_log.txt'), 'a').write(msg + '\n')
