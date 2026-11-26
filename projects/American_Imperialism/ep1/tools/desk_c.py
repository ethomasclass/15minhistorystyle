# Desk C: the 2D pieces that replace the last placeholders in the Ep 1 cut (RECUT_PLAN N1, N4, N5, N6, N8), built on
# desk_b's plumbing and the explainers' map kit, every beat keyed to the narration's word times.
#   q_ch04     ch 4  "So, in this series' words ... or an expression of them?": the question card (N1). The two-tablet
#                    balance from ch 9's question_level: BETRAYAL drops and tips it, EXPRESSION drops, and it rocks and
#                    never settles (it settles only in ch 9's closing piece)
#   q_ch09     ch 9  "So let's go back to the question ...": the same card, opening ch 9
#   planters   ch 6  "The planters told it differently ... what happened": (N5 + N6, one piece) the Annexation Club plate
#                    with their claim, labelled as their claim; a whip pan to the Pacific, where Britain and Japan reach
#                    toward Hawaiʻi (still their claim); then east to Washington: Cleveland, and his investigator James
#                    Blount's line out to Honolulu; it ends on the clear desk, so the Cleveland card pops on an empty desk
#   rising     ch 8  "In January 1895, the Queen's supporters tried ... and they failed.": (N4) Honolulu in relief, quiet
#                    palette; the three fights (Diamond Head, Mōʻiliʻili, Mānoa) flare and reach for the palace, then go out
#   title1898  ch 8  "In 1898, she published a book": (N8) the title page of Hawaii's Story by Hawaii's Queen on the desk
#   python3 tools/desk_c.py [piece ...]              render -> renders/tests/transitions/<out>.mp4 (720p, like desk_b)
#   python3 tools/desk_c.py still piece t [t ...]    PNG stills -> build/deskB/stills/
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_b import (dstage, credit, page, render, stills, cached, balance, _tone_print, ARC, TEAL_INK)   # noqa: F401
from vkit import *   # noqa: F401,F403
from vkit import EP
from kit import FPS
import explainers as EX
from pacmap import Pac, PLACES
from kit import fam
FAM_ABRIL = fam('Abril')
HALO = 'stroke="#14120e" stroke-width="6" stroke-linejoin="round" paint-order="stroke"'


def htext(x, y, s, size, family, fill, anchor='middle', ls=0):
    """type over the map, on a dark halo so it reads over land or sea"""
    if family == 'Plex':                                  # small mono type: a dark plate (a halo eats it)
        w = len(s) * size * (0.6 + ls / size) + 20
        x0 = x - w / 2 if anchor == 'middle' else (x - w + 10 if anchor == 'end' else x - 10)
        return (f'<rect x="{x0:.1f}" y="{y - size * 0.95:.1f}" width="{w:.1f}" height="{size * 1.35:.1f}" rx="4" fill="#14120e" opacity="0.85"/>'
                + text(x, y, s, size, family, fill, anchor, extra=f'letter-spacing="{ls}"' if ls else ''))
    return text(x, y, s, size, family, fill, anchor, extra=HALO + (f' letter-spacing="{ls}"' if ls else ''))


def _sub(seg_t, t0, d):
    return clamp((seg_t - t0) / d)


