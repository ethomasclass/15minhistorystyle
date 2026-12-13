"""qv4: Ep 4 roll-out of the kinetic quote cards (qcard4), Dec 4, 2026. Every quote and testimony line in SCRIPT.md.

  python -X utf8 qv4.py                       render every card -> C:/15minhistory_renders/ep4/renders/2d/quote/q_<key>.mp4
  python -X utf8 qv4.py tr_stick butler       render some
  python -X utf8 qv4.py tr_boa --test 3 6     stills only (-> ep4/build/quote/_stills/)
  python -X utf8 qv4.py --refresh             re-render only the cards whose inputs changed since their last render:
                                              agent D's portrait landed (ep4/img/portraits/<name>_duo.png), or the
                                              chapter narration / a testimony take was recorded (public/audio/)
  python -X utf8 qv4.py --sheet               rebuild quote_contact.jpg (mid + end frame of every card)

Colour by meaning (Ellis, Dec 4: channel colours only): U.S. voices on TEAL, people acted on on CORAL, deadpan or
ironic lines on BLACK, the money line on ORANGE. Testimony voice stems (when recorded): public/audio/*<voice>.words.json
with its .wav (e.g. v01_tr_stick.words.json); the card picks them up by the `voice` name below.
Log: ep4/build/quote/quotes_log.txt; state (what each render used): ep4/build/quote/state.json; table: quotes.csv.
"""
import os, sys, json, subprocess, time, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qcard4 as Q
from qcard4 import (illo_capitol_doors, illo_big_stick, illo_isthmus, illo_silver_window, illo_police, illo_boa,
                    illo_fleet, illo_dollars_bullets, illo_foot, illo_hillside, illo_register, read_time)

