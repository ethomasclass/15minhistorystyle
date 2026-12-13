"""Ep 4 document cards (owner B, Dec 4, 2026): historical documents redrawn as flat vector cards that look like the real
page (memory: documents-as-vector-cards; never a scan). Real layout, real wording for every line that can be read, key
lines lit in coral on the narration's words.

Each builder returns (card, spots): a desk_kit Card and {key: (x, y, w, h)} in card px (top-left origin) for the lines
a piece lights, rings or stamps. lit(item_or_card, spots, key, t) presses a coral highlighter over that line at t.

  python -X utf8 docs_ep4.py            every card as an RGBA PNG (renders/2d/docs/cards/) + one still each on its
                                        ground (renders/2d/docs/) + docs_contact.jpg
  python -X utf8 docs_ep4.py platt      just those

Sources for the wording (research/sources/): Platt Amendment (ep4_platt_nara.txt, 31 Stat. 897), the Teller Amendment
(Joint Resolution of April 20, 1898), the Hay-Bunau-Varilla Treaty last page (the 1913 book plate in img/archival, typed
page redrawn), Monroe's message of Dec 2, 1823, Roosevelt's message of Dec 6, 1904 (ep4_tr_1904_annual_message.txt),
the Haitian-American treaty of Sept 16, 1915, Péralte's 1919 letter (ep4_peralte_letter_whobuiltamerica.txt), the
Fourteen Points (ep4_fourteen_points.txt), the Panama Canal Treaty of 1977 (Art. II). Lines that rest on a summary, not a
page in hand, are marked VERIFY below and kept to what the script says.
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit4 import *          # noqa: F401,F403
from desk_kit4 import _noise
import desk_kit as _dk
_dk.FONTS.setdefault('FellIt', 'IMFellEnglishItalic.ttf')      # signatures: a period italic, not the casual pen

INKP = (34, 30, 26)              # printer's ink
TYPE = (38, 36, 40)              # typewriter ribbon
NAVY = (30, 34, 70)              # signature ink
CO = INK_CORAL


class Doc(Pad):
    """a Pad that remembers where marked lines sit (spots)"""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.spots = {}

    def mark(self, key, x, y, w, h):
        self.spots[key] = (x, y, w, h)

    def para(self, key, xy, s, size, width, family='Old', rgb=INKP, lh=1.32, align='justify', indent=0):
        y1 = self.wrap(xy, s, size, width, family, rgb, lh=lh, align=align, indent=indent)
        if key:
            self.mark(key, xy[0] - 6, xy[1] - size * 0.12, width + 12, y1 - xy[1])
        return y1


def lit(target, spots, key, t, write=0.45, color=CORAL_RGB, op=0.5, seed=2, pad=(0, 0)):
    """a highlighter stroke over a marked spot, swept on left to right at t. target: an Item or a Card"""
    card = getattr(target, 'card', target)
    x, y, w, h = spots[key]
    w, h = int(w + pad[0]), int(h + pad[1])
    img = highlighter(w, h, color, seed=seed, op=op)
    card.decal(img, (x + w / 2 - card.w / 2, y + h / 2 - card.h / 2), t, write=write, blend='paint')
    return target


def ring(target, spots, key, t, color=INK_CORAL, write=0.6, lw=9, grow=1.12, seed=2):
    card = getattr(target, 'card', target)
    x, y, w, h = spots[key]
    img = hand_ring(int(w * grow), int(h * grow * 1.3), color, lw=lw, seed=seed)
    card.decal(img, (x + w / 2 - card.w / 2, y + h / 2 - card.h / 2), t, write=write, sweep='angle', blend='paint')
    return target


def stamp_on(target, img, xy, t):
    """ink stamp pressed into a card at card px (x, y) from its top-left"""
    card = getattr(target, 'card', target)
    card.decal(img, (xy[0] - card.w / 2, xy[1] - card.h / 2), t, press=0.1)
    return target


def greek(P, x, y, w, n, size, lh=1.32, seed=1, rgb=INKP, last=0.6):
    """n lines of indistinct body type (rules of small grey dashes): used only where the wording is not in hand"""
    rng = np.random.default_rng(seed)
    for i in range(n):
        xx = x
        lw = w if i < n - 1 else w * last
        while xx < x + lw - 20:
            seg = rng.uniform(size * 0.8, size * 3.2)
            seg = min(seg, x + lw - xx)
            P.rect((xx, y + i * size * lh + size * 0.42, xx + seg, y + i * size * lh + size * 0.58), (178, 168, 150))
            xx += seg + size * 0.33
    return y + n * size * lh


# ================================================================ the cards
def teller_card(w=1500, seed=11):
    """Teller Amendment: the fourth clause of the Joint Resolution of April 20, 1898 (30 Stat. 738), set like the
    Statutes at Large page (running head, marginal note, the clause in full)"""
    P = Doc(w, int(w * 0.62), tex='tex_newsprint.jpg', seed=seed, tint=(236, 228, 206), paper_mix=0.5)
    P.text((70, 60), 'FIFTY-FIFTH CONGRESS.  SESS. II.  RES. 24.  1898.', 30, 'Old', INKP)
    P.text((w - 70, 60), '738', 30, 'Old', INKP, anchor='ra')
    P.line([(70, 104), (w - 70, 104)], INKP, 2)
    P.text((70, 140), 'JOINT RESOLUTION', 44, 'FellSC', INKP)
    P.text((70, 196), 'For the recognition of the independence of the people of Cuba. April 20, 1898.', 32, 'Fell', INKP)
    P.text((w - 70, 260), 'Disclaimer of', 26, 'Fell', INKP, anchor='ra')
    P.text((w - 70, 292), 'sovereignty.', 26, 'Fell', INKP, anchor='ra')
    y = P.para(None, (70, 270), 'Fourth. That the United States hereby disclaims any disposition or intention to exercise '
               'sovereignty, jurisdiction, or control over said island except for the pacification thereof, and asserts its '
               'determination, when that is accomplished,', 40, w - 380, indent=50)
    P.para('leave', (70, y), 'to leave the government and control of the island to its people.', 40, w - 380, align='left')
    P.text((70, P.h - 90), 'Approved, April 20, 1898.', 32, 'Fell', INKP)
    tabs = P.card(curl=0.3, damage=0.4)
    return tabs, P.spots


def platt_card(w=1650, seed=12):
    """the Platt Amendment as it stands in the Army Appropriation Act, March 2, 1901 (31 Stat. 897): the running head,
    the marginal notes, the proviso that quotes Teller's promise, articles I, III and VII in full (the three the script
    lights), II and IV-VI shown as their opening words, VIII"""
    h = int(w * 1.32)
    P = Doc(w, h, tex='tex_newsprint.jpg', seed=seed, tint=(238, 230, 208), paper_mix=0.5)
    L, R = 80, w - 330                       # body column; marginal notes to the right
    P.text((L, 64), 'FIFTY-SIXTH CONGRESS.  SESS. II.  CH. 803.  1901.', 30, 'Old', INKP)
    P.text((w - 80, 64), '897', 30, 'Old', INKP, anchor='ra')
    P.line([(L, 106), (w - 80, 106)], INKP, 2)
    mx = w - 290
    for i, s in enumerate(['Cuba.', 'Relations with,', 'to be defined.']):
        P.text((mx, 150 + i * 32), s, 26, 'Fell', INKP)
    y = P.para('proviso', (L, 140), 'Provided further, That in fulfillment of the declaration contained in the joint resolution '
               'approved April twentieth, eighteen hundred and ninety-eight, entitled "For the recognition of the independence '
               'of the people of Cuba," the President is hereby authorized to "leave the government and control of the island '
               'of Cuba to its people" so soon as a government shall have been established in said island under a constitution '
               'which, as a part thereof or in an ordinance appended thereto, shall define the future relations of the United '
               'States with Cuba, substantially as follows:', 31, R - L, indent=40)
    P.mark('teller_q', L, 140 + 31 * 1.32 * 3 - 4, R - L, 31 * 1.32 * 2)
    y += 14
    P.text((mx, y + 4), 'Treaties.', 26, 'Fell', INKP)
    y = P.para('I', (L, y), '"I. That the government of Cuba shall never enter into any treaty or other compact with any '
               'foreign power or powers which will impair or tend to impair the independence of Cuba, nor in any manner '
               'authorize or permit any foreign power or powers to obtain by colonization or for military or naval purposes or '
               'otherwise, lodgement in or control over any portion of said island."', 31, R - L, indent=40)
    y += 10
    P.text((mx, y + 4), 'Debt.', 26, 'Fell', INKP)
    y = P.para(None, (L, y), '"II. That said government shall not assume or contract any public debt, ..."', 31, R - L,
               indent=40, align='left')
    y += 10
    P.text((mx, y + 4), 'Right to', 26, 'Fell', INKP)
    P.text((mx, y + 36), 'intervene.', 26, 'Fell', INKP)
    y = P.para('III', (L, y), '"III. That the government of Cuba consents that the United States may exercise the right to '
               'intervene for the preservation of Cuban independence, the maintenance of a government adequate for the '
               'protection of life, property, and individual liberty, and for discharging the obligations with respect to '
               'Cuba imposed by the treaty of Paris on the United States, now to be assumed and undertaken by the government '
               'of Cuba."', 31, R - L, indent=40)
    y += 10
    for s in ('"IV. That all Acts of the United States in Cuba during its military occupancy thereof are ratified and '
              'validated, ..."', '"V. That the government of Cuba will execute, and as far as necessary extend, the plans '
              'already devised ... for the sanitation of the cities of the island, ..."',
              '"VI. That the Isle of Pines shall be omitted from the proposed constitutional boundaries of Cuba, ..."'):
        y = P.para(None, (L, y), s, 31, R - L, indent=40, align='left') + 10
    P.text((mx, y + 4), 'Naval', 26, 'Fell', INKP)
    P.text((mx, y + 36), 'stations.', 26, 'Fell', INKP)
    y = P.para('VII', (L, y), '"VII. That to enable the United States to maintain the independence of Cuba, and to protect '
               'the people thereof, as well as for its own defense, the government of Cuba will sell or lease to the United '
               'States lands necessary for coaling or naval stations at certain specified points to be agreed upon with the '
               'President of the United States."', 31, R - L, indent=40)
    y += 10
    P.para(None, (L, y), '"VIII. That by way of further assurance the government of Cuba will embody the foregoing '
           'provisions in a permanent treaty with the United States."', 31, R - L, indent=40, align='left')
    P.text((L, h - 70), 'Approved, March 2, 1901.', 30, 'Fell', INKP)
    return P.card(curl=0.3, damage=0.45), P.spots


def hay_herran_card(w=1300, seed=13):
    """the Hay-Herrán Treaty (signed Washington, Jan 22, 1903): title page set as the printed convention; the stamp is
    added by the piece (REJECTED, AUG 1903)"""
    h = int(w * 1.15)
    P = Doc(w, h, tex='tex_newsprint.jpg', seed=seed, tint=(236, 228, 206), paper_mix=0.5)
    P.text((w / 2, 110), 'CONVENTION', 64, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 200), 'BETWEEN', 34, 'Old', INKP, anchor='ma')
    P.text((w / 2, 250), 'THE UNITED STATES OF AMERICA', 46, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 316), 'AND', 34, 'Old', INKP, anchor='ma')
    P.text((w / 2, 366), 'THE REPUBLIC OF COLOMBIA', 46, 'FellSC', INKP, anchor='ma')
    P.line([(w / 2 - 150, 450), (w / 2 + 150, 450)], INKP, 2)
    P.para(None, (140, 490), 'For the construction of a ship canal to connect the waters of the Atlantic and Pacific '
           'Oceans.', 38, w - 280, family='Fell', align='center')
    P.text((w / 2, 700), 'Signed at Washington, January 22, 1903.', 36, 'Fell', INKP, anchor='ma')
    P.text((w / 2, 780), 'JOHN HAY.          TOMÁS HERRÁN.', 34, 'Old', INKP, anchor='ma')
    P.mark('stamp', w * 0.2, h * 0.68, w * 0.6, h * 0.25)
    return P.card(curl=0.3, damage=0.45), P.spots


def hbv_card(w=1300, seed=14):
    """the Hay-Bunau-Varilla Treaty, its last page (the typed page in the 1913 book plate, redrawn): Article XXVI, the
    two signatures (Bunau-Varilla above, Hay below) and the ribbon"""
    h = int(w * 1.42)
    P = Doc(w, h, tex='tex_card_stock.jpg', seed=seed, tint=(242, 238, 228), paper_mix=0.55)
    L, Wd = 150, w - 270
    P.text((w / 2, 130), 'ARTICLE XXVI.', 40, 'Elite', TYPE, anchor='ma')
    P.line([(w / 2 - 150, 178), (w / 2 + 150, 178)], TYPE, 2)
    y = P.para(None, (L, 230), 'This convention when signed by the Plenipotentiaries of the Contracting Parties shall be '
               'ratified by the respective Governments and the ratifications shall be exchanged at Washington at the '
               'earliest date possible.', 37, Wd, family='Elite', rgb=TYPE, lh=1.75, indent=60, align='left')
    y = P.para(None, (L, y + 20), 'IN FAITH WHEREOF the respective Plenipotentiaries have signed the present convention in '
               'duplicate and have hereunto affixed their respective seals.', 37, Wd, family='Elite', rgb=TYPE, lh=1.75,
               indent=60, align='left')
    y0 = y + 20
    P.text((L + 60, y0), 'DONE at the City of Washington the 18th day', 37, 'Elite', TYPE)
    P.text((L, y0 + 37 * 1.75), 'of November in the year of our Lord nineteen hundred', 37, 'Elite', TYPE)
    P.text((L, y0 + 2 * 37 * 1.75), 'and three.', 37, 'Elite', TYPE)
    P.mark('done', L - 6, y0 - 6, Wd + 12, 37 * 1.75 * 2 + 14)
    P.line([(L + 220, y0 + 2 * 37 * 1.75 + 30), (L + Wd, y0 + 2 * 37 * 1.75 + 30)], TYPE, 2)
    ys = y0 + 3 * 37 * 1.75 + 70
    P.text((L + 240, ys), 'P. Bunau Varilla', 104, 'FellIt', NAVY)
    P.line([(L + 230, ys + 128), (L + 900, ys + 118)], NAVY, 3)
    P.mark('bv', L + 220, ys - 10, 720, 150)
    P.text((L + 150, ys + 175), 'John Hay', 150, 'FellIt', NAVY)
    P.signature(L + 150, ys + 300, 520, seed=5, rgb=NAVY, lw=3.0)
    P.mark('hay', L + 130, ys + 160, 600, 200)
    for k, yy in (('bv', ys + 30), ('hay', ys + 210)):          # the two wax seals, flat coral-red rounds
        P.ellipse((L + Wd - 120, yy, L + Wd - 20, yy + 100), (170, 40, 40))
    card = P.card(curl=0.3, damage=0.4)
    # the ribbon through the page (as in the photograph), a flat dark band
    rib = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(rib)
    d.line([(w * 0.52, 0), (w * 0.86, h * 0.72)], fill=255, width=int(w * 0.035))
    d.line([(w * 0.58, 0), (w * 0.95, h * 0.66)], fill=255, width=int(w * 0.03))
    a = np.asarray(rib.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255 * 0.92
    card.rgb = card.rgb * (1 - a[..., None]) + np.array([60, 28, 30], np.float32) * a[..., None]
    card._cache = (None, None)
    return card, P.spots


def monroe_card(w=1400, seed=15):
    """the Monroe Doctrine: the line from Monroe's annual message, Dec 2, 1823, set as the printed message"""
    h = int(w * 0.72)
    P = Doc(w, h, tex='tex_newsprint.jpg', seed=seed, tint=(236, 228, 206), paper_mix=0.5)
    P.text((w / 2, 70), 'MESSAGE', 54, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 140), 'OF THE PRESIDENT OF THE UNITED STATES · DECEMBER 2, 1823', 30, 'Old', INKP, anchor='ma')
    P.line([(100, 196), (w - 100, 196)], INKP, 2)
    y = greek(P, 110, 230, w - 220, 2, 34, seed=3)
    y = P.para('line', (110, y + 6), '... the American continents, by the free and independent condition which they have '
               'assumed and maintain, are henceforth not to be considered as subjects for future colonization by any European '
               'powers.', 40, w - 220, indent=0)
    greek(P, 110, y + 6, w - 220, 2, 34, seed=4)
    P.text((w - 110, h - 80), 'JAMES MONROE.', 34, 'FellSC', INKP, anchor='ra')
    return P.card(curl=0.3, damage=0.4), P.spots