# ================================================================ N1: the question card (ch 4, ch 9)
def _question_open(stem, a, b, name, t_head):
    Wd = Words(stem, t0=a)
    S = dstage(name, b - a)
    S.over.append('<g id="ov"></g>')
    t_b, t_e = Wd.at('betrayal'), Wd.at('expression')
    t_hd = Wd.at(t_head) - 0.05
    S.sound('block_tap_soft', t_b + 0.05, 0.5)
    S.sound('block_tap_soft', t_e + 0.05, 0.5)

    def tilt(t):
        if t < t_b:
            return 0.0
        if t < t_e:                                          # BETRAYAL alone: its side goes down
            return 9 * back_out((t - t_b) / 0.5, 1.3)
        d = t - t_e                                          # EXPRESSION lands: it swings, and keeps on rocking
        return 9 * math.cos(2 * math.pi * d / 2.4) * (0.72 + 0.28 * math.exp(-d * 1.2))

    def frame(t):
        s = pop_s(t, 0.04, 0.4)
        o = balance(tilt(t), t, (('BETRAYAL', t_b), ('EXPRESSION', t_e)), s, 0.0)
        hop = clamp((t - t_hd) / 0.25)
        if hop > 0:
            o += f'<g opacity="{hop:.3f}">' + text(960, 170, 'THE QUESTION THIS SERIES ASKS', 24, 'Plex', TAG, 'middle', extra='letter-spacing="3"') + '</g>'
        z = 1 + 0.04 * ease_io(clamp(t / S.dur))
        o = f'<g transform="translate(960,560) scale({z:.4f}) translate(-960,-560)">{o}</g>'
        return {'h': {'ov': o}}
    return S, frame, [(stem, a, b)], name + '.mp4'


def q_ch04():
    stem = 'ch04_the_pitch_meeting'
    W0 = Words(stem)
    a = W0.at('So, in this') - 0.05
    b = W0.at('Every one of these') + 0.3
    return _question_open(stem, a, b, 'question_card_ch04', 'in this')


def q_ch09():
    stem = 'ch09_back_to_the_question'
    W0 = Words(stem)
    return _question_open(stem, 0.0, W0.at('All four pitches') + 0.3, 'question_card_ch09', 'the question')


