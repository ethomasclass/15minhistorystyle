"""Ch 4 rewrite of the Preacher and the "Scientist" (Nov 26): more context on the missionaries, phrenology and Morton, the
modern-science correction, and the "same man" paragraph cut. Voiced the way tools/vo_patch.py voices a patch, into the
existing take, so every word before the Preacher keeps its timing. Backups: public/audio/_pre_ch04_rewrite/.

  python tools/vo_ch04_pitches.py
"""
import json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vo_patch as P  # noqa: E402
V, np = P.V, P.np

STEM = 'ch04_the_pitch_meeting'
PREACHER = (
    "*The Preacher.* Josiah Strong was a Protestant minister, and in 1885 he wrote a bestseller called *Our Country*. "
    "His pitch was that America had been given Christianity and civilization, and it owed them to the world. "
    "[beat] In Hawaiʻi, that pitch was already old. Missionaries, people sent to spread Christianity, had been arriving "
    "from New England since 1820, the year after Hawaiʻi's own rulers ended the islands' old religious laws. Many Hawaiian "
    "chiefs became Christians, including Kaʻahumanu, the most powerful chief in the islands. The missionaries built "
    "churches and schools, and they helped give the Hawaiian language an alphabet so it could be written down. They also "
    "pushed Hawaiians to give up the hula and other traditions they called sinful, and some of them became advisers to "
    "Hawaiʻi's kings. "
    "[beat] Their children stayed, and some of them started sugar plantations. There's an old line about those families "
    "in Hawaiʻi: [beat] they came to do good, and they did well. In other words, families that came to help ended up "
    "rich, and several of the planters in this story came from them. We'll meet missionaries again later in this series, "
    "in China.")
SCIENTIST = (
    '*The "Scientist."* A British writer named Herbert Spencer took Charles Darwin\'s ideas about plants and animals and '
    'coined a phrase: "survival of the fittest." People started applying it to nations and races, and the idea was that '
    "strong peoples were meant to rule weaker ones. It's called {Social Darwinism}. "
    "[beat] This pitch came with measurements, too. In the 1830s and 40s, plenty of Americans paid to have the bumps on "
    "their heads read, because they believed the shape of your skull showed your character, an idea called {phrenology}. "
    "A Philadelphia doctor named Samuel Morton collected hundreds of human skulls and filled each one with seed to see how "
    "much it held. He assumed a bigger skull meant a smarter race, so he ranked the races by size. [beat] His own came out "
    "on top. "
    "[beat] It sounded like science. It wasn't. Scientists today have shown that skull size doesn't measure intelligence, "
    "and that races can't be ranked at all. Any two people share about 99.9 percent of their DNA.")
CUT = 'The Preacher and the Scientist were often the same man.'


def delete_para(stem, first):
    """remove the paragraph that starts with `first` (audio and words), leaving one paragraph gap"""
    wp, jp = os.path.join(P.AUD, stem + '.wav'), os.path.join(P.AUD, stem + '.words.json')
    d = json.load(open(jp, encoding='utf-8'))
    W, a = d['words'], P.read_wav(wp)
    tpath = os.path.join(P.SCRIPT, stem + '.txt')
    paras = [p for p in open(tpath, encoding='utf-8').read().split('\n\n') if p.strip()]
    pi = next(i for i, p in enumerate(paras) if p.strip().startswith(first))
    k0, _ = P.find_words(W, ' '.join(first.split()[:5]))
    n = len(V.parse_marks(paras[pi])[0].split())
    k1 = k0 + n - 1
    # cut from the quiet point before the paragraph to the quiet point before the next one
    ca = V._quietest(a, int(W[k0 - 1]['e'] * V.RATE), int(W[k0]['s'] * V.RATE))
    cb = V._quietest(a, int(W[k1]['e'] * V.RATE), int(W[k1 + 1]['s'] * V.RATE)) if k1 + 1 < len(W) else len(a)
    out = np.concatenate([a[:ca], a[cb:]])
    delta = (cb - ca) / V.RATE
    tail = [dict(w, s=round(w['s'] - delta, 3), e=round(w['e'] - delta, 3)) for w in W[k1 + 1:]]
    d['words'] = W[:k0] + tail
    d['duration'] = round(len(out) / V.RATE, 3)
    for p in d.get('pauses', []):
        if p['at'] > W[k1]['e']:
            p['at'] = round(p['at'] - delta, 3)
    d.setdefault('patches', []).append({'kind': 'delete', 'text': paras[pi], 'at': round(W[k0]['s'], 3), 'shift': round(-delta, 3)})
    P.write_wav(wp, out)
    json.dump(d, open(jp, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    del paras[pi]
    open(tpath, 'w', encoding='utf-8').write('\n\n'.join(p.strip() for p in paras) + '\n')
    print(f'{stem}: deleted "{first[:40]}..." ({delta:.2f}s)')


def clean_words(stem):
    jp = os.path.join(P.AUD, stem + '.words.json')
    d = json.load(open(jp, encoding='utf-8'))
    for w in d['words']:
        w['w'] = w['w'].replace('*', '').replace('{', '').replace('}', '')
    json.dump(d, open(jp, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)


if __name__ == '__main__':
    V.env()
    bk = os.path.join(P.AUD, '_pre_ch04_rewrite')
    os.makedirs(bk, exist_ok=True)
    for f in (STEM + '.wav', STEM + '.words.json'):
        if not os.path.exists(os.path.join(bk, f)):
            shutil.copy2(os.path.join(P.AUD, f), bk)
    if not os.path.exists(os.path.join(bk, STEM + '.txt')):
        shutil.copy2(os.path.join(P.SCRIPT, STEM + '.txt'), bk)
    P.patch(STEM, 'replace', '*The Preacher.*', PREACHER)
    P.patch(STEM, 'replace', '*The "Scientist."*', SCIENTIST)
    delete_para(STEM, CUT)
    clean_words(STEM)