TR = ['roosevelt', 'theodore_roosevelt', 'tr']
CARDS = {
    # ch 1 cold open: over black, the war message; the doors of a chamber shut on "democracy"
    'wilson_democracy': dict(ch=1, lead=('That spring, the President', 'going to war.'), name_at='President', field='black',
                        tab='APRIL 1917', name='WOODROW WILSON', sub='PRESIDENT · WAR MESSAGE TO CONGRESS',
                        portrait=['wilson', 'woodrow_wilson'], illo=illo_capitol_doors, hold=0.7,
                        parts=[dict(voice='wilson_safe', text='The world must be made safe for democracy.', keys=['democracy.'])],
                        events=lambda Qk, QW, tl: dict(shut=QW(0, 'democracy.')),
                        credit='WOODROW WILSON, ADDRESS TO CONGRESS, APRIL 2, 1917 · READ ALOUD'),
    # ch 4
    'tr_stick': dict(ch=4, lead=("Roosevelt's version came", 'a saying he liked.'), name_at=None, field='teal',
                     tab='DIPLOMACY', name='THEODORE ROOSEVELT', sub='VICE PRESIDENT · MINNESOTA STATE FAIR',
                     portrait=TR, illo=illo_big_stick, ix=1500, is_=0.78,      # Dec 7: illo nudged clear of the text
                     parts=[dict(voice='tr_stick', text='Speak softly and carry a big stick, you will go far.',
                                 keys=['softly', 'stick,'])],
                     post=dict(text='Translation: be polite, and make sure they can see the stick.', keys=['stick.']),
                     events=lambda Qk, QW, tl: dict(speak=Qk(0, 0), carry=QW(0, 'carry'), stick=QW(0, 'stick,'), far=QW(0, 'far.')),
                     credit='THEODORE ROOSEVELT, MINNESOTA STATE FAIR, SEPT. 2, 1901 · READ ALOUD'),
    'tr_took': dict(ch=4, lead=('Years later, Roosevelt told', 'how he saw it.'), name_at='Roosevelt told', field='black',
                    tab='PANAMA', name='THEODORE ROOSEVELT', sub='FORMER PRESIDENT · BERKELEY, CALIFORNIA',
                    portrait=TR, illo=illo_isthmus, hold=0.7,
                    parts=[dict(voice='tr_took', text=('I took the Isthmus and started the canal and let Congress debate, '
                                                       'not about the canal but about me.'), keys=['took', 'me.'])],
                    events=lambda Qk, QW, tl: dict(took=QW(0, 'took'), canal=QW(0, 'canal'), debate=QW(0, 'debate,'), me=QW(0, 'me.')),
                    credit='THEODORE ROOSEVELT, UNIVERSITY OF CALIFORNIA, MARCH 23, 1911 · READ ALOUD'),
    # ch 5: quiet, room tone only, no pop
    'dottin': dict(ch=5, lead=('In 1963, a historical society', 'Dottin wrote this.'), name_at=None, field='coral',
                   tab='THE CANAL', name='ALFRED E. DOTTIN', sub='CANAL CARPENTER · ARRIVED 1909 ON THE ANCON', portrait=None,
                   illo=illo_silver_window, quiet=True, room=True, hold=1.2,
                   parts=[dict(voice='dottin', text=('Death was our constant companion. I shall never forget the train loads '
                                                     'of dead men being carted away daily, as if they were just so much lumber.'),
                               keys=['Death', 'lumber.'])],
                   events=lambda Qk, QW, tl: dict(coin=Qk(0, 0) - 0.6),
                   credit='ALFRED E. DOTTIN, CANAL WORKER, WRITTEN IN 1963 · READ ALOUD'),
    # ch 6
    # draft 2: the narrator reads the phrase (no voiced clause, no translation line)
    'tr_police': dict(ch=6, lead=('So Roosevelt told Congress', 'what he called'), name_at='Roosevelt told', field='teal',
                      tab='THE COROLLARY', name='THEODORE ROOSEVELT', sub='PRESIDENT · MESSAGE TO CONGRESS',
                      portrait=TR, illo=illo_police,
                      quote=dict(text='"an international police power."', keys=['police', 'power.']),
                      events=lambda Qk, QW, tl: dict(whistle=Qk(0, 0) - 0.3, police=QW(0, 'police')),
                      credit='THEODORE ROOSEVELT, ANNUAL MESSAGE TO CONGRESS, DEC. 6, 1904'),
    'tr_boa': dict(ch=6, lead=('The first test was the Dominican', 'take it over.'), name_at=None, field='black',
                   tab='DOMINICAN REPUBLIC', name='THEODORE ROOSEVELT', sub='PRESIDENT · A PRIVATE LETTER',
                   portrait=TR, illo=illo_boa, hold=0.7,
                   parts=[dict(voice='tr_boa', text=('I have about the same desire to annex it as a gorged boa constrictor '
                                                     'might have to swallow a porcupine wrong-end-to.'),
                               keys=['boa', 'constrictor', 'porcupine'])],
                   events=lambda Qk, QW, tl: dict(gorged=QW(0, 'gorged'), porc=QW(0, 'porcupine'), wrong=QW(0, 'wrong-end-to.')),
                   credit='THEODORE ROOSEVELT, PRIVATE LETTER, FEB. 23, 1904 · READ ALOUD'),
    'tr_fleet': dict(ch=6, lead=('Years later, Roosevelt wrote', 'about the voyage.'), name_at=None, field='teal',
                     tab='THE FLEET', name='THEODORE ROOSEVELT', sub='AN AUTOBIOGRAPHY, 1913', portrait=TR, illo=illo_fleet,
                     parts=[dict(voice='tr_fleet', text=('In my own judgment the most important service that I rendered to '
                                                         'peace was the voyage of the battle fleet round the world.'),
                                 keys=['peace', 'fleet'])],
                     # draft 2: no translation line after the fleet quote
                     events=lambda Qk, QW, tl: dict(fleet=QW(0, 'voyage'), round=QW(0, 'round')),
                     credit='THEODORE ROOSEVELT, AN AUTOBIOGRAPHY (1913), CH. XV · READ ALOUD'),
    # ch 7: the narrator reads it (it's a phrase Taft reports)
    'taft_dollars': dict(ch=7, lead=('Taft told Congress his policy', 'described as'), name_at='Taft', field='orange',
                         tab='DOLLARS', name='WILLIAM HOWARD TAFT', sub='PRESIDENT · MESSAGE TO CONGRESS, 1912',
                         portrait=['taft', 'william_howard_taft'], illo=illo_dollars_bullets,
                         quote=dict(text='"substituting dollars for bullets."', keys=['dollars', 'bullets.']),
                         post=dict(text='People called it Dollar Diplomacy.', keys=['Dollar', 'Diplomacy.']),
                         events=lambda Qk, QW, tl: dict(sub=Qk(0, 0), dollars=Qk(0, 1), bullets=Qk(0, 3)),
                         credit='WILLIAM HOWARD TAFT, ANNUAL MESSAGE TO CONGRESS, DEC. 3, 1912 · "HAS BEEN CHARACTERIZED AS"'),
    # ch 8
    'wilson_foot': dict(ch=8, lead=('That fall, Wilson gave', 'Mobile, Alabama.'), name_at='Wilson', field='teal',
                        tab='THE PROMISE', name='WOODROW WILSON', sub='PRESIDENT · MOBILE, ALABAMA',
                        portrait=['wilson', 'woodrow_wilson'], illo=illo_foot,
                        parts=[dict(voice='wilson_foot', text=('The United States will never again seek one additional foot '
                                                               'of territory by conquest.'), keys=['never', 'foot'])],
                        post=dict(text='Translation: no more taking land by force.', keys=[]),
                        events=lambda Qk, QW, tl: dict(never=QW(0, 'never'), foot=QW(0, 'foot'), conquest=QW(0, 'conquest.')),
                        credit='WOODROW WILSON, SOUTHERN COMMERCIAL CONGRESS, MOBILE, ALABAMA, OCT. 27, 1913 · READ ALOUD'),
    # ch 11: the quiet chapter; three lines of the letter; room tone only, no pop
    'peralte': dict(ch=11, lead=('In 1919, world leaders met', 'letter with him.'), name_at=None, field='coral',
                    tab='THE LETTER', name='CHARLEMAGNE PÉRALTE', sub='LEADER OF THE REVOLT · HAITI, 1919',
                    portrait=['peralte', 'charlemagne_peralte'], illo=illo_hillside, quiet=True, room=True, hold=1.5,
                    size=64,
                    parts=[dict(voice='peralte_1', text='Cruel and unjust, the Yankees have for four years brought ruin and destruction to our land.',
                                keys=['ruin', 'destruction'], gap=0.9),
                           dict(voice='peralte_2', text='We demand that our land be set free.', keys=['free.'], gap=0.9),
                           dict(voice='peralte_3', text=('We are ready to give everything to free Haiti, and to defend what '
                                                         'President Wilson himself declared: the right of small '
                                                         'nations to rule themselves.'), keys=['Wilson', 'small', 'nations'])],
                    events=lambda Qk, QW, tl: dict(p1=Qk(0, 0), p2=Qk(1, 0), p3=Qk(2, 0), p3sig=Qk(2, 0) + 0.5,
                                                   p3end=tl['parts'][2]['we'][-1]),
                    credit='CHARLEMAGNE PÉRALTE, LETTER TO THE FRENCH MINISTER IN HAITI, 1919 · OUR TRANSLATION · READ ALOUD'),
    # ch 12
    'butler': dict(ch=12, lead=('Smedley Butler, the Marine from', 'his own career.'), name_at=None, field='black',
                   tab='LOOKING BACK', name='SMEDLEY BUTLER', sub='MAJ. GEN., U.S. MARINE CORPS (RETIRED)',
                   portrait=['butler_old', 'butler'], illo=illo_register, hold=0.6,
                   parts=[dict(voice='butler', text=('I spent most of my time being a high-class muscle man for Big Business, '
                                                     'for Wall Street and for the bankers. In short, I was a racketeer for capitalism.'),
                               keys=['muscle', 'racketeer'])],
                   post=dict(text='A racketeer is a gangster who makes people pay for protection.', keys=['protection.']),
                   events=lambda Qk, QW, tl: dict(muscle=QW(0, 'muscle'), biz=QW(0, 'Business,'), wall=QW(0, 'Wall'),
                                                  bank=QW(0, 'bankers.'), racket=QW(0, 'racketeer')),
                   credit='SMEDLEY BUTLER, COMMON SENSE, NOVEMBER 1935 · READ ALOUD'),
}
VERIFY = {
    'dottin': 'wording, year 1963 and home island (SCRIPT verify #9: check the original competition letter)',
    'tr_boa': 'exact sentence from the letter image, Feb 23, 1904 (verify #10)',
    'peralte': 'our translation of the three lines (verify #20: a French reader to check)',
    'tr_took': 'wording varies slightly between 1911 newspapers (FACTS #11: confirmed, use as is)',
    'butler': 'single transcription of Common Sense, Nov 1935 (FACTS #2, #24; "racketeer" OK, "gangster" not used)',
}

