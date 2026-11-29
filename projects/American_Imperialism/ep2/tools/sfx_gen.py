"""Ep 2 ambience library: one ElevenLabs text-to-sound-effects generation per sound -> ep2/sfx/<name>.wav (48 kHz stereo)
plus ep2/sfx/SFX_MANIFEST.md (prompt, duration, loop/one-shot, use, measured loudness).

  python -X utf8 tools/sfx_gen.py                 # make whatever is missing (never regenerates an existing sound)
  python -X utf8 tools/sfx_gen.py --redo NAME     # regenerate one sound that came out wrong
  python -X utf8 tools/sfx_gen.py --manifest      # only rewrite the manifest

The key is ELEVENLABS_API_KEY from ep2/.env or ep1/.env (never printed). The MP3 the API returns is kept in sfx/raw/
(ignored by git); the .wav files are ignored too (see the repo .gitignore), only the manifest is versioned.
Rules for every prompt: period-true (1890s, no engines or cars), any violence far off, nothing gory.
"""
import json, os, re, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
EP2 = os.path.abspath(os.path.join(HERE, '..'))
SFX = os.path.join(EP2, 'sfx')
RAW = os.path.join(SFX, 'raw')

# name: (seconds, loop, prompt_influence, prompt, use)
LIB = {
    # --- santiago: Santiago de Cuba, July 1898 (cold open, ch 2, 7, 8, 11)
    'santiago_breeze_loop': (20, True, 0.45,
        'Warm tropical breeze through palm fronds and dry grass outside a Caribbean town, distant insects buzzing, '
        'occasional far-off songbirds, hot midday, calm outdoor ambience, no people, no engines',
        'base bed for every Santiago shot'),
    'santiago_column_loop': (18, True, 0.45,
        'A column of 1890s soldiers waiting outdoors at a distance: low indistinct murmuring men, canteens and rifle '
        'slings clinking, leather creaking, an occasional horse snort and hoof shuffle on dirt, no engines',
        'the Cuban army waiting outside the gate, under the breeze'),
    'santiago_flag_loop': (12, True, 0.5,
        'A large cloth flag flapping and snapping on a wooden pole in a steady warm wind, rope tapping the pole',
        'the flag over the gate, low'),
    'santiago_bugle_spot': (6, False, 0.55,
        'A single cavalry bugle call heard very far away across open hills, faint and echoing, outdoors',
        'one-shot, once per scene, very low'),
    'santiago_vultures_spot': (6, False, 0.5,
        'Large vultures flapping heavy wings overhead and landing on a tile roof, a few low hissing grunts, outdoors',
        'one-shot, vultures circling the city'),
    # --- countryside: Cuba 1896 (ch 3, 4, 10)
    'countryside_tent_night_loop': (20, True, 0.45,
        'Tropical night inside a canvas army tent: crickets and night insects chirping all around, a kerosene '
        'lantern hissing softly close by, faint canvas rustle, calm',
        "Martí's tent (tent_close, tent_desk)"),
    'countryside_ring_wind_loop': (20, True, 0.4,
        'Open wind over rural Cuban farmland and tall grass, gusts rising and falling, a distant bird call, '
        'a far-off cow, quiet, no people, no engines',
        'the farm ring (surround_ring)'),
    'countryside_fire_loop': (18, True, 0.45,
        'Burning sugarcane fields and a thatched farmhouse: steady fire crackle and popping nearby with a deep distant '
        'roar of a large fire, wind, embers, no people',
        'the burning road and fields (burning_road, burning_far)'),
    'countryside_town_loop': (20, True, 0.45,
        'A crowded guarded town in the 1890s heard from a short distance: subdued murmuring crowd of tired people, '
        'shuffling feet, a barbed-wire fence creaking in wind, a dog barking far off now and then, no engines',
        'the guarded town (town_wire, town_high, town_tower)'),
    # --- parkrow: New York, 1897 (ch 4, 6)
    'parkrow_street_loop': (20, True, 0.45,
        'Busy 1890s New York street: many horse hooves clopping on cobblestones, iron-rimmed carriage and wagon '
        'wheels rattling, a bustling crowd of pedestrians, distant shouts, no cars, no engines, no horns',
        'base bed for Park Row'),
    'parkrow_newsboys_loop': (15, True, 0.4,
        'Distant boys shouting to sell newspapers on a busy old city street, calls indistinct and unintelligible, '
        'echoing off buildings, crowd bustle under it, no engines',
        'newsboys under the street (tiltdown, run, row)'),
    'parkrow_press_loop': (15, True, 0.5,
        'Large 19th century printing press room: rhythmic mechanical clatter and thump of steam-driven presses, '
        'paper sheets swishing, belts and gears turning, indoors',
        'presses for the dome and front-page shots'),
    'parkrow_streetcar_bell_spot': (4, False, 0.55,
        'An old horse-drawn streetcar bell clanging twice on a busy city street, slightly distant',
        'one-shot in the street shots'),
    'parkrow_rally_loop': (18, True, 0.4,
        'A large excited outdoor crowd at an 1890s patriotic rally: cheering, applause and indistinct shouting '
        'in waves, heard from across a city square, no microphone, no music',
        'the rally (parkrow_rally)'),
    # --- hills: Cuba, June-July 1898 (ch 7)
    'hills_surf_loop': (20, True, 0.45,
        'Waves breaking on a rocky tropical beach, surf wash and foam, wooden rowboats knocking, distant men '
        'shouting orders far off, morning, no engines',
        'the beach landing (beach_morning)'),
    'hills_ridge_morning_loop': (20, True, 0.4,
        'Quiet tropical hillside at dawn: soft wind through grass and brush, many birds singing, insects starting '
        'up, peaceful, no people',
        'the ridge morning; low layer under road and climb'),
    'hills_march_loop': (15, True, 0.5,
        'A column of soldiers marching on a dirt road: many boots crunching in rhythm, canteens and equipment '
        'jingling, a few murmured voices, outdoors, no engines',
        'marching on the road (road_noon)'),
    'hills_battle_far_loop': (18, True, 0.4,
        'A battle very far away across hills: faint scattered rifle fire popping in the distance, an occasional '
        'far-off shout, wind in the foreground, muffled and distant',
        'the climb, kept low and distant (climb_noon)'),
    'hills_rain_canvas_loop': (20, True, 0.45,
        'Steady tropical rain falling on a canvas tent roof, water dripping from the edges into puddles, '
        'muffled and close, no thunder',
        'the fever ward (ward_rain, cots_rain)'),
    'hills_fever_cough_spot': (6, False, 0.45,
        'Soft tired coughing of a sick man lying on a creaking wooden army cot inside a tent, quiet',
        'one-shot in the fever ward'),
    # --- ph_town: a Philippine town, 1901 (set being built)
    'ph_town_rice_loop': (20, True, 0.45,
        'Evening in rice paddies near a tropical village: many frogs croaking, insects buzzing, palm fronds '
        'rustling in a breeze, water trickling, no people, no engines',
        'base bed for ph_town'),
    'ph_carabao_spot': (5, False, 0.5,
        'A water buffalo lowing once nearby, wading and splashing through a muddy rice paddy',
        'one-shot, the carabao'),
    'ph_church_bell_spot': (9, False, 0.5,
        'A single old church bell tolling slowly three times in the distance over a village, echoing',
        'one-shot, distant church bell'),
    'ph_sentry_boots_spot': (6, False, 0.5,
        'A lone soldier slowly pacing in leather boots on a gravel path, rifle sling creaking, outdoors at night',
        "one-shot, the sentry's boots"),
    # --- the Maine blast (ch 6 opening, maine_blast.mp4: flash at 1.2 s)
    'harbor_maine_blast_spot': (10, False, 0.55,
        'Quiet harbor at night with water lapping, then a huge deep muffled explosion far across the water, a big low '
        'boom with a long rolling thunder-like tail echoing off the shore, then debris and water splashing down into '
        'the harbor, cinematic, no voices, no screams',
        'one-shot hit for the Maine blast, synced to the flash; its own track, not ducked'),
    # --- harbor: Ep 1's Havana harbor (ch 6 maine_blast uses it)
    'harbor_night_loop': (18, True, 0.45,
        'A calm harbor at night: water lapping against a wooden hull and stone quay, rigging and ropes creaking, '
        'a ship bell ringing once far off, faint gulls, no engines',
        'under the Ep 1 Havana harbor shots (maine_blast in ch 6)'),
    # --- wire: the ride down the telegraph cable (wire_line, ch 4)
    'wire_hum_loop': (20, True, 0.5,
        'Inside an old telegraph cable: a low steady electrical hum and buzz, faint static crackle, soft rhythmic '
        'morse telegraph key clicks far away, a gentle rushing air whoosh like travelling through a tunnel, '
        'dry, no water, no splashes, no waves, no music',
        'bed for the wire ride (wire_line): hum, far-off key clicks, rushing air'),
}


