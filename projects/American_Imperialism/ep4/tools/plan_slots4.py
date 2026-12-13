"""Print the slot (seconds) of every narrated 2D piece in EXPLAINERS_EP4.md from the narration word times
(ep4/public/audio/chNN_*.words.json when recorded, else ex_style4's script estimate). Re-run after recording:

  python -X utf8 plan_slots4.py            # table rows: piece, ch, first..last, a-b, length, EST/REAL
"""
import sys
from ex_style4 import Words4, read_time, testimony_len, script_chapters

# (name, ch, first words, last words)   last None = to the chapter's end
PIECES = [
    ('tag_port_au_prince', 1, 'Haiti, a country', 'for two years.'),
    ('decl_consent', 2, 'In 1776, America told', 'have to say yes.'),
    ('ex_teller', 2, 'In 1898, before it went', 'to its people."'),
    ('desk_three_presidents', 2, 'Over the next twenty', 'in the Marines?'),
    ('ex_series_pullback', 2, 'This is the last', 'expression of them?'),
    ('desk_come_back', 2, "We'll come back", 'promise to Cuba.'),
    ('ex_cuba_90', 3, 'Cuba is an island', 'for three years.'),
    ('desk_platt', 3, 'In 1901, Congress said', 'who proposed it.'),
    ('desk_platt_articles', 3, "Cuba couldn't sign", 'for naval bases.'),
    ('desk_convention_vote', 3, 'The Cubans writing', 'votes to eleven.'),
    ('t_protectorate', 3, "A country that's independent", 'called a protectorate.'),
    ('ex_guantanamo', 3, 'Cuba had become one', 'still there today.'),
    ('ex_puerto_rico', 3, "Puerto Rico, Spain's other", 'vote for president.'),
    ('desk_tr', 4, 'Theodore Roosevelt became', 'in Cuba.'),
    ('t_diplomacy', 4, 'How countries deal', 'called diplomacy.'),
    ('q_tr_stick_frame', 4, "Roosevelt's version came", 'saying he liked.'),
    ('q_tr_stick_translation', 4, 'Translation: be polite', 'see the stick.'),
    ('ex_canal_wants', 4, 'Roosevelt wanted a canal', 'in San Francisco.'),
    ('ex_oregon_route', 4, 'With no shortcut', 'sixty-six days.'),
    ('ex_panama_colombia', 4, 'The best place to dig', 'senate said no.'),
    ('ex_nashville', 4, 'That November, leaders', 'waiting offshore.'),
    ('ex_panama_splits', 4, 'Three days later', 'from a Frenchman.'),
    ('desk_bunau_varilla', 4, 'Philippe Bunau-Varilla was', 'in Washington.'),
    ('desk_treaty_night', 4, 'Bunau-Varilla signed the treaty', 'No Panamanian signed the treaty.'),
    ('q_tr_took_frame', 4, 'Years later, Roosevelt told', 'how he saw it.'),
    ('desk_steam_shovel', 5, 'Digging the canal', 'miles of mountains.'),
    ('desk_mosquito', 5, 'The first enemy', 'mosquitoes bred.'),
    ('ex_islands_workers', 5, 'Most of the digging', 'Barbados and Jamaica.'),
    ('q_dottin_frame', 5, 'In 1963, a historical', 'Dottin wrote this.'),
    ('ex_deaths_5600', 5, 'About fifty-six hundred', 'came from the Caribbean.'),
    ('ex_mahan_chain', 5, 'With the canal, the chain', 'was finished.'),
    ('desk_monroe', 6, 'Back in 1823', 'the Americas.'),
    ('t_monroe_doctrine', 6, 'That warning is called', 'Monroe Doctrine.'),
    ('ex_venezuela', 6, 'By 1904, Roosevelt worried', 'decide to stay.'),
    ('q_tr_police', 6, 'So Roosevelt told Congress', 'police power."'),
    ('ex_corollary', 6, 'A rule that follows', 'America, coming in."'),
    ('q_tr_boa_frame', 6, 'The first test', 'take it over.'),
    ('ex_customs_house', 6, "Roosevelt didn't.", "government's money."),
    ('ex_fleet_route', 6, 'To reach the Pacific', 'still no canal.'),
    ('q_tr_fleet_frame', 6, 'Years later, Roosevelt wrote', 'about the voyage.'),
    ('desk_taft', 7, 'The next president', 'of the Philippines.'),
    ('ex_dollars_flow', 7, 'Taft thought money', 'pay their debts.'),
    ('q_taft_dollars', 7, 'Taft told Congress', 'Dollar Diplomacy.'),
    ('ex_nicaragua', 7, 'Nicaragua, in Central America', 'loans were repaid.'),
    ('desk_butler', 7, 'One of their officers', 'until 1933.'),
    ('desk_wilson', 8, 'Woodrow Wilson became', 'Moral Diplomacy.'),
    ('q_wilson_foot_frame', 8, 'That fall, Wilson', 'Mobile, Alabama.'),
    ('q_wilson_foot_translation', 8, 'Translation: no more', 'by force.'),
    ('ex_mexico_huerta', 8, 'Mexico, the country', 'was murdered.'),
    ('t_coup', 8, 'took power by force,', 'called a coup,'),
    ('desk_recognize', 8, 'Many countries accepted', "hadn't been elected."),
    ('ex_tampico_veracruz', 8, 'In April of 1914', 'about to land.'),
    ('ex_veracruz_counters', 8, 'Seventeen Americans', 'forced out.'),
    ('desk_villa', 8, 'In 1916, a Mexican', 'eighteen Americans.'),
    ('ex_every_pin', 8, "If you're keeping count", 'in Nicaragua.'),
    ('t_intervention', 8, 'Stepping into another', 'called intervention.'),
    ('ex_three_columns', 8, 'Roosevelt and Taft had', 'lasted longer.'),
    ('ex_hispaniola', 9, 'Haiti is the second-oldest', 'in 1804.'),
    ('desk_july1915', 9, 'In July of 1915', 'the same day.'),
    ('desk_haiti_treaty', 9, 'By September', 'nineteen years.'),
    ('decl_he_has', 10, 'The Declaration of Independence', 'stood up to him.'),
    ('desk_constitution', 10, 'The room at the start', 'their own.'),
    ('desk_butler_order', 10, 'The officer who walked', 'thirteen years.'),
    ('decl_we_have', 10, 'That was what a king', 'to a republic.'),
    ('desk_peralte', 11, 'Charlemagne Péralte was', 'revolt against it.'),
    ('q_peralte_frame', 11, 'In 1919, while world', 'letter with him.'),
    ('comic_peralte', 11, 'In the fall of 1919', 'the occupation.', ),
    ('desk_presidents_return', 12, 'Theodore Roosevelt promised', 'either of them.'),
    ('badges_return4', 12, 'Each of them gave', "didn't get a vote."),
    ('q_butler_frame', 12, 'Smedley Butler, the Marine', 'own career.'),
    ('t_racketeer', 12, 'A racketeer is', 'for protection.'),
    ('decl_answer', 12, 'So, betrayal or', 'become the reason.'),
    ('ledger4', 12, 'Every episode of this', 'answered back.'),
    ('desk_fourteen_points', 12, 'The words Péralte quoted', "Germany's colonies."),
    ('endscreen', 13, 'Thanks for watching', 'next time.'),
]