def corollary_clip(w=980, seed=16):
    """the small card clipped onto the Monroe card: + ROOSEVELT COROLLARY, 1904 and the line from the Dec 6, 1904
    message"""
    h = int(w * 0.46)
    P = Doc(w, h, tex='tex_card_stock.jpg', seed=seed, tint=(250, 246, 236), paper_mix=0.5)
    P.text((50, 40), '+ ROOSEVELT COROLLARY, 1904', 56, 'Abril', INKP)
    P.para('police', (50, 140), '"... to the exercise of an international police power."', 40, w - 100, family='Old',
           align='left')
    P.text((50, h - 60), 'ANNUAL MESSAGE TO CONGRESS, DEC. 6, 1904', 26, 'Plex', INKP)
    return P.card(curl=0.2, damage=0.3), P.spots


def customs_card(w=1300, seed=17):
    """DOMINICAN CUSTOMS · COLLECTED BY A U.S. RECEIVER, APRIL 1905: a customs-house receipt form, set in period type
    (the modus vivendi of March 31, 1905, in force April 1: FACTS item 14). The form is drawn for this video."""
    h = int(w * 0.62)
    P = Doc(w, h, tex='tex_card_stock.jpg', seed=seed, tint=(238, 232, 214), paper_mix=0.5)
    P.rect((40, 40, w - 40, h - 40), INKP, width=3, fill=False)
    P.text((w / 2, 80), 'REPÚBLICA DOMINICANA', 40, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 140), 'ADUANA · CUSTOMS HOUSE', 50, 'Old', INKP, anchor='ma')
    P.line([(80, 214), (w - 80, 214)], INKP, 2)
    P.text((90, 250), 'DUTIES COLLECTED BY', 34, 'Plex', INKP)
    P.text((90, 300), 'THE GENERAL RECEIVER', 58, 'Abril', INKP)
    P.text((90, 380), 'APPOINTED BY THE PRESIDENT OF THE UNITED STATES', 30, 'Plex', INKP)
    P.mark('receiver', 80, 290, w - 160, 140)
    P.text((90, h - 120), 'IN FORCE APRIL 1, 1905', 34, 'Plex', INKP)
    return P.card(curl=0.3, damage=0.4), P.spots


