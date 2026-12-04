"""Ep 3 ambience + sfx library -> ep3/sfx/<name>.wav (48 kHz stereo) + ep3/sfx/SFX_MANIFEST.md.

Adapted from ep2/tools/sfx_gen.py. Three kinds of sound:
  REUSE  Ep 2 library files that fit (copied from ep2/sfx/; Ep 1 has no sfx library). No Ep 2 WATER is reused (Ellis:
         the old water read "too close and splashy ... a bathtub").
  LIB    one ElevenLabs text-to-sound-effects generation per sound (eleven_text_to_sound_v2, <= 30 s).
  WATER  the water beds, rebuilt to Ellis's note: two 30 s generations of a WIDE, DISTANT wash, joined into a ~56 s loop,
         then water(): low-pass 5.5 kHz, slow swell (gain) and brightness (filter) LFOs on 5-10 s cycles, a slow stereo
         drift, a short outdoor early reflection (not a room). The LFOs have whole cycles per loop, so the loop is seamless.

  python -X utf8 tools/sfx_gen3.py                 # make whatever is missing (never regenerates an existing sound)
  python -X utf8 tools/sfx_gen3.py --redo A B      # regenerate named sounds (for WATER: both takes)
  python -X utf8 tools/sfx_gen3.py --water         # only re-run the water post-processing from the kept takes
  python -X utf8 tools/sfx_gen3.py --manifest      # only rewrite the manifest

The key is ELEVENLABS_API_KEY from ep1/.env; it is only ever put in the request header, never printed or logged.
Prompt rules: period-true (1777-1901: no engines, motors, cars, horns, radios, sirens, microphones), any violence far off
and implied, no screams, nothing gory. The API's mp3s are kept in sfx/raw/.
"""
import json, os, re, shutil, subprocess, sys, time, urllib.request, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
EP2SFX = os.path.abspath(os.path.join(EP3, '..', 'ep2', 'sfx'))
SFX = os.path.join(EP3, 'sfx')
RAW = os.path.join(SFX, 'raw')
SR = 48000
NOENG = 'no engines, no motors, no modern sounds'

# ---------------------------------------------------------------------------------------------------- reused (Ep 2)
# name in ep3/sfx: (ep2 file, where used)
REUSE = {
    'night_tent_crickets_loop': ('countryside_tent_night_loop', 'Santa Mesa N1-N5 (crickets + the lantern hiss), Igbaras C1, Allentown A1/A2 low'),
    'paddy_frogs_evening_loop': ('ph_town_rice_loop', 'Santa Mesa paddies under the crickets (N1-N5), Batangas dusk Z3 low'),
    'battle_far_loop': ('hills_battle_far_loop', 'N5 only: far pops across the plain, kept distant'),
    'march_boots_loop': ('hills_march_loop', 'M5 the American column on the causeway; ch 9 relief column under the drums'),
    'dawn_birds_loop': ('hills_ridge_morning_loop', 'dawn birds: Kawit K0, Balangiga 1901 dawn layer, Igbaras C3'),
    'tropic_breeze_loop': ('santiago_breeze_loop', 'hot afternoon breeze: Balangiga B2/B3, Manila M2/M4, Batangas Z1/Z2'),
    'flag_rope_loop': ('santiago_flag_loop', 'flags: Manila wall M2, Balangiga tents B2 (rope tapping the pole), Kawit K2'),
    'open_wind_loop': ('countryside_ring_wind_loop', 'open wind: the burned village B2/B3 (ch 8), Samar S1 (ch 12)'),
    'crowd_guarded_town_loop': ('countryside_town_loop', 'Batangas zone at dusk Z3 (subdued crowd, a dog)'),
    'bugle_far_spot': ('santiago_bugle_spot', 'one far bugle: Manila M1, MB2 (German ship), ch 9 W1, Balangiga B6'),
    'carabao_spot': ('ph_carabao_spot', 'Batangas Z1 carabao, ch 8 village B1'),
    'church_bell_far_spot': ('ph_church_bell_spot', 'distant town church bell: Kawit K1, ch 8 A1 (frame 120)'),
    'sentry_boots_spot': ('ph_sentry_boots_spot', 'Manila wall M2 (a sentry on stone), Santa Mesa N1 (Grayson shifts)'),
    'cough_spot': ('hills_fever_cough_spot', 'Batangas dusk Z3 (coughing in the crowd)'),
    'rally_crowd_loop': ('parkrow_rally_loop', 'Kawit K2 cheer swell under the raised flag (low, outdoor)'),
}