# ================================================================ N5 + N6: the planters' version, then Washington (ch 6)
def planters():
    stem = 'ch06_the_heist'
    W0 = Words(stem)
    a = W0.at('The planters told') - 0.1
    b = W0.at('and then he told') + 0.3          # the Cleveland card (qcard) takes over just before "and then"
    Wd = Words(stem, t0=a)
    S = dstage('planters', b - a, bg=False)
    import ch03_explainers as C3
    C3.wide_desk(S, x0=-1200, y0=-1400, w=7600, h=4000, cx=1800, cy=600, r=3200)
    # the plate on the left, their claim to its right
    href = S.img(ARC('ch06_annexation_club_honolulu_1896book.jpg'))
    PW, PH = 860, 860 * 1786 / 2614
    PX, PY = 150, 540 - PH / 2 - 20
    S.world.append(page(href, PX, PY, PW, PH, -1.6, shadow_op=0.55, border=14))
    # the Pacific to the right of the desk, far enough that the whip pan carries
    m = Pac(2300, -60, 2480, 960, bbox=(116, -5, 296, 64))
    S.world.append(EX.map_tablet(m, 'plclip', outline=BONE_D) + EX.hawaii_rings(m, CO))
    S.world.append('<g id="mapov"></g>')
    S.over.append('<g id="ov"></g>')
    HNL, YOK, VIC, DC, SF = m.xy(*PLACES['Honolulu']), m.xy(*PLACES['Yokohama']), m.xy(236.6, 48.4), m.xy(283.0, 38.9), m.xy(*PLACES['San Francisco'])

    T_TOLD, T_Q, T_BR = Wd.at('told it differently'), Wd.at('The Queen'), Wd.at('breaking the law')
    T_IF, T_BRIT, T_JAP, T_WOULD = Wd.at('and if America'), Wd.at('Britain'), Wd.at('Japan'), Wd.end('would.')
    T_WASH, T_GC, T_SENT, T_WH = Wd.at('In Washington'), Wd.at('Grover Cleveland'), Wd.at('sent an investigator'), Wd.end('what happened')
    T_END = S.dur - 0.32
    C_CLAIM = ((HNL[0] + YOK[0]) / 2 + 90, (HNL[1] + YOK[1]) / 2 + 40)
    C_WASH = ((HNL[0] + DC[0]) / 2 - 110, (HNL[1] + DC[1]) / 2 - 30)
    zc = 1920 / (abs(VIC[0] - YOK[0]) + 520)
    zw = 1920 / (abs(DC[0] - HNL[0]) + 900)
    cam = Camera([(0, 960, 540, 1.0), (T_IF - 0.05, 940, 540, 1.04), (T_IF + 0.42, C_CLAIM[0], C_CLAIM[1], zc),
                  (T_WASH - 0.1, C_CLAIM[0] + 30, C_CLAIM[1], zc * 1.04), (T_WASH + 0.9, C_WASH[0], C_WASH[1], zw),
                  (S.dur, C_WASH[0] + 20, C_WASH[1], zw * 1.03)], wobble=0.8)
    S.sound('paper-handle-2', 0.0, 0.25)
    S.sound('block_tap_soft', T_BRIT + 0.05, 0.4)
    S.sound('block_tap_soft', T_JAP + 0.05, 0.4)
    S.sound('block_tap_soft', T_GC + 0.05, 0.4)
    CLAIM = [('The Queen', T_Q), ('was', Wd.at('was the one')), ('breaking', T_BR), ('the law.', Wd.at('the law'))]

    def frame(t):
        tq = step12(t)
        ov = ''
        # their claim, beside the plate: a coral label over it, never as a fact
        if t < T_IF + 0.6:
            e = clamp((tq - T_TOLD + 0.1) / 0.25)
            mo = ''
            if e > 0:
                mo += f'<g opacity="{e:.3f}">' + text(1130, 330, 'WHAT THE PLANTERS CLAIMED', 26, 'Plex', CO, 'start', extra='letter-spacing="3"') + '</g>'
            for li, (y, ws) in enumerate(((440, CLAIM[:2]), (530, CLAIM[2:]))):
                sp = ''.join(f'<tspan fill-opacity="{clamp((tq - tw + 0.03) / 0.2):.3f}">{w}{" " if k == 0 else ""}</tspan>' for k, (w, tw) in enumerate(ws))
                mo += f'<text x="1130" y="{y}" font-family="{FAM_ABRIL}" font-size="66" fill="{CREAM}" xml:space="preserve">{sp}</text>'
            cr = credit('ANNEXATION CLUB, HONOLULU, C. 1893 · W. D. ALEXANDER, 1896 · INTERNET ARCHIVE')
            ov += f'<g opacity="{1 - clamp((t - T_IF) / 0.2):.3f}">{cr}</g>'
            world_claim = mo
        else:
            world_claim = ''
        mp = world_claim
        # on the map: the second half of their claim
        claim_op = 1 - clamp((t - T_WASH) / 0.35)
        if T_IF < t and claim_op > 0:
            o = ''
            for (p, t0, name, dx, anc) in ((VIC, T_BRIT, 'BRITAIN', 0, 'middle'), (YOK, T_JAP, 'JAPAN', 0, 'middle')):
                if t >= t0:
                    u = (tq - t0 - 0.15) / 0.55
                    q = (p[0] + (HNL[0] - p[0]) * 0.86, p[1] + (HNL[1] - p[1]) * 0.86)
                    o += EX.dashed(p, q, ease_out(clamp(u), 2), OR, 6, '16 12')
                o += EX.drop_pin(t, t0, p[0], p[1], OR, OR_D, 1.15)
                if t >= t0 + 0.12:
                    o += f'<g opacity="{clamp((tq - t0 - 0.12) / 0.2):.3f}">' + htext(p[0] + dx, p[1] - 92, name, 40, 'Abril', OR, anc) + '</g>'
            ey = clamp((tq - T_IF - 0.3) / 0.25)
            mp += f'<g opacity="{claim_op:.3f}">{o}</g>'
            ov += f'<g opacity="{min(ey, claim_op):.3f}">' + htext(960, 150, 'WHAT THE PLANTERS CLAIMED', 30, 'Plex', CO, 'middle', 3) + '</g>'
        if t >= T_IF + 0.3:
            u = (tq - T_IF - 0.3) / 0.6
            if u < 1.5:
                mp += f'<circle cx="{HNL[0] - 12:.1f}" cy="{HNL[1] - 8:.1f}" r="{30 + 50 * u:.1f}" fill="none" stroke="{CO}" stroke-width="4" opacity="{max(0, 1 - u / 1.5):.3f}"/>'
            mp += f'<g opacity="{clamp(u * 2):.3f}">' + htext(HNL[0] - 20, HNL[1] + 50 if t < T_SENT else HNL[1] - 50, 'HAWAIʻI', 30, 'Abril', CO) + '</g>'
        # Washington: the new president, and the man he sent
        if t >= T_GC - 0.05:
            o = EX.drop_pin(t, T_GC - 0.05, DC[0], DC[1], TE, TE_D, 1.15)
            lo = clamp((tq - T_GC - 0.1) / 0.2)
            o += f'<g opacity="{lo:.3f}">' + htext(DC[0] - 60, DC[1] - 150, 'GROVER CLEVELAND', 40, 'Abril', CREAM, 'end') \
                 + htext(DC[0] - 60, DC[1] - 108, 'PRESIDENT FROM MARCH 1893', 24, 'Plex', CREAM, 'end', 1) + '</g>'
            if t >= T_SENT:
                u = ease_io(clamp((t - T_SENT) / (T_WH - 0.7 - T_SENT)))
                L1, L2 = math.dist(DC, SF), math.dist(SF, HNL)
                d = u * (L1 + L2)
                o += EX.dashed(DC, SF, d / L1, TE, 6, '16 12')
                if d > L1:
                    o += EX.dashed(SF, HNL, (d - L1) / L2, TE, 6, '16 12')
                pt = (DC[0] + (SF[0] - DC[0]) * min(1, d / L1), DC[1] + (SF[1] - DC[1]) * min(1, d / L1)) if d <= L1 else \
                     (SF[0] + (HNL[0] - SF[0]) * (d - L1) / L2, SF[1] + (HNL[1] - SF[1]) * (d - L1) / L2)
                o += f'<circle cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" r="13" fill="{CREAM}" stroke="{TE_D}" stroke-width="4"/>'
                bo = clamp((tq - T_WH + 0.85) / 0.25)
                o += f'<g opacity="{bo:.3f}">' + htext(HNL[0] + 30, HNL[1] + 92, 'JAMES H. BLOUNT', 36, 'Abril', CREAM, 'middle') \
                     + htext(HNL[0] + 30, HNL[1] + 128, 'INVESTIGATOR · IN HONOLULU, MARCH 1893', 24, 'Plex', CREAM, 'middle', 1) + '</g>'
            mp += o
        # ends on the clear desk for the Cleveland card
        cl = clamp((t - T_END) / 0.25)
        if cl > 0:
            ov += f'<rect width="1920" height="1080" fill="#16140f" opacity="{cl:.3f}"/>'
        return {'t': {'CAM': cam.transform(t)}, 'h': {'mapov': mp, 'ov': ov}}
    return S, frame, [(stem, a, b)], 'planters_washington.mp4'