def loan_card(w=1250, seed=18):
    """the Nicaraguan loan contract (1911, Brown Brothers & Co. and J. & W. Seligman & Co., New York): a contract cover
    set for this video. VERIFY (FACTS item 16): the specifics are not checked against FRUS; the card names only the
    bankers, the country and the year."""
    h = int(w * 0.78)
    P = Doc(w, h, tex='tex_card_stock.jpg', seed=seed, tint=(240, 234, 218), paper_mix=0.5)
    P.text((w / 2, 80), 'LOAN CONTRACT', 70, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 180), 'between', 34, 'Fell', INKP, anchor='ma')
    P.text((w / 2, 230), 'THE REPUBLIC OF NICARAGUA', 48, 'Old', INKP, anchor='ma')
    P.text((w / 2, 300), 'and', 34, 'Fell', INKP, anchor='ma')
    P.text((w / 2, 350), 'BROWN BROTHERS & CO.', 52, 'Old', INKP, anchor='ma')
    P.text((w / 2, 420), 'J. & W. SELIGMAN & CO.', 44, 'Old', INKP, anchor='ma')
    P.mark('bankers', 140, 340, w - 280, 130)
    P.text((w / 2, 500), 'NEW YORK · 1911', 34, 'Plex', INKP, anchor='ma')
    P.mark('stamp', w * 0.15, h * 0.7, w * 0.7, h * 0.24)
    return P.card(curl=0.3, damage=0.4), P.spots


