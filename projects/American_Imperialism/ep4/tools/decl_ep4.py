"""decl_ep4 (Dec 12, 2026): the Ep 4 Declaration pieces and the finished Ledger, from Ep 3's decl_v2 (flat vector 1776 card)
and decl_ep3.ledger3 (both imported, not edited).

  decl_consent   ch 2   the consent line, "The people have to say yes."            (orange)
  decl_mark1     ch 3   free, one teal underline (after "votes to eleven.")         (orange)
  decl_mark2     ch 4   free, a second underline ("No Panamanian signed the treaty.")(orange)
  decl_he_has    ch 10  the dissolved-legislatures grievance + the Translation      (black)
  decl_we_have   ch 10  "He has" struck, "We have" above it; pushes into the paper (SET 11 takes over) (black)
  decl_mark3     ch 10  free, the circle; dips to black                             (black)
  decl_answer    ch 12  BETRAYAL? / EXPRESSION? -> BOTH -> the ideals became the reason (teal)
  ledger4        ch 12  row 4 writes itself in, then 4 s on all four rows
  decl_final     ch 12  free, the consent line, marks gone, slow push, 5 s          (teal)

  python -X utf8 tools/decl_ep4.py [name ...] [--test t ...]
-> C:/15minhistory_renders/ep4/renders/2d/decl/<name>/<name>.mp4 + _contact.jpg
"""
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ex_style4                                        # noqa: E402
sys.modules['ex_style3'] = ex_style4
import decl_v2 as V                                     # noqa: E402  (ep3)
from decl_v2 import (P, Cam, Place, T, tape, band, credit, drawn, hand_path, line_piece, marks_svg, consent_geom,  # noqa
                     hold_cam, c76, text_w, clamp, ease, ease_out, TE_HAND, CREAM, INK, ORANGE, TEAL, CORAL)
from ex_style4 import Words4, slot4, wav, EP4           # noqa: E402
P.BUILD = os.path.join(EP4, 'build', 'decl')
os.makedirs(P.BUILD, exist_ok=True)
V.OUT = P.no_d('C:/15minhistory_renders/ep4/renders/2d/decl')
os.makedirs(V.OUT, exist_ok=True)

# the grievance block of the card: the 1776 text around Ep 4's complaint (the Stone engraving's order)
_G = {'G0': 'He has called together legislative bodies at places unusual, uncomfortable, and distant from the depository of their public',
      'G1': 'Records. \u2014 He has dissolved Representative Houses repeatedly, for opposing with manly firmness his invasions on the',
      'G2': 'rights of the people. \u2014 He has refused for a long time, after such dissolutions, to cause others to be elected; whereby the'}
V.BODY[:] = [(k, _G.get(k, v)) for k, v in V.BODY]


def credit2(_s, op=1.0):
    """Dec 12: two short lines inside the safe box (Ep 3's one line ran on past its own box over the page)"""
    if op <= 0:
        return ''
    L = ['DECLARATION OF INDEPENDENCE, 1776', 'REDRAWN (STONE ENGRAVING, 1823)']
    w = max(text_w(x, 18, 'Plex') for x in L) * 1.06 + 24
    return (f'<g opacity="{op:.3f}"><rect x="96" y="968" width="{w:.0f}" height="58" fill="#111" opacity="0.85"/>'
            + ''.join(T(108, 991 + i * 24, x, 18, 'Plex', '#d8d2c6', extra='letter-spacing="0.5"') for i, x in enumerate(L)) + '</g>')


V.credit = credit2


def black_in(t, d=0.4):
    k = 1 - ease_out(clamp(t / d))
    return f'<rect x="-10" y="-10" width="1940" height="1100" fill="#000" opacity="{k:.3f}"/>' if k > 0 else ''


def p_mark2():
    """Ep 4's second underline sits in ch 4: the orange act (Ep 3's was black)"""
    return _mark(2, 'orange', 1.9)