# ---------------------------------------------------------------------------------------------------- generated
# name: (seconds, loop, prompt_influence, prompt, where used)
LIB = {
    # --- the bell (cold open, ch 10, ch 10 map transition, the opening sting)
    'bell_strike_close_spot': (7, False, 0.6,
        'A single strike of a large old bronze church bell, recorded close, one clean clang with a long rich '
        'humming ring and slow decay, outdoors, no other sounds',
        'HITS: the hero bell on the master-clock frames (bell2018, slip 2018/1901)'),
    'bell_strike_far_spot': (7, False, 0.6,
        'A single strike of an old bronze church bell heard from across a village square, about fifty metres away, '
        'one clang with a long ring and outdoor echo, no other sounds',
        'HITS: the bell heard from the square (crowd2018, breakfast, breakfast10, forest10)'),
    'bell_deep_sting_spot': (9, False, 0.6,
        'One deep heavy strike of a huge old bronze bell in silence, a low resonant boom with a very long shimmering '
        'ring that slowly fades away, no other sounds',
        'HITS: the opening black (0:00) and the single strike over the ch 10 map dive'),
    # --- Balangiga 2018 (cold open)
    'crowd2018_roof_loop': (26, True, 0.4,
        'A large crowd of hundreds of people gathered outdoors under a big open-sided roof in a small tropical town, '
        'excited hushed murmuring in many voices, children, shuffling feet, indistinct, no microphone, no music, no '
        'speech you can understand, ' + NOENG,
        'bell2018, crowd2018, slip 2018 (drains away across the wipe)'),
    'pigeons_takeoff_spot': (5, False, 0.55,
        'A flock of pigeons suddenly taking off together from a roof beam, many wings clapping and flapping, '
        'fading away into the open air',
        'bell2018: the truss pigeons burst on the first strike'),
    # --- Balangiga 2018, evening (ch 15 opener: the court after the crowd has gone)
    'bal2018_evening_loop': (26, True, 0.45,
        'A small tropical town at dusk heard from inside an empty open-sided covered basketball court with a metal roof: '
        'birds settling and chirping in palm trees, swifts calling overhead, a light evening breeze softly ticking the '
        'metal roof, a motorcycle tricycle putting past far off on a road and fading, a dog barking once in the distance, '
        'very faint far-off voices, quiet and peaceful, no music, no speech you can understand',
        'ch15_open (Balangiga 2018 evening: the bells still, the crowd gone)'),
    # --- Balangiga 1901 (cold open, ch 10)
    'bal_dawn_village_loop': (26, True, 0.45,
        'A quiet tropical village at dawn: a rooster crowing far off, songbirds starting up in palm trees, a distant '
        'gentle sea wash beyond the houses, a soft breeze, wide and open, no people talking, ' + NOENG,
        'slip 1901, breakfast, breakfast10, forest10 (the dawn square)'),
    'breakfast_camp_loop': (22, True, 0.45,
        'Soldiers eating breakfast outdoors heard from across a square: tin cups and spoons clinking on tin plates, '
        'a small cooking fire crackling, low indistinct men talking quietly, morning, distant, ' + NOENG,
        'breakfast, breakfast10 (under the dawn bed)'),
    'belfry_wind_loop': (24, True, 0.45,
        'Steady continuous wind blowing through the open stone arches of an empty bell tower on a grey day, a constant '
        'hollow airy whistle and rushing air, gusts rising and falling, a loose rope knocking softly now and then, a '
        'distant bird, desolate, continuous with no silence, no bells ringing',
        'belfry_empty (cold open end), lower10 (B7) wind'),
    'broom_sweep_loop': (20, True, 0.5,
        'Six men sweeping a dry dirt street together with stiff stick brooms, continuous overlapping scratching '
        'strokes at different rhythms with no pauses, outdoors on a hot afternoon, a light breeze, a little distant, no talking',
        'sweep10 (B3: the broom scratch is the bed)'),
    'conch_far_spot': (8, False, 0.55,
        'Two conch shell horns blown far away across a forest at dawn, long low hollow calls echoing, very distant',
        'forest10 (B5: budyong calls under the bell)'),
    'embers_smoulder_loop': (24, True, 0.45,
        'A burned-out village after the fire: a light wind, faint crackle and ticking of smouldering embers and '
        'cooling charred wood, ash settling, a lone far bird, no flames roaring, no people, desolate',
        'after10 (B6), ch 8 burned village (bv after the flash), Samar S1 (ch 12)'),
    'rope_block_creak_loop': (16, True, 0.5,
        'A heavy rope creaking slowly through a wooden pulley block under a heavy load, fibres straining, wood '
        'groaning, slow and tense, a man grunting softly once, quiet surroundings',
        'lower10 (B7), Allentown lower A2'),
    'bell_knock_stone_spot': (4, False, 0.55,
        'A heavy bronze bell lip bumping once against stone, a dull muted knock with no ringing, then rope creak',
        'lower10 (B7: "the bell\'s lip knocking once, no ring"), Allentown A2 (bump on the joists)'),
    # --- Kawit, June 1898
    'kawit_yard_crowd_loop': (26, True, 0.4,
        'A festive crowd gathered in the yard of a house in a tropical town in the late afternoon, many people '
        'talking excitedly at once, indistinct, children, a brass band nearby tuning their instruments with short '
        'random notes, no tune, outdoors, ' + NOENG,
        'Kawit K1, K2, K4, K6 (the crowd; the march itself is a music choice for Ellis)'),
    'kawit_cheer_spot': (6, False, 0.5,
        'An outdoor crowd of a few hundred people bursting into a joyful cheer and applause, then settling, '
        'open air, no music, no microphone',
        'Kawit K2 and K6: the flag goes up'),
    # --- Hong Kong, Manila 1898 (ch 3)
    'paddy_cicadas_loop': (24, True, 0.45,
        'Hot hazy morning in wide flat rice paddies: loud cicadas buzzing in waves, a few egrets calling, a soft '
        'breeze over the open fields, far away, no people, ' + NOENG,
        'Manila M1, M3, M4, M5; Batangas Z1/Z2 (dry season)'),
    'cannon_far_spot': (9, False, 0.55,
        'Distant 1890s naval cannon fire heard from miles away across a bay: three deep muffled booms spaced apart, '
        'each with a long rolling echo, very far off, no explosions nearby',
        'Manila M3 (American ships fire at the fort; far off only)'),
    'cannon_answer_spot': (5, False, 0.55,
        'One old cannon firing once from a stone fort, heard from a long distance across a beach, a dull thud and '
        'a long echo, far away',
        'Manila M3 ("fired back for show")'),
    # --- coaling, stokehold, Manila Bay (ch 4-5)
    'coaling_pier_loop': (26, True, 0.45,
        'A busy tropical coaling pier in the 1890s: many wicker baskets of coal being thumped down and tipped out, '
        'coal pouring and rattling, workers calling to each other indistinctly, gulls, open air harbor, ' + NOENG,
        'CS1, CS2 (the basket chain); sits over the harbor water bed'),
    'stokehold_furnace_loop': (20, True, 0.5,
        'Inside a ship\'s coal stokehold: the deep roar of a big coal fire through an open furnace door, crackling '
        'embers, iron shovel scraping on iron floor plates, close and warm, no machinery',
        'SH1 (the stokehold)'),
    'coal_throw_spot': (3, False, 0.6,
        'An iron coal shovel scooping coal and throwing it into a roaring furnace, lumps of coal clattering in, a '
        'whoosh of flame',
        'SH1: synced to the throw (clip 2.08 s)'),
    'halyards_slap_loop': (20, True, 0.45,
        'Rope halyards and flag lines slapping and tapping against a tall steel mast in a warm breeze on the deck of '
        'an old warship at anchor, a flag fluttering, gulls far off, ' + NOENG,
        'MB1, MB2 (deck layer over the open-bay bed)'),
    'ships_bell_far_spot': (6, False, 0.55,
        'An old ship\'s bell struck twice, two pairs of rings, heard far across open water, distant and airy',
        'MB1 (a distant ship\'s bell)'),
    # --- Faneuil Hall, the Senate (ch 6-7)
    'hall_meeting_loop': (26, True, 0.4,
        'A packed 1890s public meeting in a large old hall: an orator\'s voice far away at the front, indistinct and '
        'echoing, the audience murmuring, wooden chairs creaking, paper fans, a cough, a ripple of applause once, no '
        'microphone, no amplification',
        'Faneuil B1, B2'),
    'paper_rustle_spot': (3, False, 0.55,
        'A single sheet of old paper being handled and folded close by, soft crisp rustle',
        'Faneuil B2 (the leaflet), ch 9 W4 (the paper door), Batangas Z2 (the pass)'),
    'senate_chamber_loop': (24, True, 0.4,
        'Continuous ambience of a large high-ceilinged 1890s legislative chamber: constant low murmur of many men '
        'talking quietly at their desks, papers shuffling, a clerk reading names indistinctly in the distance, chair '
        'creaks, a far door closing, steady hollow room tone throughout, no silence, no microphone',
        'Senate S1 (ch 6), S3 (ch 7)'),
    'gavel_spot': (3, False, 0.6,
        'A single wooden gavel tap on a wooden desk in a large hall, with a short echo',
        'Senate S1'),
    # --- Santa Mesa, Feb 4 1899 (ch 7)
    'night_footsteps_far_spot': (6, False, 0.5,
        'A few men walking slowly on a dry dirt road at night, footsteps faint and distant, crickets around',
        'N2 (the figures walking toward the post)'),
    'rifle_crack_night_spot': (4, False, 0.5,
        'A single old rifle shot at night in open country, heard from about thirty metres, a flat crack with a short '
        'echo across empty fields, then silence',
        'N4: the one shot, synced to the flash (clip 1.80 s); no other report'),
    # --- ch 8
    'bamboo_wind_loop': (24, True, 0.45,
        'Grey overcast morning by a bamboo grove at the edge of rice fields: wind through bamboo, tall stalks '
        'creaking and knocking softly, dry leaves rustling, a distant crow, desolate and quiet, no people',
        'trench A1, A2 (ch 8)'),
    'village_morning_loop': (24, True, 0.45,
        'A peaceful tropical village morning: roosters crowing at a distance, a wooden bell on a water buffalo '
        'clonking slowly, chickens, banana leaves stirring in a breeze, songbirds, no people talking, ' + NOENG,
        'ch 8 village B1 (before the flash), Kawit K0'),
    'horse_shift_spot': (5, False, 0.5,
        'A horse standing still at night shifting its weight, hooves stepping on dirt, a soft snort, harness leather '
        'creaking',
        'Igbaras C1, Allentown A1'),
    'faucet_drip_spot': (2, False, 0.55,
        'One single drop of water falling from a tap into a small puddle on hard earth outdoors, soft and a little '
        'distant',
        'Igbaras C2 (one drip every ~2 s, kept low)'),
    # --- ch 9 Peking
    'wall_wind_dusk_loop': (26, True, 0.45,
        'Wind blowing across the top of a high old brick city wall at dusk, open air, wide and empty, a far dog '
        'barking, a faint distant city murmur below, no gunfire, ' + NOENG,
        'ch 9 W1, W2, W3, W4 (the Tartar Wall)'),
    'relief_column_loop': (24, True, 0.45,
        'A long column of 1900 soldiers marching on a dusty road below a high city wall: military snare drums '
        'beating a march, a bugle call in the distance, many boots on dust, scattered cheering from above, heard from '
        'a height, ' + NOENG,
        'ch 9 W3 (the relief column), W4 (distant, swelling)'),
    # --- ch 11 Batangas
    'cart_road_loop': (24, True, 0.45,
        'A wooden ox cart with solid wooden wheels creaking slowly along a dusty country road, a water buffalo '
        'grunting, families walking on dirt, low murmured voices, hot dry morning, ' + NOENG,
        'Batangas Z1, Z2 (carts of rice coming in)'),
    'zone_dusk_loop': (24, True, 0.4,
        'Steady even ambience of a crowded makeshift camp at dusk: constant low tired murmuring voices, small cooking '
        'fires crackling, a baby fussing softly and briefly far off, someone coughing, crickets, a dog far away, sad '
        'and quiet, no loud sounds, ' + NOENG,
        'Batangas Z3 (the zone at dusk)'),
    # --- ch 12 Allentown 1777
    'horses_harness_loop': (22, True, 0.45,
        'A team of draft horses standing at night outside a church, snorting and shifting their hooves, harness '
        'chains jingling softly, leather creaking, a wooden wagon creak, crickets, cold night, ' + NOENG,
        'Allentown door A1'),
    'straw_lantern_room_loop': (20, True, 0.45,
        'Inside a quiet wooden church at night by lantern light: straw rustling on wooden floorboards, boards '
        'creaking under footsteps, men breathing with effort, a lantern hissing softly, hushed, no talking',
        'Allentown lower A2'),
    # --- ch 8 / ch 11 comic panels (Dec 3): the burial trench at dusk
    'crow_far_spot': (6, False, 0.55,
        'A single crow cawing two or three times far away across empty open fields at dusk, heard from a long '
        'distance, faint, open air, light wind, no other birds, ' + NOENG,
        'comic_otis (the trench at dusk): one far crow'),
    'shovel_earth_spot': (6, False, 0.55,
        'A single iron spade pushed slowly into soft damp earth and a little soil tipped onto a mound, heard from '
        'about thirty metres away across an open field, dull and soft, outdoors, light wind, no voices, no metal clang, '
        + NOENG,
        'comic_otis (the trench at dusk): a shovel, very low'),
}