def haiti_treaty_card(w=1450, seed=19):
    """the Haitian-American treaty, signed at Port-au-Prince, Sept 16, 1915: title block, then the three things the
    script lights (customs: a General Receiver, Art. II; finances: a Financial Adviser, Art. II; a constabulary
    'organized and officered by Americans', Art. X), set as short article summaries in the printed treaty's style.
    VERIFY: article wording paraphrased to the script's three points, not quoted."""
    h = int(w * 1.0)
    P = Doc(w, h, tex='tex_newsprint.jpg', seed=seed, tint=(236, 228, 206), paper_mix=0.5)
    P.text((w / 2, 70), 'TREATY', 66, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 160), 'BETWEEN THE UNITED STATES AND HAITI', 40, 'Old', INKP, anchor='ma')
    P.text((w / 2, 220), 'Finances, economic development and tranquillity of Haiti.', 32, 'Fell', INKP, anchor='ma')
    P.text((w / 2, 266), 'Signed at Port-au-Prince, September 16, 1915.', 32, 'Fell', INKP, anchor='ma')
    P.line([(120, 324), (w - 120, 324)], INKP, 2)
    rows = [('customs', 'ARTICLE II.', 'A General Receiver, nominated by the President of the United States, shall collect '
             'all customs duties.'),
            ('finances', 'ARTICLE II.', 'A Financial Adviser, nominated by the President of the United States, shall advise '
             'on the finances of the Republic.'),
            ('police', 'ARTICLE X.', 'An efficient constabulary, urban and rural, organized and officered by Americans.')]
    y = 360
    for k, art, s in rows:
        P.text((120, y), art, 32, 'FellSC', INKP)
        y2 = P.para(k, (120, y + 46), s, 38, w - 240, align='left')
        y = y2 + 30
    greek(P, 120, y, w - 240, 3, 30, seed=5)
    return P.card(curl=0.3, damage=0.45), P.spots