def _mark(n, way, dur, dip=0.0):
    total = round(dur + dip, 2)
    c, x0, x1, y, size = consent_geom()
    hx, hy, hz = hold_cam()
    cam = Cam([(0.0, hx, hy, hz), (total, hx, hy, hz * 1.04)])

    def world(t):
        o = band(x0, x1, y, size, 1.0)
        p = ease_out(clamp((t - 0.22) / 0.55))
        return o + (marks_svg(n, p) if n < 3 else marks_svg(2, 1.0, loop_p=ease_out(clamp((t - 0.22) / 0.7))))

    def ov(t):
        k = ease(clamp((t - dur) / dip)) if dip else 0.0
        return f'<rect x="-10" y="-10" width="1940" height="1100" fill="#000" opacity="{k:.3f}"/>' if k > 0 else ''
    S, frame = line_piece(f'decl_mark{n}', way, total, cam, world, ov, credit_until=-1.0)
    return dict(S=S, frame=frame, audio=None, slot=total, stills=[0.1, 0.6, 1.1, total - 0.05], labels=['cut in', 'the mark draws', 'drawn', 'end'])


SEQ = ('He has dissolved Representative Houses repeatedly, for opposing with manly firmness his invasions on the '
       'rights of the people.').split()


def _griev_boxes():
    c = c76()
    g1, g2 = c.words('G1'), c.words('G2')
    i = [k for k, w in enumerate(g1) if w[0] == 'He'][0]
    b = [('G1',) + w[1:] for w in g1[i:]] + [('G2',) + w[1:] for w in g2[:4]]
    assert len(b) == len(SEQ), (len(b), len(SEQ))
    return c, b


def p_he_has():
    stem, a, b = slot4('ch10', 'The Declaration of Independence', 'stood up to him')
    Wd = Words4(stem, t0=a)
    dur = round(b - a + 0.3, 2)
    c, boxes = _griev_boxes()
    i0 = Wd._find('He has dissolved Representative')[0]
    times = [(Wd.w[i0 + k]['s'] - a, Wd.w[i0 + k]['e'] - a) for k in range(len(SEQ))]
    L1, L2 = c.lines['G1'], c.lines['G2']
    n1 = sum(1 for x in boxes if x[0] == 'G1')
    t_one, t_tr = Wd.at('One of them'), Wd.at('Translation')
    z = 2.35
    half = 960 / z
    xa, xb = boxes[0][1] + half - 110 / z, boxes[n1 - 1][2] - half + 150 / z
    xc = boxes[-1][2] - 90
    yl = L1[1] + 30
    cam = Cam([(0.0, c.w / 2, c.h / 2 - 60, 0.46), (t_one - 0.2, c.w / 2, c.h / 2 - 60, 0.5),
               (times[0][0] - 0.05, xa, yl, z), (times[5][1], xa + 40, yl, z), (times[n1 - 3][0], xb, yl, z),
               (times[n1 - 1][1], xb + 10, yl, z), (times[n1][0] + 0.55, max(half - 60, xc - 100), yl + 30, z),
               (t_tr + 0.2, max(half - 60, xc - 100), yl + 60, z * 0.97), (dur, max(half - 60, xc - 100), yl + 66, z)])
    d0 = [k for k, w in enumerate(SEQ) if w == 'dissolved'][0]
    u0, u1 = boxes[d0][1], boxes[d0 + 2][2]

    def world(t):
        o = ''
        for ln, L in (('G1', L1), ('G2', L2)):
            bx = [(q, tm) for q, tm in zip(boxes, times) if q[0] == ln]
            edge = None
            for (_, x0, x1), (s, e) in bx:
                if t >= s - 0.04:
                    edge = x0 + (x1 - x0) * clamp((t - s + 0.04) / max(0.12, e - s))
            if edge:
                o += band(bx[0][0][1], edge, L[1], L[4], 1.0)
        ts = times[d0][0]
        if t >= ts:
            y = L1[1]
            o += drawn(hand_path([(u0 - 4, y + 10), ((u0 + u1) / 2, y + 14), (u1 + 4, y + 9)]),
                       ease_out((t - ts) / (times[d0 + 2][1] - ts + 0.1)), TE_HAND, 6)
        return o

    TR = ["he shut down the colonies'", 'elected assemblies whenever', 'they stood up to him']
    tw_ = [Wd.at('he shut down'), Wd.at('elected assemblies'), Wd.at('they stood up')]

    def ov(t):
        o = black_in(t, 0.5)
        if t >= t_tr - 0.05:
            u = ease_out(clamp((t - t_tr + 0.05) / 0.3))
            o += (f'<g opacity="{u:.3f}"><rect x="372" y="716" width="1190" height="300" fill="#000" opacity="0.28"/>'
                  f'<rect x="365" y="707" width="1190" height="300" fill="{CREAM}"/><rect x="365" y="707" width="14" height="300" fill="{TEAL}"/>'
                  + T(410, 752, 'TRANSLATION', 28, 'Plex', '#6b655a', extra='letter-spacing="4"') + '</g>')
            for k, (ln, t0) in enumerate(zip(TR, tw_)):
                q = clamp((t - t0) / 0.75)
                n = int(round(len(ln) * q))
                o += T(410, 820 + 76 * k, ln[:n], 72, 'Pen', TE_HAND) if n else ''
        return o
    S, frame = line_piece('decl_he_has', 'black', dur, cam, world, ov, credit_until=4.4)
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.15), slot=b - a,
                stills=[1.0, times[1][1], times[4][1], times[n1 - 1][1], times[-1][1], dur - 0.05],
                labels=['the card', 'He has', 'dissolved', 'invasions on the', 'rights of the people', 'Translation'])


