"""Ep 4 sound library -> ep4/sfx/ (Dec 12, 2026). Same method as ep3/tools/sfx_gen3.py (imported, not edited): REUSE copies
Ep 2/3 files, LIB = one ElevenLabs sound-effects generation each, WATER = two takes rebuilt for distance and movement.
  python -X utf8 tools/sfx_gen4.py [--redo NAME ...] | --manifest
The key is read by sfx_gen3.key() from ep1/.env and only ever goes into the request header."""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'ep3', 'tools'))
import sfx_gen3 as G  # noqa: E402
EP4 = os.path.abspath(os.path.join(HERE, '..'))
G.SFX, G.RAW = os.path.join(EP4, 'sfx'), os.path.join(EP4, 'sfx', 'raw')
E3 = os.path.join(EP4, '..', 'ep3', 'sfx')
N = 'no music, no speech you can understand, no modern sounds'
REUSE = ('bay_open_swell_loop harbor_hull_loop beach_wash_loop tropic_breeze_loop flag_rope_loop village_morning_loop crowd_guarded_town_loop '
         'stokehold_furnace_loop coal_throw_spot halyards_slap_loop open_wind_loop cannon_far_spot cannon_answer_spot battle_far_loop march_boots_loop '
         'church_bell_far_spot ships_bell_far_spot horses_harness_loop kawit_yard_crowd_loop kawit_cheer_spot night_tent_crickets_loop '
         'paddy_frogs_evening_loop zone_dusk_loop bugle_far_spot paper_rustle_spot rally_crowd_loop belfry_wind_loop coaling_pier_loop').split()
