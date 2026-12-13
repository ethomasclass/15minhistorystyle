"""Ep 4 term cards (owner B, Dec 4, 2026): the series term card (Ep 2/3: the word on a tape strip, the pronunciation in
teal mono, a short plain definition, a small flat vignette) rebuilt on the Ep 4 raster desk (desk_kit4) so it sits on the
act's grid paper. Keyed to the sentence that defines the word (Words4); the definition stays at least 4 s
(read_time floor 4 for definitions).

  python -X utf8 terms_ep4.py                  every card -> renders/2d/term/term_<key>.mp4 (+ stills, contact)
  python -X utf8 terms_ep4.py coup corvee      those        --stills  quick stills

Cards whose word the narration never says (moral_diplomacy, corvee, gold_silver_roll's two names are said) are marked
in TERMS; the edit decides whether to use them.
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit4 import *          # noqa: F401,F403
import desk_ep4 as DE

DEF_FLOOR = 4.0
# key: (TERM, pronunciation or None, definition, chapter, first words, last words, vignette, note)
TERMS = {
    'protectorate': ('PROTECTORATE', 'pruh-TEK-tuh-rit', 'a country independent on paper that a stronger country protects '
                     'and partly controls', 3, "A country that's independent", 'called a protectorate.', 'protect', ''),
    'platt_amendment': ('PLATT AMENDMENT', None, "the American conditions Cuba had to put in its constitution (1901)", 3, 'The list is called', 'who proposed it.', 'lock', ''),
    'diplomacy': ('DIPLOMACY', 'dih-PLOH-muh-see', 'how countries deal with each other without fighting', 4, 'How countries deal',
                  'called diplomacy.', 'talk', ''),
    'big_stick': ('BIG STICK', None, 'be polite, and make sure they can see your power', 4, 'Translation: be polite',
                  'see the stick.', 'stick', 'slot is the Translation line after the TR quote (C\'s q_tr_stick); use one'),
    'gold_silver_roll': ('GOLD ROLL · SILVER ROLL', None, 'the canal\'s two payrolls: white Americans paid in gold dollars; '
                         'Black Caribbean workers paid less, in silver', 5, 'The canal had two payrolls', 'more crowded towns.',
                         'coins', ''),
    'monroe_doctrine': ('MONROE DOCTRINE', 'mun-ROH DOK-trin', 'Europe must start no new colonies in the Americas (1823)', 6,
                        'President James Monroe told', 'Monroe Doctrine.', 'line', ''),
    'roosevelt_corollary': ('ROOSEVELT COROLLARY', 'KOR-uh-lair-ee', "if a nearby country can't keep order or pay its debts, "
                            "the U.S. steps in (1904)", 6, 'A rule that follows', 'the Roosevelt Corollary.',
                            'clip', 'A draws COROLLARY inside ex_corollary (#44); this is the full-frame option'),
    'dollar_diplomacy': ('DOLLAR DIPLOMACY', None, 'American bank loans instead of warships, to make nearby governments steady',
                         7, 'Taft told Congress', 'Dollar Diplomacy.', 'dollars', ''),
    'moral_diplomacy': ('MORAL DIPLOMACY', None, "Wilson's promise: stand for democracy and human rights, and persuade "
                        "instead of push", 8, 'Woodrow Wilson became', 'them around.', 'scale',
                        'the narration never says "moral diplomacy" (it is the textbook name): Ellis to decide'),
    'coup': ('COUP', 'KOO', 'taking power by force', 8, 'took power by force', 'president was murdered.', 'arrow', ''),
    'intervention': ('INTERVENTION', 'in-ter-VEN-shun', "stepping into another country's affairs, usually with force", 8,
                     'Stepping into another', 'called intervention.', 'arrow', ''),
    'corvee': ('CORVÉE', 'kor-VAY', 'forced, unpaid labor: Haitian farmers made to build roads for the occupation', 11,
               'The occupation had been forcing', 'without pay,', 'pick', 'the narration describes it but never says "corvée"'),
    'racketeer': ('RACKETEER', 'rak-uh-TEER', 'a gangster who makes people pay for protection', 12, 'A racketeer is',
                  'for protection.', 'coins', ''),
}


def vignette(kind, size=420):
    """a small flat vignette (RGBA), channel colours, no faces"""
    S = size * 2
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    T, C, K, O = TEAL_RGB + (255,), CORAL_RGB + (255,), (36, 30, 26, 255), ORANGE_RGB + (255,)
    if kind == 'protect':
        d.rectangle([S * .38, S * .5, S * .62, S * .74], fill=C)
        d.arc([S * .12, S * .12, S * .88, S * .88], 200, 340, fill=T, width=int(S * .07))
    elif kind == 'lock':
        return DE.icon('treaty_lock', size, CORAL_RGB)
    elif kind == 'talk':
        d.rounded_rectangle([S * .06, S * .2, S * .54, S * .52], radius=S * .06, fill=T)
        d.polygon([(S * .16, S * .52), (S * .26, S * .52), (S * .12, S * .64)], fill=T)
        d.rounded_rectangle([S * .46, S * .44, S * .94, S * .76], radius=S * .06, fill=C)
        d.polygon([(S * .84, S * .76), (S * .74, S * .76), (S * .88, S * .88)], fill=C)
    elif kind == 'stick':
        d.line([(S * .2, S * .85), (S * .78, S * .12)], fill=(150, 100, 50, 255), width=int(S * .08))
        d.ellipse([S * .7, S * .06, S * .86, S * .2], fill=(130, 86, 40, 255))
    elif kind == 'coins':
        g = DE.coin_stack(7, int(S * .34), seed=1)
        s_ = DE.coin_stack(11, int(S * .34), seed=2).astype(np.float32)
        s_[..., :3] = s_[..., :3].mean(-1, keepdims=True) * np.array([0.95, 0.97, 1.02]) + 30
        im.alpha_composite(Image.fromarray(g), (int(S * .08), int(S * .9 - g.shape[0])))
        im.alpha_composite(Image.fromarray(np.clip(s_, 0, 255).astype(np.uint8)), (int(S * .55), int(S * .9 - s_.shape[0])))
    elif kind == 'line':
        d.rectangle([S * .48, S * .08, S * .52, S * .92], fill=T)
        d.polygon([(S * .62, S * .5), (S * .9, S * .38), (S * .9, S * .62)], fill=K)
    elif kind == 'clip':
        d.rectangle([S * .14, S * .2, S * .7, S * .9], fill=(240, 232, 214, 255), outline=K, width=6)
        d.rectangle([S * .44, S * .1, S * .9, S * .46], fill=C)
        d.line([(S * .5, S * .06), (S * .5, S * .3)], fill=K, width=10)
    elif kind == 'dollars':
        g = DE.coin_stack(12, int(S * .4), seed=3)
        im.alpha_composite(Image.fromarray(g), (int(S * .3), int(S * .92 - g.shape[0])))
        d.text((S * .5, S * .12), '$', font=font('Abril', int(S * .3)), fill=T, anchor='ma')
    elif kind == 'scale':
        d.rectangle([S * .48, S * .2, S * .52, S * .86], fill=K)
        d.rectangle([S * .3, S * .84, S * .7, S * .9], fill=K)
        d.line([(S * .14, S * .3), (S * .86, S * .3)], fill=K, width=12)
        for x, c in ((.22, T), (.78, C)):
            d.pieslice([S * (x - .14), S * .32, S * (x + .14), S * .6], 0, 180, fill=c)
    elif kind == 'arrow':
        d.ellipse([S * .5, S * .3, S * .92, S * .72], fill=C)
        d.rectangle([S * .06, S * .46, S * .5, S * .56], fill=T)
        d.polygon([(S * .44, S * .36), (S * .64, S * .51), (S * .44, S * .66)], fill=T)
    elif kind == 'pick':
        d.line([(S * .3, S * .88), (S * .62, S * .2)], fill=(150, 100, 50, 255), width=int(S * .06))
        d.arc([S * .3, S * .06, S * .94, S * .5], 200, 340, fill=K, width=int(S * .07))
    return np.asarray(im.resize((size, size), Image.LANCZOS))


def term_scene(key):
    term, pron, defin, ch, first, last, vig, note = TERMS[key]
    ground(CH_GROUND[ch])
    stem, a, b = slot4(f'ch{ch:02d}', first, last)
    sc = Scene(f'term_{key}', stem, a, b)
    cw, chh = 2000, 1150
    P = Pad(cw, chh, seed=hash(key) % 97, tint=(244, 238, 224), paper_mix=0.5)
    card = P.card(curl=0.25, damage=0.35)
    it = sc.add(card, at=(2200, 1300), rot=-1, t=-0.6)
    # the word on the tape strip (orange on the card: the card is cream on every ground)
    tsize = 96 if len(term) < 14 else 80 if len(term) < 20 else 66
    tp = sc.add(tape_card(term, tsize, seed=7, fill=ORANGE), at=(2200, 1180), rot=-2, t=-0.5, fall=0.25)   # Dec 12: the word is up at frame 0 (the card sat blank 0.6 s)
    t_def = 0.1
    if pron:
        it.decal(text_img(f'/ {pron} /', 46, 'Plex', INK_TEAL), (0, 30), t=0.15, write=0.4)
    lines, cur = [], ''
    f = font('Inter8', 64)
    for w in defin.split():
        tr = (cur + ' ' + w).strip()
        if cur and f.getlength(tr) > cw - 260:
            lines.append(cur)
            cur = w
        else:
            cur = tr
    lines.append(cur)
    dimg = text_img('', 64, 'Inter8', (36, 30, 26), lines=lines, align='center', lh=1.2)
    it.decal(dimg, (0, 170 + 38 * (len(lines) - 1)), t=t_def + 0.1, write=0.55)
    vc = rgba_card(vignette(vig, 380), seed=3)
    sc.add(vc, at=(2200, 900), t=-0.4, fall=0.3)
    sc.dur = max(sc.dur, t_def + 0.65 + read_time(defin, DEF_FLOOR))
    sc.cam([(0, 2200, 1320, 2650), (sc.dur, 2200, 1320, 2500)])
    sc.push = 0.02
    return sc, [0.6, t_def + 1.3, sc.dur - 0.1], ['word', 'definition written', 'end']


PIECES = {f'term_{k}': (lambda k=k: term_scene(k)) for k in TERMS}

if __name__ == '__main__':
    args = [a if a.startswith('term_') else 'term_' + a for a in sys.argv[1:] if not a.startswith('--')]
    sys.argv = [sys.argv[0]] + args + [a for a in sys.argv[1:] if a.startswith('--')]
    main(PIECES, kind_of=lambda n: 'term')