# ================================================================ N4: the 1895 rising (ch 8 opening)
def _relief_svg(x0, y0, w, h):
    """Oʻahu from the episode's heightmap (assets/geo/oahu_hm.json), as stepped bone contours on the dark sea"""
    import cv2
    d = json.load(open(os.path.join(EP, 'assets', 'geo', 'oahu_hm.json')))
    a = np.array(d['data'], dtype=np.float32).reshape(d['h'], d['w'])
    up = 4
    a = cv2.resize(a, (d['w'] * up, d['h'] * up), interpolation=cv2.INTER_CUBIC)
    a = cv2.GaussianBlur(a, (0, 0), 2.0)
    sx, sy = w / (d['w'] * up), h / (d['h'] * up)
    cols = [(0, '#8d8473'), (120, '#a39a88'), (350, '#b8af9d'), (650, '#cdc4b2'), (950, '#e1d9c9')]
    o = ''
    for lvl, col in cols:
        mk = (a > lvl).astype(np.uint8)
        cs, _ = cv2.findContours(mk, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
        p = ''
        for c in cs:
            if cv2.contourArea(c) < 30:
                continue
            c = cv2.approxPolyDP(c, 1.2, True)[:, 0, :]
            p += 'M' + ' L'.join(f'{x0 + x * sx:.1f},{y0 + y * sy:.1f}' for x, y in c) + 'z'
        if lvl == 0:
            o += f'<path d="{p}" fill="#0d0c09" transform="translate(5,7)" fill-rule="evenodd"/>'
        o += f'<path d="{p}" fill="{col}" fill-rule="evenodd"/>'
    return o, d['bounds']


def rising():
    stem = 'ch08_under_protest'
    W0 = Words(stem)
    a, b = 0.0, W0.at('She was arrested') + 0.45
    Wd = Words(stem, t0=a)
    S = dstage('rising1895', b - a, bg=False)
    S.world.append('<rect x="-2000" y="-2000" width="6000" height="5000" fill="#1d1b17"/>')
    MX0, MY0, MW = 160, -110, 1600
    relief, bb = _relief_svg(MX0, MY0, MW, MW / 1.245)
    MH = MW / 1.245
    S.world.append(relief)
    xy = lambda lon, lat: (MX0 + (lon - bb['lon0']) / (bb['lon1'] - bb['lon0']) * MW, MY0 + (bb['lat1'] - lat) / (bb['lat1'] - bb['lat0']) * MH)
    S.world.append('<g id="mk"></g>')
    S.over.append('<g id="ov"></g>')
    PAL = xy(-157.8588, 21.3069)
    FIGHTS = [(xy(-157.806, 21.262), 'JAN 6 · DIAMOND HEAD', (40, 70), 'start'), (xy(-157.822, 21.296), 'JAN 7 · MŌʻILIʻILI', (40, 8), 'start'),
              (xy(-157.803, 21.328), 'JAN 9 · MĀNOA', (36, -40), 'start')]
    T_JAN, T_SUP, T_BACK, T_POW, T_FAIL = Wd.at('January'), Wd.at("supporters"), Wd.at('put her back'), Wd.at('power'), Wd.at('failed')
    FC = ((PAL[0] + FIGHTS[0][0][0]) / 2 + 30, (PAL[1] + FIGHTS[0][0][1]) / 2 - 10)
    cam = Camera([(0, 960, 520, 1.0), (T_SUP - 0.2, (960 + FC[0]) / 2, (520 + FC[1]) / 2, 1.5), (T_SUP + 0.6, FC[0], FC[1], 2.9),
                  (S.dur, FC[0] + 6, FC[1] + 4, 3.05)], wobble=0.8)
    S.sound('block_tap_soft', T_SUP + 0.1, 0.35)

    def frame(t):
        tq = step12(t)
        mk = ''
        out = clamp((tq - T_FAIL - 0.05) / 0.35)              # "and they failed": the marks go grey, the reach pulls back
        # the palace
        po = clamp((tq - T_BACK) / 0.25)
        if po > 0:
            mk += f'<g opacity="{po:.3f}"><rect x="{PAL[0] - 7:.1f}" y="{PAL[1] - 7:.1f}" width="14" height="14" fill="{CREAM}" stroke="#0d0c09" stroke-width="2"/>' \
                  + tag(PAL[0] - 14, PAL[1] - 14, 'ʻIOLANI PALACE', 11, CREAM, 'end') + '</g>'
        for k, ((fx, fy), lab, (lx, ly), anc) in enumerate(FIGHTS):
            t0 = T_SUP + 0.1 + k * 0.32
            if t < t0:
                continue
            u = (tq - t0) / 0.3
            col = CO if out < 0.5 else '#7d766a'
            reach = ease_out(clamp((tq - T_BACK - k * 0.12) / 0.6), 2) * (1 - out)
            if reach > 0:
                q = (fx + (PAL[0] - fx) * 0.8 * reach, fy + (PAL[1] - fy) * 0.8 * reach)
                mk += f'<line x1="{fx:.1f}" y1="{fy:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{CO}" stroke-width="2.6" stroke-dasharray="6 5" stroke-linecap="round"/>'
            if 1 <= u < 3:
                r = 6 + (u - 1) * 9
                mk += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{r:.1f}" fill="none" stroke="{CO}" stroke-width="1.6" opacity="{1 - (u - 1) / 2:.3f}"/>'
            s = back_out(clamp(u), 1.6)
            mk += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{6.5 * s:.1f}" fill="{col}" stroke="#0d0c09" stroke-width="1.6"/>'
            lo = clamp((tq - t0 - 0.1) / 0.2)
            mk += f'<g opacity="{lo * (1 - 0.45 * out):.3f}">' + tag(fx + lx * 0.34, fy + ly * 0.34, lab, 11, CREAM, anc) + '</g>'
        ov = ''
        hp = (tq - T_JAN + 0.05) / 0.27
        if hp > 0:
            ov += highlight(120, 190, 'JANUARY 1895', 64, prog=hp)
        fo = clamp((tq - T_FAIL - 0.15) / 0.25)
        if fo > 0:
            ov += f'<g opacity="{fo:.3f}">' + text(124, 268, 'THE RISING IS PUT DOWN', 30, 'Plex', CREAM, 'start', extra='letter-spacing="3"') + '</g>'
        ov += credit('RELIEF: SRTM / USGS NED ELEVATION (MAPZEN TERRAIN TILES)')
        return {'t': {'CAM': cam.transform(t)}, 'h': {'mk': mk, 'ov': ov}}
    return S, frame, [(stem, a, b)], 'ch08_rising_1895.mp4'


# ================================================================ N8: Hawaii's Story, the title page (ch 8)
def title1898():
    stem = 'ch08_under_protest'
    W0 = Words(stem)
    a = W0.at('In 1898, she published') - 0.15
    b = W0.at('and she wrote') + 0.3
    Wd = Words(stem, t0=a)
    S = dstage('title1898', b - a)
    src = cached('hawaiis_story_title_toned.jpg', lambda p: _tone_print(ARC('ch08_hawaiis_story_title_page_1898.jpg'), p))
    href = S.img(src)
    PH = 1240
    PW = PH * 2497 / 3984
    PX, PY = 960 - PW / 2, 540 - PH / 2 + 40
    S.world.append('<g id="pg"></g>')
    S.over.append('<g id="ov"></g>')
    T_BOOK = Wd.at('a book')
    TITLE = (960, PY + PH * 0.27)
    cam = Camera([(0, 960, 560, 0.78), (T_BOOK, 960, 520, 0.84), (S.dur, TITLE[0], TITLE[1] + 40, 1.32)], wobble=0.8)
    S.sound('paper-handle-2', 0.05, 0.3)

    def frame(t):
        u = ease_out(clamp(t / 0.45), 2.2)
        dy = 700 * (1 - u)
        rot = -2.4 + 1.6 * u
        pg = page(href, PX, PY + dy, PW, PH, rot, shadow_op=0.55)
        return {'t': {'CAM': cam.transform(t)},
                'h': {'pg': pg, 'ov': credit("HAWAII'S STORY BY HAWAII'S QUEEN · LEE AND SHEPARD, BOSTON, 1898 · INTERNET ARCHIVE (LOC COPY)")}}
    return S, frame, [(stem, a, b)], 'ch08_title_1898.mp4'


PIECES = dict(q_ch04=q_ch04, q_ch09=q_ch09, planters=planters, rising=rising, title1898=title1898)

if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == 'still':
        S, frame, segs, out = PIECES[args[1]]()
        for p in stills(S, frame, [float(x) for x in args[2:]]):
            print(p)
        sys.exit()
    for n in args or list(PIECES):
        S, frame, segs, out = PIECES[n]()
        print('out', render(S, frame, segs, out), round(S.dur, 2), 's', 'from', round(segs[0][1], 3), flush=True)