def constitution_card(w=1400, seed=20):
    """the 1917 draft constitution for Haiti, drafted in the U.S. State Department (CRS 94-459): a French title block and
    the land clause lit. The clause is set in English as the script states it (FOREIGNERS MAY OWN LAND) under the French
    article head; VERIFY the French wording (1918 constitution, art. 5) before quoting it."""
    h = int(w * 0.95)
    P = Doc(w, h, tex='tex_newsprint.jpg', seed=seed, tint=(236, 228, 206), paper_mix=0.5)
    P.text((w / 2, 70), 'RÉPUBLIQUE D\'HAÏTI', 40, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 140), 'PROJET DE CONSTITUTION', 64, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 230), '1917', 40, 'Old', INKP, anchor='ma')
    P.line([(120, 296), (w - 120, 296)], INKP, 2)
    y = greek(P, 120, 330, w - 240, 4, 30, seed=7)
    P.text((120, y + 10), 'ARTICLE 5.', 34, 'FellSC', INKP)
    y2 = P.para('land', (120, y + 62), 'FOREIGNERS MAY OWN LAND', 66, w - 240, family='Abril', align='left')
    greek(P, 120, y2 + 30, w - 240, 4, 30, seed=8)
    P.mark('stamp', w * 0.45, h * 0.72, w * 0.5, h * 0.22)
    return P.card(curl=0.3, damage=0.45), P.spots


