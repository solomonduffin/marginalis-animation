# Sound

The whole film has a soundtrack: 19 cue files, 518 sounds, mixed by a script and tied to the edit. Times follow docs/SCRIPT.md, not finished pictures; only 13 has been moved to match its scene code so far. **Nobody has listened to it yet.** It was checked with meters, onset times, pitch measurements and spectrograms. Those say it is in time, in tune and at the right level. They cannot say whether it is beautiful.

## The five ideas
1. **One key.** Home is G, with D. The light in 09 slides from G up to B flat, and 10 and 11 stay there with the pipes. The choir in 12 opens on G again and brings us back; 13 rests on its neighbours C and F, and from 14 to the end it is home.
2. **One tune, never finished.** The Fool's tune is "Santa Maria, Strela do Dia" (13th century). It keeps being cut before its last note: by the fall in 02, by the wood in 03, by the bad thought in 04, by the open hand in 07. The Geometer plays it in pure sines and stops on the same hanging note. It reaches its end for the first time in 17, when the red comes back, on one plucked string.
3. **The bell is that last note.** The Marotte's bell is a D, the note the tune is always waiting for. One recipe (`syn:bell`), never changed in pitch or length.
4. **The perfect circle is one sound** (`syn:circle`): four gliding tones that lock into an exact fifth, with no beating left. 04, the three miracles in 05, too large in 09, and in 16 it turns out to be the Geometer's eye. The ragged hole in 17 and the finished border in 18 use the same sound drawn by hand: it wobbles and never locks.
5. **The page has echo, the outsiders have none.** Paper things sound in rooms, caves and air. Things from outside are dry and exact.

## Scene by scene
| | Idea |
|---|---|
| 01 | A candle, two clasps, leather. Larks are heard before the valley is seen. |
| 02 | The tune's first note is the Fool's first step (11.5). The band stops dead on the trip. Then a snail, in the quiet. |
| 03 | The wood swallows the music. The owl makes the cock's head turn before the Fool does. Two bells mean no. |
| 04 | Plainchant under the roots; half a second of nothing at the touch; the circle closes at 13.0. At 16.3, a third of a second of something dry and wrong. |
| 05 | Village dance, full band. It stops when they kneel. The crown goes on in near silence, and one bell is not noticed. |
| 06 | The same dance forced on to a grid of 0.625 s. Funny until the band sticks on two beats. A flower snaps. |
| 07 | Four-part organum all the way up; four notes of tenderness; the hand opens and only wind and a bell are left. |
| 08 | Marching. The whole city stops for the gilding, then starts again as if nothing had happened. |
| 09 | Wheels, a gong, the circle that is too big. It closes: silence. A tiny puncture: silence. Then the light. |
| 10 | One rabbit sniffs. Then everybody. The Marotte's hops cut through the band. |
| 11 | Carnival piper and four gags, one at a time. He runs out of breath when the sun comes. |
| 12 | Shawm and slow drums, a screenfold, wings; hard stop at 12.0; one gong at half speed, and a choir that opens from one note to all of them. |
| 13 | Dufay, no low notes at all. The angel offers the first notes of the tune, the compass answers. |
| 14 | A wind harp and a floor that drops away. After all that weight, the tiny scrape at 16.4. |
| 15 | Wide air. The valley's larks and tune, slowed until they are strange. Ten folds, each shorter than the last. |
| 16 | Points, waves, surfaces, a presence. Three measurements. The tune in whole-number ratios. One full stop. |
| 17 | A breath of air and nothing else from 10 to 15. One small bell. |
| 18 | Each stitch is pulled to the next note of the tune and it hangs; an awkward silence; the thread runs on and the band comes back with the high flute. Its last D falls at 27.0 to 27.5. |
| 19 | The pinhole whistles until the snail sits on it. Pages, boards, clasps, a puff. One bell. |

## The silences
They are protected in the cue files: a `mute` cue stops everything, echoes included, and a `hold` cue makes the report complain if anything is ever louder there.

| Where | Length | Level |
|---|---|---|
| 08, after the gilding, 9.4 | 0.6 s | nothing |
| 09, when the ring closes, 12.0 | 1.0 s | nothing |
| 09, before the light, 14.7 | 1.3 s | nothing |
| 12, when they turn away, 12.0 | 1.0 s | nothing |
| 16, after the full stop, 29.9 | 1.0 s | nothing |
| 17, the long hold, 10 to 15 | 5 s | a breath of air at about -52 dB, so it does not sound like a fault |

## Measurements
<!-- measured start -->
Written by the last full mix; the long version is out/audio/report.txt.