G.LIB = {
    'boots_corridor_spot': (9, False, 0.6, 'One man in heavy leather boots walking steadily closer along a long stone corridor, slow even footsteps with '
                            'a natural hallway echo, getting nearer, ' + N, 's11 black + s11_01'),
    'debate_door_loop': (22, True, 0.45, 'A heated parliamentary debate in French heard muffled through thick closed wooden doors, one male speaker raised '
                         'over a murmur of many men, early 1900s hall, indistinct, ' + N, 's11 black, s11_01, s11_02'),
    'chamber_murmur_loop': (22, True, 0.45, 'Inside a large wooden legislative chamber, about a hundred men murmuring uneasily and falling quiet, chairs '
                            'creaking, papers, a warm room with open shutters and birds outside, indistinct, ' + N, 's11_03, 04'),
    'chamber_empty_loop': (24, True, 0.45, 'An empty wooden hall in the tropics with closed shutters: a steady soft airy room hush, a shutter creaking in a light breeze, '
                           'birds singing outside the windows and a far street, calm, clearly audible, ' + N, 's11_05-12, 14, 16'),
    'pen_stops_spot': (4, False, 0.6, 'A steel nib pen scratching quickly on paper in a quiet room, then stopping abruptly, silence, ' + N, 's11_06'),
    'chairs_leave_spot': (8, False, 0.5, 'Many wooden chairs scraping back in a large hall and many men walking out slowly with leather shoes on a wooden '
                          'floor, subdued, no talking, ' + N, 's11_08'),
    'doors_shut_spot': (5, False, 0.6, 'Two big heavy wooden double doors swinging shut with a deep boom in a hall, then one iron latch dropping, short '
                        'echo, ' + N, 's11_10/11'),
    'bow_slam_spot': (7, False, 0.55, 'The steel bow of a large old warship plunging into a heavy ocean swell, a deep hollow boom, a long heavy wash of '
                      'water pouring off the deck, a steel groan, heard from a distance, ' + N, 's01_01'),
    'rigging_gale_loop': (24, True, 0.45, 'A gale howling through the rigging and wires of an old steel warship high on the mast, a low roar with a '
                          'whistling edge rising and falling, ' + N, 's01_01, 03, 04'),
    'havana_hush_loop': (22, True, 0.45, 'A very large outdoor crowd in a sunny plaza standing in respectful near silence, soft rustle, a few coughs, '
                         'palms in a breeze, a rope tapping a flagpole, ' + N, 's02_01'),
    'havana_cheer_spot': (11, False, 0.5, 'A huge outdoor crowd in a city plaza bursting into a joyful roar of cheering, and several church bells starting '
                          'to ring one after another in the distance, ' + N, 's02_02/03'),
    'colon_night_loop': (24, True, 0.45, 'Tropical harbor town at night in light drizzle: tree frogs, soft rain on a tin roof, a low murmur of tired men '
                         'sitting outdoors, one cough, calm, ' + N, 's03'),
    'culebra_works_loop': (26, True, 0.45, 'A vast canyon excavation around 1910 heard from the rim: several steam shovels chuffing and clanking, dirt '
                           'trains rolling on rails, rock drills rattling far away, workmen far below, wide open air echo, ' + N, 's04'),
    'dynamite_far_spot': (8, False, 0.55, 'A distant dynamite blast in a wide rocky canyon, one deep thud, then a long rolling echo and pebbles '
                          'falling, ' + N, 's04_03'),
    'earth_slide_spot': (7, False, 0.55, 'A heavy landslide of wet earth and rocks slumping slowly down a slope, a low rumble, stones tumbling, heard from '
                         'a distance, ' + N, 's04_04'),
    'pay_line_loop': (22, True, 0.45, 'A long line of working men waiting outdoors in the late afternoon, low relaxed murmur, boots shifting on gravel, '
                      'coins being counted on a metal counter nearby, a steam engine idling far off, ' + N, 's05_01/02'),
    'locks_crowd_loop': (24, True, 0.45, 'A crowd lining the concrete walls of a huge canal lock in 1914, quiet excited murmur spread wide outdoors, a small '
                         'electric locomotive whirring slowly on rails, water draining deep far below, gulls, ' + N, 's06_01-05'),
    'gates_open_spot': (8, False, 0.55, 'Two enormous steel lock gates slowly swinging open, a deep low mechanical hum and groan, water stirring far '
                        'below, ' + N, 's06_03'),
    'ship_whistle_far_spot': (7, False, 0.55, 'One long deep steam whistle blast from an old steamship across a wide valley, with a long echo, ' + N, 's06_04, s6b_04'),
    'locks_1999_loop': (24, True, 0.45, 'Canal lock at noon in 1999: a huge container ship sliding past slowly with a low engine throb, electric mules '
                        'whirring, a big happy outdoor crowd waiting, flags in the wind, no music, no speech you can understand', 's06_06/07'),
    'crowd_1999_cheer_spot': (9, False, 0.5, 'A large outdoor crowd cheering and applauding with joy, whistles, a warm long cheer, no music, no speech you '
                              'can understand', 's06_07'),
    'loco_start_spot': (8, False, 0.55, 'An old narrow gauge steam train: a short whistle, couplers clanking down the train one after another, slow heavy '
                        'exhaust beats beginning, ' + N, 's07_03'),
    'truck_column_loop': (24, True, 0.45, 'A long column of 1916 army trucks grinding slowly across a desert in low gear, old engines, wooden beds '
                          'rattling, heard from a few hundred metres away, dry wind, ' + N, 's09_01/02'),
    'biplane_pass_spot': (9, False, 0.55, 'A 1915 biplane with a single rotary piston engine flying over at low height and passing away into the distance, '
                          'open desert, ' + N, 's09_03'),
    'biplane_far_loop': (20, True, 0.45, 'A single small 1915 biplane engine droning very far away in a huge empty desert sky, thin and lonely, light dry '
                         'wind, ' + N, 's09_04'),
    'mosquito_pass_spot': (8, False, 0.6, 'A single mosquito flying past close to one ear, thin high whine with Doppler, no other sounds',
                           'desk_mosquito (master v2)'),
}
W = 'distant, wide open air, no close splashes, no dripping, no engines, no voices, no music'
G.WATER = {
    'storm_sea_loop': (['A heavy grey ocean swell in a gale heard from the high bridge of a large ship: long deep rolling waves far below, wide roar of '
                        'wind and sea, slow and powerful, ' + W,
                        'Stormy open ocean in a strait between mountains, long heavy swells rolling past, wind over the water, deep and wide, ' + W],
                       5600, 3.5, 's01_01, 03'),
}


def main():
    os.makedirs(G.RAW, exist_ok=True)
    for n in REUSE:
        d = os.path.join(G.SFX, n + '.wav')
        if not os.path.exists(d):
            shutil.copyfile(os.path.join(E3, n + '.wav'), d)
    redo = sys.argv[sys.argv.index('--redo') + 1:] if '--redo' in sys.argv else []
    if '--manifest' not in sys.argv:
        k = G.key()
        for lib, fn in ((G.LIB, G.gen), (G.WATER, G.gen_water)):
            for n in lib:
                if n in redo or not os.path.exists(os.path.join(G.SFX, n + '.wav')):
                    try:
                        fn(n, k)
                    except Exception as e:
                        print(f'{n}: FAILED {e}', flush=True)
        del k
    L = ['# Ep 4 sound library', '', 'Made by `tools/sfx_gen4.py` (method: Ep 3 `sfx_gen3.py`); laid by `tools/sfx_bed4.py`. Audio stays out of git.', '',
         'Copied from Ep 3: ' + ', '.join(f'`{n}`' for n in REUSE) + '.', '', '| File | Used in | Prompt |', '|---|---|---|']
    L += [f'| `{n}` | {v[4]} | {v[3]} |' for n, v in G.LIB.items()] + [f'| `{n}` (water, two takes rebuilt) | {v[3]} | {v[0][0]} / {v[0][1]} |' for n, v in G.WATER.items()]
    open(os.path.join(G.SFX, 'SFX_MANIFEST.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