def decree_card(w=1200, seed=21):
    """the dissolution decree of June 19, 1917, signed by President Dartiguenave. The text of the decree is NOT in hand:
    the card carries only what is sure (the republic's heading, DÉCRET, the date, the signature) and leaves the body as
    indistinct type. VERIFY: replace the body with the real text if the decree is found (Le Moniteur, June 1917)."""
    h = int(w * 1.3)
    P = Doc(w, h, tex='tex_card_stock.jpg', seed=seed, tint=(242, 236, 220), paper_mix=0.5)
    P.text((w / 2, 70), 'LIBERTÉ          ÉGALITÉ          FRATERNITÉ', 28, 'Old', INKP, anchor='ma')
    P.text((w / 2, 120), 'RÉPUBLIQUE D\'HAÏTI', 46, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 230), 'DÉCRET', 96, 'FellSC', INKP, anchor='ma')
    P.line([(w / 2 - 160, 360), (w / 2 + 160, 360)], INKP, 2)
    y = greek(P, 110, 410, w - 220, 12, 30, seed=9)
    P.text((110, y + 30), 'Port-au-Prince, le 19 juin 1917.', 36, 'Fell', INKP)
    P.mark('date', 100, y + 20, 560, 56)
    P.text((w - 140, y + 140), 'Dartiguenave', 104, 'FellIt', NAVY, anchor='ra')
    P.mark('sig', w - 640, y + 120, 520, 140)
    return P.card(curl=0.3, damage=0.4), P.spots


