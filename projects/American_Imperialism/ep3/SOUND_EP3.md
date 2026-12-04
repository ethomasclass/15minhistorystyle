# Ep 3 "The Road to China": ambience and sound effects, per 3D shot

Built the Ep 2 way: library `sfx/` (made by `tools/sfx_gen3.py`, manifest `sfx/SFX_MANIFEST.md`), laid by
`tools/sfx_bed3.py` on the rough cut's own shot list (`ep3_roughcut_v1_shots.csv`). Log: `tools/NOTES_sound.md`.

**Rules kept:** ambience only under 3D shots, cut at exact length with 0.4 s fades (a 3D mask is multiplied over the
whole bed track); nothing under desk, quote, map, term, brand, slate or black. Every prompt is period-true (no engines,
motors, horns or modern sounds). Violence stays where the script puts it: one rifle crack on N4's flash, far pops in N5
only, far cannon in M3; no screams, no close gunfire anywhere. **Music is Ellis's call:** the Kawit brass march (K2, K4,
K6) is left to him; only the crowd, the band tuning and the cheer are in the beds.

**Levels (as mixed in v1):** narration -18.1 LUFS (as the cut has it, untouched). Each shot's main bed layer at
voice - 13 LU (**-31.1 LUFS**), extra layers 2-16 dB below it; crowd beds 2-3 dB lower (speech-like murmur masks the
voice). Each loop's spikes are levelled first (100 ms level capped at median + 6 dB), then highpass 90 Hz + light
compression; beds ducked 4 dB while the voice talks (draft_cut's envelope: word gaps under 0.45 s bridged, 120 ms
look-ahead, 150 ms down / 700 ms up). The bed stem measures -32.0 LUFS (gated, over the 3D spans). Hits on their own
track, ducked 3 dB: the opening sting -17 LUFS, the close bell -30, the bell across the square -33 (ch 10: -34.5), the
strike on the cut to black -24 (no voice there), the map strike -27, the rifle -26, the coal throw -27. In the phone band
the bell sits ~5 dB under the voice before the duck (~8 dB after); at first it was 3 dB OVER the voice.

**Phone check (300 Hz-5 kHz, v1):** voice -24.5 dB while talking; beds 22.0 dB under it, 23.0 dB under in pauses;
tightest seconds 6-7 dB (0:08 the 2018 crowd, 2:43 the Kawit cheer). Mix -18.4 LUFS integrated.

Key: **BED** (loops; first = main layer) · *spot* (one-shot at a clip time) · **HIT** (synced to frames, own track).
Clip times are seconds from the clip's frame 0 (handles included), from the render repo's `*_edit.py` beat tables.

## Water (rebuilt for Ellis's note: "too close and splashy ... a bathtub")

No Ep 1/2 water is reused (`harbor_night_loop`, `hills_surf_loop` had close laps / rowboat knocks). The three Ep 3 water
beds are new: each is two 30 s ElevenLabs takes prompted "distant, open air, wide, gentle swell, no close splashes",
joined into a 52 s seamless loop, then (`sfx_gen3.py water()`): low-pass ~5-5.5 kHz on the close detail; a dark/bright
blend riding a slow LFO (the filter moving); swells of +-2-3 dB on 7 and 10 s cycles; a slow stereo drift; a short
outdoor reflection (37 / 61 ms, low), not a room. Each take gets a "splash score" (high-band peak-to-median) logged in
NOTES_sound.md; takes that read like a sink are regenerated.

| Bed | Shots | Character |
|---|---|---|
| `bay_open_swell_loop` | Manila Bay MB1/MB2, Kawit K0 and K4's bay, Hong Kong (low) | open bay: wide swell, far shore wash, wind, far gulls |
| `harbor_hull_loop` | Hong Kong HK1, coaling CS1/CS2 (under the coaling layer) | harbor: soft laps on a hull further back, rigging, far harbor life |
| `beach_wash_loop` | Balangiga beach (arrive10, beach10), the 1901 dawn (low), Samar S1 (far surf) | slow wave wash on sand with a long tail |
| (the moat) | ch 9 W1-W4 | almost no water: `bay_open_swell_loop` at -16 dB under the wall wind, a faint ripple only |