LOG = os.path.join(Q.BUILDQ, 'quotes_log.txt')
STATE = os.path.join(Q.BUILDQ, 'state.json')
CSV = os.path.join(Q.BUILDQ, 'quotes.csv')


def inputs(key):
    c = CARDS[key]
    takes = [Q.take_file(p['voice']) for p in c.get('parts', [])]
    return dict(portrait=Q.find_portrait(c.get('portrait')), chapter=Q.chap_wav(f'ch{c["ch"]:02d}'), takes=takes)


def load_state():
    try:
        return json.load(open(STATE, encoding='utf-8'))
    except Exception:
        return {}


def stills(key, out, tl):
    p = tl['parts']
    q0, qe = p[0]['wt'][0], p[-1]['we'][-1]
    ts = [(q0 + qe) / 2, tl['dur'] - 0.2]
    res = []
    for k, t in zip(('mid', 'end'), ts):
        png = os.path.join(Q.BUILDQ, f'q_{key}_{k}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', out, '-frames:v', '1', png], check=True)
        res.append((png, f'{key} {k} {t:.2f}s'))
    return res


def sheet():
    paths, labs = [], []
    for key in CARDS:
        for k in ('mid', 'end'):
            png = os.path.join(Q.BUILDQ, f'q_{key}_{k}.png')
            if os.path.exists(png):
                paths.append(png)
                labs.append(f'q_{key} · {k}')
    out = os.path.join(Q.OUTQ, 'quote_contact.jpg')
    Q_style = __import__('ex_style4')
    Q_style.contact_sheet(paths, out, cols=4, w=480, labels=labs)
    return out