PERALTE_FR = [
    ('salut', 'Monsieur le Ministre,'),
    (None, 'Contrairement aux principes généralement admis par les nations civilisées et aux règles du droit international, '
           'le Gouvernement américain, profitant de la grande guerre européenne, est intervenu dans les affaires de la petite '
           'république d\'Haïti, en lui imposant une Convention dont une occupation militaire devait assurer la ratification '
           'par les Chambres haïtiennes.'),
    (None, 'Malgré les atteintes portées à notre autonomie et à notre dignité de peuple libre et indépendant, nous étions '
           'disposés à accepter cette Convention ...'),
    ('cruels', 'Cruels et injustes, les Yankees ont depuis quatre ans promené la ruine et la désolation sur notre territoire.'),
    ('liberation', 'Aujourd\'hui où, à la conférence de la Paix, des nations civilisées ont juré à la face du monde entier de '
                   'respecter les droits et la souveraineté des petits peuples, nous réclamons la libération de notre territoire '
                   'et les avantages reconnus par le droit international aux Etats libres et indépendants.'),
    ('wilson', 'Nous sommes disposés à tous les sacrifices pour libérer le territoire haïtien et faire respecter les principes '
               'affirmés par le Président Wilson lui-même concernant les droits et la souveraineté des petits peuples.'),
]


def peralte_letter_card(w=1500, seed=22):
    """Péralte's 1919 letter to the French minister in Haiti, in French as written (from the National Archives text via
    Who Built America?), laid out as a handwritten-era letter set in type: heading, salutation, the paragraphs the voice
    reads (others shortened with ...), the signature "M. Peralte", "Suivent plus de 100 signatures"."""
    h = int(w * 1.38)
    P = Doc(w, h, tex='tex_card_stock.jpg', seed=seed, tint=(240, 232, 214), paper_mix=0.55)
    L, Wd = 110, w - 220
    P.text((L, 80), 'Charlemagne Masséna Péralte', 40, 'Fell', INKP)
    P.text((L, 130), 'Chef suprême de la Révolution en Haïti', 34, 'Fell', INKP)
    P.text((w - L, 200), 'au Ministre Français Résidant en Haïti,', 32, 'Fell', INKP, anchor='ra')
    P.text((w - L, 244), 'Port-au-Prince', 32, 'Fell', INKP, anchor='ra')
    y = 320
    for k, s in PERALTE_FR:
        if k == 'salut':
            P.text((L, y), s, 38, 'Fell', INKP)
            y += 80
            continue
        y = P.para(k, (L, y), s, 35, Wd, family='Fell', indent=50, lh=1.34) + 22
    P.text((L, y + 10), 'Veuillez agréer, Messieurs, nos salutations distinguées.', 34, 'Fell', INKP)
    P.text((w - L, y + 80), 'Le Chef Suprême de la Révolution', 32, 'Fell', INKP, anchor='ra')
    P.text((w - L, y + 130), 'M. Peralte', 110, 'FellIt', NAVY, anchor='ra')
    P.mark('sig', w - L - 460, y + 120, 470, 130)
    P.text((L, h - 90), 'Suivent plus de 100 signatures.', 32, 'Fell', INKP)
    P.mark('followers', L - 6, h - 100, 560, 52)
    return P.card(curl=0.3, damage=0.4), P.spots


def fourteen_points_card(w=1450, seed=23):
    """Wilson's Fourteen Points (address to Congress, Jan 8, 1918), set as the printed address: heading, points I-IV and
    VI shortened, Point V in full (the one the script lights)"""
    h = int(w * 1.12)
    P = Doc(w, h, tex='tex_newsprint.jpg', seed=seed, tint=(236, 228, 206), paper_mix=0.5)
    P.text((w / 2, 70), 'ADDRESS OF THE PRESIDENT', 46, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 140), 'DELIVERED AT A JOINT SESSION OF THE TWO HOUSES OF CONGRESS', 28, 'Old', INKP, anchor='ma')
    P.text((w / 2, 184), 'JANUARY 8, 1918', 30, 'Old', INKP, anchor='ma')
    P.line([(110, 236), (w - 110, 236)], INKP, 2)
    y = 270
    for s in ('I. Open covenants of peace, openly arrived at, ...', 'II. Absolute freedom of navigation upon the seas, ...',
              'III. The removal, so far as possible, of all economic barriers ...',
              'IV. Adequate guarantees given and taken that national armaments will be reduced ...'):
        y = P.para(None, (110, y), s, 33, w - 220, align='left') + 12
    y = P.para('V', (110, y + 6), 'V. A free, open-minded, and absolutely impartial adjustment of all colonial claims, based '
               'upon a strict observance of the principle that in determining all such questions of sovereignty the interests '
               'of the populations concerned must have equal weight with the equitable claims of the government whose title is '
               'to be determined.', 40, w - 220, indent=0) + 16
    P.para(None, (110, y), 'VI. The evacuation of all Russian territory ...', 33, w - 220, align='left')
    return P.card(curl=0.3, damage=0.45), P.spots