## Ch 1 The Bell (cold open)

| Shot | BED | spots | HITS |
|---|---|---|---|
| black 0:00 | (none) | | **the sting**: one deep strike, long ring (`bell_deep_sting_spot`) |
| bell2018 | `crowd2018_roof_loop` -2, breeze -10 | *pigeons take off* on the first strike (G 49) | bell, close, on master-clock G 49, 58, 68, 85, 100, 116, 132 |
| crowd2018 | crowd, breeze -10 | | bell, across the square, G 147-256 |
| slip_2018 (the wipe) | crowd **drains out** over the 3 s, dawn village **comes up** | | bell, close, G 272-334 (334 = the wipe frame, a strike) |
| slip_1901 | `bal_dawn_village_loop` (rooster, birds), beach wash -9 | | bell, close, G 350-506 |
| breakfast | dawn + beach + `breakfast_camp_loop` -5 (tin cups, low talk) | | bell, across the square, G 522-646 |
| black (1.5 s) | (none) | | **the strike on the cut** (G 662), full ring-out |
| belfry_empty | `belfry_wind_loop` (wind in stone arches, a loose rope knock) | | none: the bells are gone |

Strike sides alternate (one side 1.5 % lower in pitch); strength follows the logged clapper speed; each ring is cut
1.2 s after the next strike, the last one before a cut rings out.

## Ch 3 The Ally

| Shot | BED | spots |
|---|---|---|
| kawit_k0 | `village_morning_loop` (roosters, carabao bell), open bay -6 | |
| ch3_hk1 Hong Kong | `harbor_hull_loop`, open bay -6 (no steam engine: no engines rule) | |
| kawit_k1 | `kawit_yard_crowd_loop` (crowd, band tuning, no tune), breeze -10 | *town church bell, far* 1.6 s |
| kawit_k2 | yard crowd, cheer swell -12, flag -12 | *cheer* on the raise (2.0 s; raise 1.92) |
| kawit_k4 | yard crowd, then from `find_bay` 4.33 s **the bay** (open swell) with the crowd -9 | |
| ch3_m1 | `paddy_cicadas_loop` (cicadas, egrets) | *bugle, far* 3.0 s |
| ch3_m2 | breeze, flag -4 | *sentry boots on stone* 2.0 s |
| ch3_m3 | breeze, cicadas -8 | *far naval cannon x3* from 2.2 s, *the fort's one answer* 5.9 s (far, a delay after the flash) |
| ch3_m4 | breeze -2, cicadas -10 ("silence after the booms") | |
| ch3_m5 | `march_boots_loop`, cicadas -4 | |

## Ch 4-5 Stepping Stones, Keep Them?

| Shot | BED | spots / HITS |
|---|---|---|
| ch45_cs1, cs2 | `coaling_pier_loop` (baskets thump, coal pours, calls, gulls), harbor -4 | *ship's bell, far* (cs1). The tip (5.67 s) is past the cut's out-point, so no tip hit |
| ch45_sh1 | `stokehold_furnace_loop` (firebox roar, shovel scrape) | **HIT** coal throw on the throw (2.08 s) |
| ch45_mb1 | open bay, `halyards_slap_loop` -6 | *ship's bell, far* 3.0 s |
| ch45_mb2 | open bay, halyards -6 | *one far bugle* (the German ship) 3.6 s |

## Ch 6-7 The Anti-Imperialists, The First Shot

| Shot | BED | spots / HITS |
|---|---|---|
| ch67_b1, b2 Faneuil | `hall_meeting_loop` (far orator, murmur, chairs, applause ripple) | *leaflet rustle* (b2 3.0 s) |
| ch67_s1, s3 Senate | `senate_chamber_loop` (hollow room, far clerk, papers, a door) | *gavel tap* (s1 1.4 s). S4's cut to black cuts the bed (the 3D mask) |
| ch67_n1 | `night_tent_crickets_loop` (crickets + the lantern hiss), frogs -6 | *boots shift* (5.2 s) |
| ch67_n2 | crickets, frogs | *footsteps far on dry earth* 1.0 s |
| ch67_n3 | crickets, frogs | the crickets **dip 12 dB** for 0.9 s on the call (2.04 s) |
| ch67_n4 | crickets, frogs | **HIT** one rifle crack on the flash (1.80 s), -26 LUFS |
| ch67_n5 | crickets, frogs, `battle_far_loop` +2 (far pops only, a long rumble) | |