# ---------------------------------------------------------------------------------------------------- water (rebuilt)
_W = ('distant, open air, wide, gentle swell, no close splashes, no dripping, no bathtub sound, no engines, '
      'no motors')
# name: ([prompt take 1, prompt take 2], lowpass Hz, swell depth dB, where used)
WATER = {
    'bay_open_swell_loop': ([
        # take 1 as kept (the first prompt gave a 134 Hz-centroid rumble, re-rolled Dec 2)
        'A wide open tropical bay in summer haze heard from the deck of a ship at anchor: the soft continuous wash of a '
        'gentle swell on the open water, small waves rolling far off, a warm steady wind across the bay, a few gulls in '
        'the distance, spacious open air, distant, no close splashes, no dripping, no engines, no motors',
        'Open tropical bay, calm sea: low wide wash of a gentle swell, waves breaking very softly far away on a long '
        'shore, wind across the water, distant gulls, spacious, ' + _W],
        5200, 2.5, 'Manila Bay MB1/MB2, Kawit K0/K5 behind the yard, Hong Kong HK1 (under the harbor layer)'),
    'harbor_hull_loop': ([
        'Open-air harbor at anchor: gentle water lapping softly against a wooden hull further back, slow swell, '
        'rigging creaking, distant harbor life, gulls far off, a far bell, ' + _W,
        'A busy old sailing-ship harbor heard from a moored ship: soft slow laps against wooden pilings at a '
        'distance, ropes creaking, faraway voices across the water, gulls, open sky, ' + _W],
        5500, 2.0, 'Hong Kong HK1, the coaling station CS1/CS2 (under the coaling layer)'),
    'beach_wash_loop': ([
        'A calm tropical beach heard from up the shore: slow waves washing in over sand and drawing back with a long '
        'soft hiss, long gaps between waves, warm wind, gulls far off, ' + _W,
        # take 2 as kept (two earlier takes: a 103 Hz rumble, then a 2.2 kHz splashy one (score 31), re-rolled Dec 2)
        'A calm tropical beach at dawn heard from fifty metres up the shore: slow waves washing in over wet sand and '
        'sliding back with a long soft hiss, gentle and continuous, a light sea breeze, a few far gulls, wide open air, '
        'distant, no close splashes, no dripping, no engines'],
        5000, 3.0, 'Balangiga arrive10/beach10 (B1), Samar S1 far surf (ch 12), Balangiga dawn under the village'),
}