def p_we_have():
    stem, a, b = slot4('ch10', 'That was what a king', 'to a republic')
    Wd = Words4(stem, t0=a)
    push = 0.75
    dur = round(b - a + 0.15 + push, 2)
    c, boxes = _griev_boxes()
    L1 = c.lines['G1']
    hx0, hx1 = boxes[0][1], boxes[1][2]
    y = L1[1]
    t_k, t_h, t_a = Wd.at('what a king'), Wd.at('In Haiti'), Wd.at('Americans did')
    cx = (hx0 + hx1) / 2 + 190
    t1 = dur - push
    cam = Cam([(0.0, cx + 40, y - 10, 2.7), (t_h, cx, y - 14, 3.1), (t1, cx - 30, y - 18, 3.45), (dur, hx0 + 210, y + 12, 13.0)])
    n1 = sum(1 for x in boxes if x[0] == 'G1')

    def world(t):
        o = band(hx0, boxes[n1 - 1][2], y, L1[4], 1.0) + band(boxes[n1][1], boxes[-1][2], c.lines['G2'][1], L1[4], 1.0)
        o += drawn(hand_path([(hx0 - 6, y - 8), ((hx0 + hx1) / 2, y - 12), (hx1 + 6, y - 14)]), ease_out(clamp((t - t_h) / 0.3)), TE_HAND, 6)
        p = clamp((t - t_a) / 0.7)
        if p > 0:
            s = 'We have'
            n = max(1, int(round(len(s) * p)))
            w = text_w(s, 62, 'Pen')
            o += (f'<g transform="rotate(-3 {hx0} {y - 36})"><rect x="{hx0 - 14:.0f}" y="{y - 78:.0f}" width="{w + 28:.0f}" height="50" rx="8" fill="{CREAM}" opacity="{0.95 * clamp(p * 4):.2f}"/>'
                  + T(hx0 - 2, y - 36, s[:n], 62, 'Pen', TE_HAND) + '</g>')
        return o

    S, frame = line_piece('decl_we_have', 'black', dur, cam, world, lambda t: '', credit_until=-1)
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.15), slot=b - a, stills=[0.4, t_h + 0.5, t_a + 0.9, dur - 0.4, dur - 0.05],
                labels=['a king', 'struck', 'We have', 'the push', 'end'])


def p_answer():
    stem, a, b = slot4('ch12', 'So, betrayal or', 'become the reason')
    Wd = Words4(stem, t0=a)
    dur = round(b - a + 0.4, 2)
    t1, t2, tb, ti, tr = Wd.at('betrayal or'), Wd.at('expression?'), Wd.at('both.'), Wd.at('the ideals'), Wd.at('the reason.')
    c, x0, x1, y, size = consent_geom()
    hx, hy, hz = hold_cam()
    cam = Cam([(0.0, hx, hy + 24, hz * 0.98), (dur, hx, hy + 24, hz * 1.05)])

    def ov(t):
        o = ''
        k = clamp((t - ti + 0.35) / 0.3)                   # the question strips leave before the answer card
        for s_, t0, x, r in (('A BETRAYAL?', t1, 560, -2), ('AN EXPRESSION?', t2, 1330, 1.5)):
            if t >= t0 - 0.05 and k < 1:
                g = tape(x, 735, s_, 66, 'teal', rot=r, u=clamp((t - t0 + 0.05) / 0.3), anchor='middle')
                o += f'<g opacity="{1 - k:.3f}">{g}</g>'
        if t >= tb - 0.05 and k < 1:
            o += f'<g opacity="{1 - k:.3f}">' + tape(960, 880, 'BOTH', 84, 'orange', rot=-1, u=clamp((t - tb + 0.05) / 0.28), anchor='middle') + '</g>'
        if t >= ti - 0.05:
            two = ['THE IDEALS HAD', 'BECOME THE REASON.'] if t >= Wd.at('become') else ['THE IDEALS HAD', '']
            u = clamp((t - ti + 0.05) / 0.3)
            o += tape(960, 735, 'x', 78, 'teal', rot=-1, u=u, anchor='middle', lines=two) if t >= Wd.at('become') else tape(960, 735, 'THE IDEALS HAD', 78, 'teal', rot=-1, u=u, anchor='middle')
        return o
    S, frame = line_piece('decl_answer', 'teal', dur, cam, lambda t: band(x0, x1, y, size, 1.0) + marks_svg(2, 1.0, 1.0), ov, credit_until=2.2)
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.2), slot=b - a, stills=[0.3, t2 + 0.5, tb + 0.5, ti + 0.4, dur - 0.1],
                labels=['the circle', 'the question', 'both', 'the ideals', 'the reason'])