## Ch 8 The War Nobody Named

| Shot | BED | spots |
|---|---|---|
| ch8_a1, a2 trench | `bamboo_wind_loop` (wind, stalks knocking, a far crow) | *church bell, far* on frame 120 (a1) |
| ch8_bv village (one clip) | before the flash (clip < 8.0 s): `village_morning_loop`; after: `open_wind_loop` + embers -3 | *carabao* 4.6 s (if shown) |
| ch8_b3 | `embers_smoulder_loop`, wind -6 | |
| ch8_c1, c1b, c2 Igbaras | crickets (+ lantern hiss) | *horse shifts* (c1 3.5 s); c2 *one faint drip* every 2 s from frame 30, low |
| ch8_c3 | `dawn_birds_loop`, roosters -6 | |

## Ch 9 The Siege

| Shot | BED | spots |
|---|---|---|
| ch9_w1, w2 | `wall_wind_dusk_loop` (wind on the wall, far dog, far city), the moat ripple -16 | *bugle, far* (w1 2.4 s); no shots |
| ch9_w3 | wall wind, `relief_column_loop` -1 (drums, bugle, boots, cheering below), ripple -16 | |
| ch9_w4 | wall wind, relief column -8 (distant, swelling), ripple -16 | *paper creak* at the door (0.9 s) |

## Ch 10 Back to Balangiga

| Shot | BED | spots / HITS |
|---|---|---|
| ex_samar_dive (map) | none | **HIT** the single deep strike over the map (script's transition), -24 LUFS |
| arrive10, beach10 | `beach_wash_loop`, breeze -8 | |
| tents10 | breeze, flag rope tapping -6, beach -10 | |
| sweep10 | `broom_sweep_loop`, breeze -6 | |
| breakfast10 | the ch 1 dawn + breakfast beds | **HITS** bell across the square from mp4 frame 256 (232 + 24 handle), the master clock's spacing |
| forest10 | dawn bed | *conch shells, far* 1.1 s; the bell keeps ringing to the black, last strike rings out into it |
| black (5 s) | none | |
| after10 | `embers_smoulder_loop`, wind -6 | *bugle, far* 2.2 s |
| lower10 | `belfry_wind_loop`, `rope_block_creak_loop` -2 | *the lip knocks once on stone, no ring* 4.2 s |

## Ch 11 The Howling Wilderness

| Shot | BED | spots |
|---|---|---|
| ch1011_line, pass | `cart_road_loop` (cart wheels, carabao grunt, families walking), cicadas -5 | *carabao* (line 3.0 s), *paper* (the pass, 4.0 s) |
| ch1011_dusk | `zone_dusk_loop` (low voices, cooking fires, a baby far off), crowded town -8, crickets -10 | *coughing* 2.4 s |

## Ch 12 He Has, We Have

| Shot | BED | spots |
|---|---|---|
| ch12_door | `horses_harness_loop` (snorts, harness, wagon creak), crickets -8 | *horse shifts* 2.0 s |
| ch12_lower | `straw_lantern_room_loop`, rope through the block -1 | *bell bumps the joists, no ring* 5.8 s |
| ch12_samar12 | embers, wind -4, far surf -12 (silence otherwise) | |

## Ch 15

| Shot | BED | spots |
|---|---|---|
| kawit_k6_ch15 | yard crowd, cheer swell -12, flag -12 | *cheer* 0.6 s. The march: Ellis's music choice |

## Not covered / open

- Ch 15 opener (Balangiga 2018 evening) is a slate in v1: when it lands, use `crowd2018_roof_loop` at -12 under
  `belfry_wind_loop`-style quiet wind, no bells.
- Not in the v1 cut: CS2's tip, K3, K5's hold, ch 8 A3, B7b, the crack's right half (2D `crack.mp4`), ch 12 A3.
- Spot times marked from beat tables; lower10's knock and ch12_lower's bump are placed by eye on the plan (no logged beat).