| | |
|---|---|
| Loudness of the whole film | -16.0 LUFS |
| True peak | -1.15 dBTP, and -1.15 dBTP after AAC encoding |
| Music, while sounding | -17.9 LUFS |
| Effects, while sounding | -20.0 LUFS |
| Beds, while sounding | -30.1 LUFS |
| Cues | 913, none failed |
| Unplanned holes | none |
<!-- measured end -->

## What a person should listen to first
1. **The bell** (17, 15.0). Everything hangs on it: is it small and warm, or thin?
2. **06, the grid** (1.9 to 15.0). Chopped dance music can sound clever or simply broken.
3. **04 and 09, the circle.** Glass, or an organ exercise?
4. **07, Perotin**, lowered by three quarters of a semitone, with tools over it. Are the singers still beautiful, and are the masons in their way?
5. **13, Dufay**, the calm centre, and the four sine notes of the little angel at 11.7. Cut those if they are too sweet.
6. **12, the choir cluster** (13.6 to 23.8). It must be awe, not horror film.
7. **10, demons and cat.** The effects are old library recordings and may sound like a cartoon.
8. **18, the join at 9.0**, from plucked string to full band.
9. **Voices.** The crowds in 05, 08, 11 and 14 are supposed to be murmur, but a word of English could be hiding in them. The film has no words.
10. **Low notes on small speakers.** The sub drops in 09, 12 and 14 will not exist on a laptop. With everything below 150 Hz removed the film loses 0.9 dB overall, and about 2 dB in 02, 14 and 15.

## Known weak spots
- Snail, footsteps, needle, vine, puncture and vellum are synthetic. They are in time and distinct from each other, but a real sponge, card and needle recorded at a desk would be better.
- The marching is one 11 second recording cut into steps.
- 10 and 11 are the loudest and densest scenes. If the picture is as busy as the sound, take the swords and the second bagpipe out first.
- The two pipers were recorded outdoors with people around them.
- `sfx_demons_scream` is titled "for Sinbad" and `drone_ominous_storm` mentions Paramount. The archive offers both as CC0, but if anyone doubts that, both are easy to replace.
- The last bell has one second before the film ends. Two more seconds of black would let it ring.
- Wikimedia Commons gave one more file (`bell_sleigh`, not used yet) and then asked for a 10 minute pause, so I stopped. Still missing from research/sound_pending.jsonl: `bell_tiny_jingles`, `bell_15cm_strikes`, `vox_deep_hum`, `vox_dies_irae`, `drone_ghostly_voices`, `inst_hurdy_gurdy_doodle`, `mus_douce_dame_jolie_solo`, `vox_puer_natus`, `vox_santa_maria_strela`, `amb_bells_and_birds`, `bell_death_knell`, `vox_veni_sancte_spiritus`. Nothing in the mix waits for them.
- Music and effects sit about 2.5 dB and 1.5 dB above the levels asked for (-20 and -22). At those levels the sum would be near -18, not -16.
- A limiter holds down the hardest knocks, by 6.5 dB at most (08 at 1.2, 10 at 3.0, 06 around 12). If those sound flat, lower the knock, not the ceiling.
- Six quiet sounds are partly covered by others; `--check` lists them. The one that matters is the compass point in 09 at 5.0.

## Working with it
    python audio/mix.py              mixes the film, writes out/audio/mix.wav, stems and report.txt
    python audio/mix.py --check      also lists cues that are buried under others
    python audio/mix.py --only s09   one scene, to out/audio/s09.wav
    python audio/mix.py --credits    rewrites the lists at the end of this page
    python audio/look.py spec|on|key|tune|beat NAME   look at any sound

- To retime a scene, change `t` in audio/cues/sNN.json. `t` counts from the scene's start, so moving scenes or changing lengths in edit/film.json needs nothing here.
- `"hit"` says which second of a recording must land on `t`. Keep it when you change `in`.
- 02: the tune starts on the Fool's entrance because file second 14.78 is at 11.50. If the entrance moves, move the music cues at -0.52 and 1.88 by the same amount, and cut the second one where the fall is.
- 06 runs on a grid of 0.625 s, which is 15 frames and exactly 5 poses. The catalogue's 0.615 s came from the marching recording; it fits neither the frames nor the poses, so I slowed the march by 1.6 percent. Snaps in the picture belong on multiples of 0.625.
- 18: the band enters at 9.0 and its second verse closes at 28.1. If the thread starts elsewhere, move the band with it.

## Credits
The film is CC BY-NC-SA 4.0, which all of these allow.

<!-- credits start -->
**Must be credited (10).**