def canal_treaty_card(w=1300, seed=24):
    """the Panama Canal Treaty, signed Sept 7, 1977 (Torrijos-Carter): title and Art. II.2, the noon of Dec 31, 1999"""
    h = int(w * 0.8)
    P = Doc(w, h, tex='tex_card_stock.jpg', seed=seed, tint=(244, 240, 230), paper_mix=0.5)
    P.text((w / 2, 80), 'PANAMA CANAL TREATY', 60, 'FellSC', INKP, anchor='ma')
    P.text((w / 2, 170), 'THE UNITED STATES OF AMERICA AND THE REPUBLIC OF PANAMA', 28, 'Old', INKP, anchor='ma')
    P.text((w / 2, 214), 'Signed at Washington, September 7, 1977', 30, 'Fell', INKP, anchor='ma')
    P.line([(110, 270), (w - 110, 270)], INKP, 2)
    P.text((110, 310), 'ARTICLE II', 34, 'FellSC', INKP)
    P.para('noon', (110, 370), '2. This Treaty shall terminate at noon, Panama time, December 31, 1999.', 44, w - 220,
           align='left')
    greek(P, 110, 520, w - 220, 3, 30, seed=11)
    return P.card(curl=0.3, damage=0.4), P.spots


CARDS = dict(teller=teller_card, platt=platt_card, hay_herran=hay_herran_card, hbv=hbv_card, monroe=monroe_card,
             corollary=corollary_clip, customs=customs_card, loan=loan_card, haiti_treaty=haiti_treaty_card,
             constitution=constitution_card, decree=decree_card, peralte_letter=peralte_letter_card,
             fourteen_points=fourteen_points_card, canal_treaty=canal_treaty_card)


def export(names=None):
    """each card as an RGBA PNG (flat, for agent A's map pieces or the edit) + a still of it on its ground"""
    od = out_dir('docs')
    cd = os.path.join(od, 'cards')
    os.makedirs(cd, exist_ok=True)
    stills, labels = [], []
    for n in names or CARDS:
        card, spots = CARDS[n]()
        rgb, al = card.image(99)
        rgba = np.dstack([np.clip(rgb, 0, 255), al[..., None] * 255]).astype(np.uint8)
        Image.fromarray(rgba).save(os.path.join(cd, f'doc_{n}.png'))
        # a still on grid paper, a key spot lit, so the look can be judged
        ground('black' if n in ('haiti_treaty', 'constitution', 'decree', 'peralte_letter') else
               'teal' if n in ('fourteen_points', 'canal_treaty') else 'orange')
        sc = Scene(f'doc_{n}', 'ch02', 0, 3.0)
        it = sc.add(card, at=(WW / 2, WH / 2), rot=-1.5, t=-1)
        key = next((k for k in ('I', 'leave', 'V', 'wilson', 'land', 'customs', 'police', 'line', 'receiver', 'bankers',
                                'done', 'noon', 'sig') if k in spots), None)
        if key:
            lit(it, spots, key, -0.5)
        vw = max(card.w, card.h * 16 / 9) * 1.25
        sc.cam([(0, WW / 2, WH / 2, vw)])
        sc.push = 0
        p = stills_only(sc, [1.0])[0]
        dst = os.path.join(od, f'doc_{n}.png')
        os.replace(p, dst)
        stills.append(dst)
        labels.append(n)
        print(n, card.w, card.h, sorted(spots))
    if not names:
        contact_sheet(stills, os.path.join(od, 'docs_contact.jpg'), cols=4, w=480, labels=labels)


if __name__ == '__main__':
    export([a for a in sys.argv[1:] if not a.startswith('--')] or None)