def p_final():
    """the last picture of the series: the line alone. The marks are gone; 'deriving their just powers from the consent of
    the governed' is in frame whole, the band sweeps once, a slow push; no narration"""
    dur = 5.0
    c = c76()
    x0, x1, y, size = c.phrase('W3', 'deriving their just powers from the consent of the governed')
    cam = Cam([(0.0, (x0 + x1) / 2, y - 40, 1.75), (dur, (x0 + x1) / 2, y - 14, 2.0)])
    S, frame = line_piece('decl_final', 'teal', dur, cam, lambda t: band(x0, x1, y, size, ease(clamp((t - 0.5) / 1.6))),
                          lambda t: black_in(t, 0.35), credit_until=3.4)
    return dict(S=S, frame=frame, audio=None, slot=dur, stills=[0.3, 1.3, 2.5, dur - 0.05], labels=['in', 'sweep', 'lit', 'end'])


# ====================================================================================== the Ledger, all four rows
def ledger4():
    import decl_ep3 as E
    from decl_ep3 import D, LEDGER3, pop, g, text, note, clamp as cl, ease_out as eo, highlight, step12, INK as IK, OR, TE
    from vkit import ease_io
    import kit as _K
    from xml.sax.saxutils import escape as _esc

    def note(x, y, st, size=58, fill=None, prog=1.0, anchor='start'):     # Dec 12: one clean ink, no outline (the doubled stroke did not read)
        n = int(len(st) * cl(prog))
        if n <= 0:
            return ''
        return (f'<text x="{x}" y="{y}" font-family="{_K.fam("Nanum")}" font-size="{size * 1.62:.0f}" fill="#0e5e52" '
                f'text-anchor="{anchor}" xml:space="preserve">{_esc(st[:n])}</text>')
    ROWS4 = LEDGER3 + [dict(ep='EP 4', years='1898\u20131917',
                            said='\u201cnever again seek one additional foot of territory by conquest\u201d',
                            did='policed the Caribbean with the Marines, and held Haiti for 19 years',
                            back='Charlemagne P\u00e9ralte')]
    stem, a, b = slot4('ch12', 'Every episode of this', 'answered back')
    Wd = Words4(stem, t0=a)
    hold = 4.0
    dur = round(b - a + hold, 2)
    t_pg, t_row = 0.0, Wd.at('Line four')
    spans = dict(said=(Wd.at('never again seek'), Wd.end('by conquest')), did=(Wd.at('It policed'), Wd.end('the Marines')),
                 back=(Wd.at('Charlemagne'), Wd.end('answered back')))
    t_back = spans['back'][1]
    S = D.stage('ledger_ep4', dur)
    S.over.append('<g id="ov"></g>')

    def row_svg(r, i, t, live):
        y = D.ROW_Y + i * D.ROW_H
        o = ''
        rp = pop(t, t_row - 0.1, 0.3) if live else 1.0
        if rp > 0:
            o += g(190, y + 58, rp, text(0, 0, r['ep'], 44, 'Abril', IK))
            o += g(190, y + 92, rp, text(0, 0, r['years'], 19, 'Plex', '#5d574e', extra='letter-spacing="1"'))
        for key, head, x0, x1 in D.COLS:
            lines = D._wrap(r[key], x1 - x0)
            prog = [1.0] * len(lines)
            if live:
                s0, s1 = spans[key]
                n = sum(len(l) + 1 for l in lines) * cl((step12(t) - s0) / max(0.4, s1 - s0))
                prog = []
                for l in lines:
                    prog.append(cl(n / (len(l) + 1)))
                    n -= len(l) + 1
            small = len(lines) > 2
            hand, step = (D.HAND * 0.82, 34) if small else (D.HAND, 46)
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
            if th <= t:
                p = cl((tq - th) / 0.25)
                o += f'<rect x="{x0 - 14}" y="{D.HEAD_Y - 27}" width="{(len(head) * 13.6 + 30) * p:.0f}" height="38" fill="{OR}" filter="url(#tear)"/>'
            o += text(x0, D.HEAD_Y, head, 19, 'Plex', IK, extra='letter-spacing="2"')
        for i, r in enumerate(ROWS4):
            o += row_svg(r, i, t, live=(i == 3))
        o += highlight(176, 232, 'THE LEDGER', 54, prog=cl((tq - 0.15) / 0.27))
        s_ = E.pop_s(t, t_pg, 0.45, 1.3) if hasattr(E, 'pop_s') else 1.0
        k = ease_io(cl((t - t_row + 0.7) / 1.1)) * (1 - ease_io(cl((t - t_back - 0.15) / 2.2)))     # in on row 4, back out to all four
        z = 1.0 + 0.13 * k
        fy = 430 + (565 - 430) * k                                                                   # the page point held at centre
        z *= 1 + 0.015 * cl((t - t_back) / hold)
        page = (f'<g transform="translate(960,{540 * k + (520 + 40 * (1 - eo(cl(t / 0.45)))) * (1 - k):.1f}) scale({s_ * z:.4f}) '
                f'rotate({-0.6 * (1 - 0.5 * k) - 1.4 * (1 - cl(t / 0.45)):.2f}) translate(-960,{-(565 * (1 - k) + fy * k):.1f})">{o}</g>')
        return {'h': {'ov': page}}
    return E, S, frame, [(stem, a, b + 0.15), ('', max(0.0, dur - (b + 0.15 - a)))], dur, b - a, [1.0, t_row + 1.0, spans['said'][1], spans['did'][1], t_back, dur - 0.1]