| Recording | By | Licence | Source | File | Scenes |
|---|---|---|---|---|---|
| Desert Resonator aeolian harp | Steven Rowell (radio aporee) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/aporee_13090_15320) | `drone_aeolian_harp` | 14 |
| Cycles 08 | Marc Egea | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/016MarcEgea_cycles) | `drone_egea_cycle08` | 16 |
| Waterphone and boats, river IJssel | Justin Bennett (radio aporee) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/aporee_40696_46468) | `drone_waterphone_river` | 15 |
| Branle du chandelier, Le maitre de maison, Branle des chevaux | Alerions | CC BY-NC-SA 2.0 FR | [Internet Archive](https://archive.org/details/jamendo-129024) | `mus_branle_chandelier_chevaux` | 05, 06 |
| Santa Maria, Strela do Dia (CSM 100) | Jaime Heras | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/jamendo-498919) | `mus_strela_do_dia` | 02, 15, 18 |
| skylark singing from post | david m (radio aporee) | CC BY 3.0 | [Internet Archive](https://archive.org/details/aporee_60707_69766) | `sfx_skylark_malton` | 01, 02, 05, 15, 18 |
| Alma Redemptoris, plainchant, solemn tone | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_alma_redemptoris_plainchant` | 04 |
| Ave Regina caelorum, Guillaume Dufay | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_dufay_ave_regina` | 04, 12, 13, 18 |
| Sanctus, Messe de Nostre Dame, Guillaume de Machaut | Proyecto Machaut | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/ProyectoMachaut_Sanctus) | `vox_machaut_sanctus` | 12 |
| Deus misertus hominis (fragment), organum a 4, Notre Dame school | Auramundi (uploader) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/auramundiDeus_misertus_fragm) | `vox_perotin_deus_misertus` | 07 |

**No credit required, thanked anyway (70 recordings).** Pages and titles are in research/sources/sound.jsonl.

| By | Licence | Files |
|---|---|---|
| USC Cinematic Arts / Sunset Editorial sound effects library | CC0 1.0 | `amb_birdsong_a`, `amb_crowd_applause`, `amb_crowd_low_murmur`, `amb_crowd_oohs_ahs`, `amb_crowd_outdoor`, `amb_crowd_screams`, `amb_crowd_whispers`, `amb_crowd_whispers_surreal`, `amb_wind_changing_tones`, `amb_wind_desolate`, `amb_wind_in_trees`, `amb_wind_singing`, `amb_wind_slow_howl`, `amb_wind_tonal`, `amb_wind_voices`, `bell_glass`, `bell_many_church`, `drone_low_rumble`, `drone_ominous_storm`, `perc_gong_crescendo`, `perc_gong_hit`, `sfx_battering_ram`, `sfx_battle_swords`, `sfx_blacksmith_anvil`, `sfx_cat_meows`, `sfx_children_laughing`, `sfx_chisel_mallet`, `sfx_cow_horn`, `sfx_creature_chatter`, `sfx_demons_scream`, `sfx_fire_kindling`, `sfx_giant_wings`, `sfx_hammer_nails`, `sfx_heavy_cloth_shake`, `sfx_heavy_leather_wood`, `sfx_horse_gallop_bridle`, `sfx_horse_harness_bells`, `sfx_large_rock_rolls`, `sfx_large_wood_set_down`, `sfx_light_rockslide`, `sfx_marching_slow`, `sfx_meadowlark`, `sfx_owl`, `sfx_pages_turning`, `sfx_paper_heavy_crumple`, `sfx_paper_rattling`, `sfx_paper_rips`, `sfx_raven_scolding`, `sfx_river_gentle`, `sfx_rooster`, `sfx_sheep_bells`, `sfx_sheet_movement`, `sfx_stone_on_stone`, `sfx_thunder_distant`, `sfx_thunder_long_ring`, `sfx_torch`, `sfx_very_large_door_creaks`, `sfx_water_against_wood`, `sfx_wings_cloth`, `sfx_wood_creaks_light`, `sfx_wood_pulley` |
| Frank Schulte (radio aporee) | Public domain (uploader mark) | `bell_village_bastendorf`, `perc_palermo_procession_drums` |
| Jean-Francois Cavro (radio aporee) | Public domain (uploader mark) | `mus_bagpipe_carnival`, `mus_biniou_bombarde` |
| Keith and Elena Johnson | CC0 1.0 | `drone_singing_bowl_e` |
| Daniel Helman | Public domain (uploader mark) | `inst_shawm_handmade` |
| andy (radio aporee) | Public domain (uploader mark) | `perc_jack_in_the_green_drums` |
| Pixelmaniac pictures (leave a reply) | Public domain | `sfx_growing_plants_squelch` |
| Justin Bennett (radio aporee) | Public domain (uploader mark) | `sfx_river_lowther` |
<!-- credits end -->