def find_k(W, phrase, after):
    """the first occurrence of phrase whose start is >= after"""
    k = 1
    while True:
        t = W.at(phrase, k)
        if t >= after - 0.01:
            return k
        k += 1


def slots():
    rows, cache = [], {}
    last_end = {}
    for name, ch, first, last in PIECES:
        W = cache.setdefault(ch, Words4(f'ch{ch:02d}'))
        try:
            k1 = find_k(W, first.replace('"', ''), 0.0 if name != 'comic_peralte' else last_end.get(ch, 0.0))
            a = W.at(first.replace('"', ''), k1)
            k2 = find_k(W, last.replace('"', ''), a)
            b = W.end(last.replace('"', ''), k2)
        except KeyError as e:
            rows.append((name, ch, first, last, None, None, W.estimated, f'NOT FOUND {e}'))
            continue
        last_end[ch] = b
        rows.append((name, ch, first, last, a, b, W.estimated, ''))
    return rows


if __name__ == '__main__':
    for name, ch, first, last, a, b, est, err in slots():
        if err:  # noqa
            print(f'{name:28} ch{ch:02d} {err}')
        else:
            print(f'{name:28} ch{ch:02d} {a:7.2f}-{b:7.2f}  {b - a:5.1f} s  {"EST" if est else "REAL"}')
    import json, os
    from ex_style4 import AUDIO
    sm = json.load(open(os.path.join(AUDIO, 'sub_mid.words.json'), encoding='utf-8'))
    print(f'{"sub_mid":28} own take   {sm["words"][0]["s"]:7.2f}-{sm["words"][-1]["e"]:7.2f}  {sm["words"][-1]["e"] - sm["words"][0]["s"]:5.1f} s  REAL (sub_mid.wav)')
    _, voice = script_chapters()
    for ch, vs in voice.items():
        for i, v in vs:
            print(f'VOICE ch{ch:02d} after para {i}: {testimony_len(v):4.1f} s  {v[:60]}')