def key():
    p = os.path.join(EP3, '..', 'ep1', '.env')
    for line in open(p, encoding='utf-8'):
        m = re.match(r'\s*ELEVENLABS_API_KEY\s*=\s*["\']?([^"\'\s]+)', line)
        if m:
            return m.group(1)
    raise SystemExit('ELEVENLABS_API_KEY not found in ep1/.env')


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


def dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True).stdout)


def api(prompt, sec, loop, infl, mp3, k):
    body = dict(text=prompt, duration_seconds=sec, prompt_influence=infl, loop=loop, model_id='eleven_text_to_sound_v2')
    for attempt in range(3):
        try:
            req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_192',
                                         data=json.dumps(body).encode(), method='POST',
                                         headers={'xi-api-key': k, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=240) as r:
                open(mp3, 'wb').write(r.read())
            return
        except urllib.error.HTTPError as e:          # the message is the server's, never the key
            msg = e.read().decode('utf-8', 'replace')[:300]
            if attempt == 2 or e.code in (400, 401, 403, 422):
                raise RuntimeError(f'HTTP {e.code}: {msg}')
        except Exception as e:
            if attempt == 2:
                raise RuntimeError(type(e).__name__)
        time.sleep(5 * (attempt + 1))


def to_wav(src, dst):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-ar', str(SR), '-ac', '2', dst], check=True)