def run_ledger(test):
    E, S, frame, segs, dur, slot_len, st = ledger4()
    od = os.path.join(V.OUT, 'ledger4')
    os.makedirs(od, exist_ok=True)
    if test is not None:
        E.D.STILLS = os.path.join(S.dir, 'st')
        os.makedirs(E.D.STILLS, exist_ok=True)
        pn = E.D.stills(S, frame, test or st)
        return V.contact(pn, [f'{x:.2f}' for x in (test or st)], os.path.join(od, 'ledger4_contact.jpg'))
    segs = [((os.path.basename(wav(q[0]))[:-4],) + tuple(q[1:])) if q[0] else q for q in segs]       # ch12 -> ch12_back_to_the_question
    clip = E.D.render(S, frame, segs)
    out = os.path.join(od, 'ledger4.mp4')
    shutil.copy(clip, out)
    pn = []
    for t in st:
        p = os.path.join(S.dir, f'c_{t:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', out, '-frames:v', '1', p], check=True)
        pn.append(p)
    print(f'ledger4 {dur:.2f} s (slot {slot_len:.2f})')
    shutil.rmtree(os.path.join(S.dir, 'f'), ignore_errors=True)
    return V.contact(pn, [f'{t:.2f}s' for t in st], os.path.join(od, 'ledger4_contact.jpg'))


V.PIECES = {'decl_consent': V.p_consent, 'decl_mark1': lambda: _mark(1, 'orange', 1.9), 'decl_mark2': p_mark2, 'decl_he_has': p_he_has,
            'decl_we_have': p_we_have, 'decl_mark3': lambda: _mark(3, 'black', 2.2, 0.45), 'decl_answer': p_answer, 'decl_final': p_final}

if __name__ == '__main__':
    av = sys.argv[1:]
    test = None
    if '--test' in av:
        i = av.index('--test')
        test = [float(x) for x in av[i + 1:]]
        av = av[:i]
    for n in av or list(V.PIECES) + ['ledger4']:
        if n == 'ledger4':
            print(run_ledger(test))
        else:
            if test == []:
                print(V.run(n, V.PIECES[n]()['stills']))
            else:
                print(V.run(n, test))