def key():
    for p in (os.path.join(EP2, '.env'), os.path.join(EP2, '..', 'ep1', '.env')):
        if os.path.exists(p):
            for line in open(p, encoding='utf-8'):
                m = re.match(r'\s*ELEVENLABS_API_KEY\s*=\s*["\']?([^"\'\s]+)', line)
                if m:
                    return m.group(1)
    raise SystemExit('ELEVENLABS_API_KEY not found in ep2/.env or ep1/.env')


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


def gen(name, k):
    sec, loop, infl, prompt, _ = LIB[name]
    body = dict(text=prompt, duration_seconds=sec, prompt_influence=infl, loop=loop, model_id='eleven_text_to_sound_v2')
    req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_192',
                                 data=json.dumps(body).encode(), method='POST',
                                 headers={'xi-api-key': k, 'Content-Type': 'application/json'})
    mp3 = os.path.join(RAW, name + '.mp3')
    with urllib.request.urlopen(req, timeout=180) as r:
        open(mp3, 'wb').write(r.read())
    wav = os.path.join(SFX, name + '.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-ar', '48000', '-ac', '2', wav], check=True)
    print(f'{name}: {sec} s, {lufs(wav):.1f} LUFS', flush=True)


def manifest():
    rows = []
    for n, (sec, loop, infl, prompt, use) in LIB.items():
        w = os.path.join(SFX, n + '.wav')
        lv = f'{lufs(w):.1f}' if os.path.exists(w) else 'missing'
        rows.append(f'| `{n}.wav` | {sec} s | {"loop" if loop else "one-shot"} | {lv} | {use} | {prompt} (influence {infl}) |')
    open(os.path.join(SFX, 'SFX_MANIFEST.md'), 'w', encoding='utf-8').write(
        '# Ep 2 ambience library\n\n'
        'Made with ElevenLabs text-to-sound-effects (`eleven_text_to_sound_v2`, one generation per sound) by '
        '`tools/sfx_gen.py`; laid under the 3D shots by `tools/sfx_bed.py`. The .wav files stay out of git.\n\n'
        'Levels: each layer is gain-matched from its measured loudness so a shot\'s main bed sits at about -36 LUFS '
        '(voice -18, music bed -32, master -14), then ducked about 6 dB under the voice with the music\'s sidechain. '
        'Synced hits (HITS in sfx_bed.py, the Maine blast) go on their own track at about -22 LUFS and are not ducked. '
        '"Raw LUFS" is the file as generated, before any of that.\n\n'
        '| File | Length | Kind | Raw LUFS | Use | Prompt |\n|---|---|---|---|---|---|\n' + '\n'.join(rows) + '\n')


def main():
    os.makedirs(RAW, exist_ok=True)
    if '--manifest' not in sys.argv:
        k = key()
        redo = sys.argv[sys.argv.index('--redo') + 1:] if '--redo' in sys.argv else []
        for n in LIB:
            if n in redo or not os.path.exists(os.path.join(SFX, n + '.wav')):
                try:
                    gen(n, k)
                except Exception as e:      # report and carry on; the message never contains the key
                    print(f'{n}: FAILED {e}', flush=True)
    manifest()


if __name__ == '__main__':
    main()