def gen(name, k):
    sec, loop, infl, prompt, _ = LIB[name]
    mp3 = os.path.join(RAW, name + '.mp3')
    api(prompt, sec, loop, infl, mp3, k)
    wav = os.path.join(SFX, name + '.wav')
    to_wav(mp3, wav)
    print(f'{name}: {dur(wav):.1f} s, {lufs(wav):.1f} LUFS', flush=True)


# ---------------------------------------------------------------------------------------------------- water()
def read(path):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


def write(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())


def ffaf(x, af):
    """run float stereo samples through an ffmpeg filter chain"""
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-',
                        '-af', af, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


def splash_score(x):
    """How 'close and splashy' a water take is: the 99th / 50th percentile of the >2.5 kHz band's 20 ms level, in dB
    (close drops and splashes are short bright peaks over the wash), and the share of energy above 4 kHz."""
    m = x.mean(1)
    X = np.fft.rfft(m)
    f = np.fft.rfftfreq(len(m), 1 / SR)
    hi = np.fft.irfft(np.where(f > 2500, X, 0), len(m))
    hop = SR // 50
    k = len(hi) // hop
    e = 20 * np.log10(np.sqrt((hi[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
    p = np.abs(X) ** 2
    return float(np.percentile(e, 99) - np.percentile(e, 50)), float(p[f > 4000].sum() / p.sum())


def xfade_join(a, b, n):
    t = np.linspace(0, np.pi / 2, n, dtype=np.float32)[:, None]
    return np.concatenate([a[:-n], a[-n:] * np.cos(t) + b[:n] * np.sin(t), b[n:]])


def water(name):
    prompts, lp, depth, _ = WATER[name]
    takes = [read(os.path.join(SFX, 'raw', f'{name}_take{i + 1}.wav')) for i in range(len(prompts))]
    takes = [ffaf(t, 'highpass=f=45,loudnorm=I=-24:TP=-3:LRA=20') for t in takes]   # equal level before the join
    X = int(4.0 * SR)
    y = takes[0]
    for t in takes[1:]:
        y = xfade_join(y, t, X)
    # seamless loop: cross-fade the tail into the head, drop the tail
    t = np.linspace(0, np.pi / 2, X, dtype=np.float32)[:, None]
    head = y[:X] * np.sin(t) + y[-X:] * np.cos(t)
    y = np.concatenate([head, y[X:-X]])
    L = len(y)
    # air and distance: two copies (dark and bright) blended by a slow LFO = the filter moving; then the reflection
    two = np.concatenate([y, y])                                    # run filters over two laps, keep the 2nd (no warm-up)
    dark = ffaf(two, f'lowpass=f={lp * 0.45:.0f}:p=2,lowpass=f={lp * 0.45:.0f}:p=2')[L:2 * L]
    bright = ffaf(two, f'lowpass=f={lp}:p=2,lowpass=f={lp}:p=2')[L:2 * L]
    tt = np.arange(L) / SR
    Ls = L / SR

    def lfo(period, phase=0.0):                                     # whole cycles per loop -> seamless
        c = max(1, round(Ls / period))
        return np.sin(2 * np.pi * c * tt / Ls + phase).astype(np.float32)
    rng = np.random.default_rng(abs(hash(name)) % 2 ** 32)
    ph = rng.uniform(0, 2 * np.pi, 6)
    swell = (0.6 * lfo(7.3, ph[0]) + 0.4 * lfo(10.1, ph[1]))       # 5-10 s swells
    mixb = 0.5 + 0.35 * (0.6 * lfo(9.0, ph[2]) + 0.4 * lfo(5.6, ph[3]))   # brightness rides with its own cycle
    z = dark * (1 - mixb)[:, None] + bright * mixb[:, None]
    z *= (10 ** (depth * swell / 20))[:, None]
    pan = 0.12 * lfo(Ls / 3, ph[4]) + 0.05 * lfo(Ls / 7, ph[5])    # slow stereo drift
    z[:, 0] *= (1 - pan)
    z[:, 1] *= (1 + pan)
    two = np.concatenate([z, z])
    # outdoor early reflections (a far shore / hull: 37 and 61 ms, low), not a room reverb; a little extra air
    z = ffaf(two, 'aecho=in_gain=0.9:out_gain=0.9:delays=37|61:decays=0.22|0.12,'
                  'highpass=f=50')[L:2 * L]
    z *= 10 ** ((-24 - 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9) - 3) / 20)
    out = os.path.join(SFX, name + '.wav')
    write(out, z)
    sc = [splash_score(t) for t in takes]
    print(f'{name}: {L / SR:.1f} s loop, {lufs(out):.1f} LUFS; takes splash score (p99-p50 >2.5k dB, >4k share) '
          + ', '.join(f'{a:.1f}/{b:.3f}' for a, b in sc) + f'; out {splash_score(z)[0]:.1f}/{splash_score(z)[1]:.3f}',
          flush=True)


def gen_water(name, k):
    prompts = WATER[name][0]
    for i, p in enumerate(prompts):
        mp3 = os.path.join(RAW, f'{name}_take{i + 1}.mp3')
        api(p, 30, True, 0.45, mp3, k)
        to_wav(mp3, os.path.join(RAW, f'{name}_take{i + 1}.wav'))
    water(name)


# ---------------------------------------------------------------------------------------------------- manifest
def manifest():
    rows = []

    def lv(n):
        w = os.path.join(SFX, n + '.wav')
        return (f'{dur(w):.1f} s', f'{lufs(w):.1f}') if os.path.exists(w) else ('-', 'missing')
    for n, (src, use) in REUSE.items():
        d, l = lv(n)
        rows.append(f'| `{n}.wav` | {d} | reused | {l} | {use} | Ep 2 `ep2/sfx/{src}.wav` (prompt in ep2/sfx/SFX_MANIFEST.md) |')
    for n, (sec, loop, infl, prompt, use) in LIB.items():
        d, l = lv(n)
        rows.append(f'| `{n}.wav` | {d} | {"loop" if loop else "one-shot"} | {l} | {use} | {prompt} (influence {infl}) |')
    for n, (prompts, lp, depth, use) in WATER.items():
        d, l = lv(n)
        rows.append(f'| `{n}.wav` | {d} | water loop (rebuilt) | {l} | {use} | 2 takes x 30 s: "{prompts[0]}" / '
                    f'"{prompts[1]}"; then low-pass {lp} Hz, swell +-{depth} dB, filter LFO, stereo drift, 37/61 ms '
                    'outdoor reflection |')
    open(os.path.join(SFX, 'SFX_MANIFEST.md'), 'w', encoding='utf-8').write(
        '# Ep 3 sound library\n\n'
        'Made by `tools/sfx_gen3.py` (ElevenLabs `eleven_text_to_sound_v2`, one generation per sound; water = two '
        'takes, rebuilt for distance and movement), laid under the 3D shots by `tools/sfx_bed3.py`. Plan per shot: '
        '`../SOUND_EP3.md`. The .wav/.mp3 files stay out of git.\n\n'
        '"Raw LUFS" is the file as stored. sfx_bed3 levels the spikes in each loop (sfx/lev/, 100 ms level capped at '
        'median +6 dB) and gain-matches every layer from its measured loudness: main bed layer = narration - 13 LU '
        '(-31 LUFS under the -18 voice), extras below, spots relative to it, ducked 4 dB under speech; bell and other '
        'hits on their own track (levels in SOUND_EP3.md).\n\n'
        '| File | Length | Kind | Raw LUFS | Where used | Prompt / source |\n|---|---|---|---|---|---|\n'
        + '\n'.join(rows) + '\n')


def main():
    os.makedirs(RAW, exist_ok=True)
    if '--manifest' in sys.argv:
        return manifest()
    if '--water' in sys.argv:
        for n in WATER:
            water(n)
        return manifest()
    for n, (src, _) in REUSE.items():
        d = os.path.join(SFX, n + '.wav')
        if not os.path.exists(d):
            shutil.copyfile(os.path.join(EP2SFX, src + '.wav'), d)
    k = key()
    redo = sys.argv[sys.argv.index('--redo') + 1:] if '--redo' in sys.argv else []
    for n in LIB:
        if n in redo or not os.path.exists(os.path.join(SFX, n + '.wav')):
            try:
                gen(n, k)
            except Exception as e:
                print(f'{n}: FAILED {e}', flush=True)
    for n in WATER:
        if n in redo or not os.path.exists(os.path.join(SFX, n + '.wav')):
            try:
                gen_water(n, k)
            except Exception as e:
                print(f'{n}: FAILED {e}', flush=True)
    del k
    manifest()


if __name__ == '__main__':
    main()
