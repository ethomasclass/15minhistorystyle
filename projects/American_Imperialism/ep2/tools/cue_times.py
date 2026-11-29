"""Exact music lengths for the Suno cues, measured from the recorded narration (public/audio/chNN_*.words.json).
A cue runs from PRE seconds before its first word to TAIL seconds after its last word, plus any held picture the
script puts inside it (HOLD). An Extend part starts where the part before it ends, so the parts of one file add up.
  python -X utf8 tools/cue_times.py   -> prints the table and writes music/cue_times.json"""
import json, os, re, glob
HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(HERE, '..', 'public', 'audio')

def words(ch):
    f = glob.glob(os.path.join(AUD, f'ch{ch:02d}_*.words.json'))[0]
    d = json.load(open(f, encoding='utf-8'))
    return d['words'], d['duration']

def norm(w): return re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'"))

def find(ws, phrase, last=False):
    p = [norm(x) for x in phrase.split()]
    n = [norm(w['w']) for w in ws]
    hits = [i for i in range(len(n) - len(p) + 1) if n[i:i + len(p)] == p]
    if not hits:
        raise SystemExit(f'not found: {phrase}')
    i = hits[-1] if last else hits[0]
    return ws[i]['s'], ws[i + len(p) - 1]['e']

# (id, file, chapter, first words, last words, PRE, TAIL, HOLD, note)
CUES = [
 ('E2_T1a_gate_open', 'E2_T1_gate', 1, 'The general who', "García's men outside.", 2.0, 0.0, 0.0, 'starts 2 s before the first word (the flag), runs into ch 2'),
 ('E2_T1b_question', 'E2_T1_gate', 2, 'The war that', 'already fighting.', 0.0, 3.0, 2.0, '+2 s dip and logo click between ch 1 and 2; 3 s tail for the gate wipe and title'),
 ('E2_T2a_cubas_war', 'E2_T2_cubas_war', 3, 'Cuba is an', 'episode is over.', 1.0, 0.0, 0.0, ''),
 ('E2_T2b_camps', 'E2_T2_cubas_war', 3, "Cuba's fighters had", 'him the Butcher.', 0.0, 3.0, 0.0, '3 s tail for the wire ride'),
 ('E2_T3a_newspaper_row', 'E2_T3_newspaper_row', 4, 'So that was', 'found the telegram.', 1.0, 0.0, 0.0, ''),
 ('E2_T3b_camps_were_real', 'E2_T3_newspaper_row', 4, 'So the yellow', 'camps were real.', 0.0, 2.0, 0.0, '2 s tail to the click'),
 ('E2_T4_pushed', 'E2_T4_pushed', 5, 'Reading about Cuba', 'Maine blew up.', 1.0, 3.0, 1.5, '+1.5 s RESIGNED AT ONCE hold; 3 s dip on the still ship'),
 ('E2_T5a_maine_aftermath', 'E2_T5_maine', 6, 'The USS Maine', 'hell with Spain!', 0.5, 0.0, 0.0, 'enters 0.5 s after the flash'),
 ('E2_T5b_jingo', 'E2_T5_maine', 6, "There's a word", 'got called jingoes.', 0.0, 0.0, 0.0, ''),
 ('E2_T5c_proctor_promise', 'E2_T5_maine', 6, 'The person who', 'war anyway.', 0.0, 2.0, 0.0, '2 s tail to the click'),
 ('E2_T6a_splendid', 'E2_T6_splendid', 7, 'The war between', "they'd fought beside.", 1.0, 0.0, 0.0, ''),
 ('E2_T6b_the_cost', 'E2_T6_splendid', 7, 'Fewer than four', 'after that charge.', 0.0, 2.0, 2.0, '+2 s silence-hold on the fever ward (script); 2 s tail'),
 ('E2_T7_gate_again', 'E2_T7_gate_again', 8, 'Now go back', 'there either.', 2.0, 2.0, 4.0, '2 s in through the bars; +4 s for the two 2 s Declaration holds; 2 s tail'),
 ('E2_T8a_he_has', 'ai_charge (reuse)', 9, 'When American colonists', "Cuba's governor.", 1.0, 3.0, 0.0, '3 s for the silent He has / We have strike-through'),
 ('E2_T8b_two_letters', 'E2_T8_two_letters', 10, 'On the day', 'know its insides.', 1.0, 4.0, 0.0, '4 s hold on the two letters, dip and click'),
 ('E2_T9a_back_to_question', 'E2_T9_back_to_question', 11, "So let's go", 'Martí answered back.', 2.0, 0.0, 0.0, '2 s on the empty road first'),
 ('E2_T9b_philippines_end', 'E2_T9_back_to_question', 11, 'And the Philippines,', 'gate were American.', 0.0, 3.0, 20.0, '3 s hold, then the 20 s end screen (its VO is ch 12)'),
]

rows, prev_end = [], {}
for cid, fname, ch, a, b, pre, tail, hold, note in CUES:
    ws, dur = words(ch)
    s0, _ = find(ws, a)
    _, e1 = find(ws, b, last=True)
    span = e1 - s0
    length = pre + span + tail + hold
    rows.append(dict(id=cid, file=fname, chapter=ch, first_word_at=round(s0, 2), last_word_ends=round(e1, 2),
                     narration=round(span, 2), pre=pre, tail=tail, hold=hold, length=round(length, 2), note=note))
files = {}
for r in rows:
    files.setdefault(r['file'], 0.0)
    r['starts_in_file'] = round(files[r['file']], 2)
    files[r['file']] += r['length']
    r['ends_in_file'] = round(files[r['file']], 2)
def mmss(t): return f'{int(t // 60)}:{t % 60:04.1f}'
print(f"{'cue':26} {'ch':>2} {'words':>13} {'narr':>6} {'+pre':>5} {'+tail':>5} {'+hold':>5} {'EXACT':>7} {'in file':>15}")
for r in rows:
    print(f"{r['id']:26} {r['chapter']:>2} {r['first_word_at']:6.2f}-{r['last_word_ends']:6.2f} {r['narration']:6.2f} {r['pre']:5.1f} {r['tail']:5.1f} {r['hold']:5.1f} {mmss(r['length']):>7} {mmss(r['starts_in_file'])+'-'+mmss(r['ends_in_file']):>15}")
print('\nfiles:'); [print(f'  {k:24} {mmss(v)}') for k, v in files.items()]
json.dump(dict(cues=rows, files={k: round(v, 2) for k, v in files.items()}),
          open(os.path.join(HERE, '..', 'music', 'cue_times.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