def render_one(key, test=None):
    c = CARDS[key]
    t0 = time.time()
    out, tl, pth = Q.render(key, c, test)
    if test:
        return out
    qtext = ' '.join(' '.join(p['words']) for p in tl['parts'])
    msg = (f'q_{key}: {tl["dur"]:.2f} s (voice+hold {tl["natural"]:.2f}, overrun {tl["overrun"]:+.2f}); quote '
           f'{tl["parts"][0]["wt"][0]:.2f}-{tl["parts"][-1]["we"][-1]:.2f} s; read_time {read_time(qtext):.1f} s; '
           f'narration {"EST" if tl["nar_est"] else "REAL"}, takes {("EST" if tl["take_est"] else "REAL") if CARDS[key].get("parts") else "n/a (narrator)"}; '
           f'portrait {"D" if pth else "placeholder" if c.get("portrait") else "none"}; field {c["field"]}; '
           f'render {time.time() - t0:.0f} s -> {out}')
    print(msg, flush=True)
    open(LOG, 'a', encoding='utf-8').write(time.strftime('%m-%d %H:%M ') + msg + '\n')
    st = load_state()
    st[key] = dict(inputs(key), dur=round(tl['dur'], 3), overrun=round(tl['overrun'], 3), estimated=tl['estimated'])
    json.dump(st, open(STATE, 'w', encoding='utf-8'), indent=1)
    stills(key, out, tl)
    return out


def write_csv():
    st = load_state()
    with open(CSV, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['card', 'chapter', 'field', 'dur_s', 'overrun_s', 'timing', 'portrait', 'music', 'verify', 'mp4'])
        for k, c in CARDS.items():
            s = st.get(k, {})
            w.writerow([f'q_{k}', c['ch'], c['field'], s.get('dur'), s.get('overrun'),
                        'estimated' if s.get('estimated', True) else 'recorded',
                        'D cutout' if s.get('portrait') else ('placeholder' if c.get('portrait') else 'none'),
                        'none: room tone only (editor)' if c.get('room') else 'editor', VERIFY.get(k, ''),
                        os.path.join(Q.OUTQ, f'q_{k}.mp4')])


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--sheet' in args:
        print(sheet())
        sys.exit()
    test = None
    if '--test' in args:
        k = args.index('--test')
        test = [float(x) for x in args[k + 1:]]
        args = args[:k]
    keys = [a for a in args if not a.startswith('--')] or list(CARDS)
    if '--refresh' in args:
        st = load_state()
        keys = [k for k in CARDS if st.get(k, {}).get('portrait') != inputs(k)['portrait']
                or st.get(k, {}).get('chapter') != inputs(k)['chapter'] or st.get(k, {}).get('takes') != inputs(k)['takes']]
        print('refresh:', keys or 'nothing changed')
    for key in keys:
        print(render_one(key, test))
    if not test and keys:
        write_csv()
        print(sheet())
