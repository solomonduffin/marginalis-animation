# Sound

The whole film has a soundtrack: one cue table per scene, about 980 sounds, mixed by a script and tied to the edit. Times follow the finished pictures: each builder's list in scenes/sNN/NOTES.md, checked here and there against the frames. **Nobody has listened to it yet.** It was checked with meters, a matched filter, spectrograms and contact sheets. Those say it is in time and at the right level. They cannot say whether it is beautiful.

## The five ideas
1. **One key.** Home is G, with D. The light in 09 slides from G up to B flat, and 10 and 11 stay there with the pipes. The gong in 12 (19.05) is G again and brings us back.
2. **One tune, never finished.** The Fool's tune is "Santa Maria, Strela do Dia" (13th century). It keeps being cut before its last note: by the fall in 02, by the owl in 03, by the laugh in 04, by the open hand in 07, by the full stop in 16. In 17 it reaches its end for the first time, at 23.9, when he opens his eyes with the Marotte in his arms. In 18 the band finishes it too, as the poet smells the flower (26.7 in the new cut, 24.7 in the old).
3. **The bell is that last note.** The Marotte's bell is a D, the note the tune is always waiting for. One recipe (`syn:bell`), never changed in pitch or length.
4. **The perfect circle is one sound** (`syn:circle`): four gliding tones that lock into an exact fifth. 04, the miracles in 05, too large in 09, and in 16 it turns out to be the Geometer's eye. In 17 and 18 it is drawn by hand: it wobbles and never locks.
5. **The page has echo, the outsiders have none.** Paper things sound in rooms, stone and air. Things from outside are dry and exact.

**No words.** Singers and crowds are taken from recordings, but a filter removes the words: for singers the mouth shapes are flattened and everything quicker than about 0.17 s is dissolved; crowds are cut into 0.21 s pieces, each turned round on the spot. It is applied automatically to every `vox_*` and crowd file (`nowords` in audio/dsp.py).

## Scene by scene
| | Idea |
|---|---|
| 01 | A candle, two clasps, leather, three leaves. Larks are heard before the valley is seen. |
| 02 | Only the drone of the song, until the digger sees the pig in his cap. Then somebody behind the house has a tune; it opens as the Fool looks round the corner and is cut when he trips. |
| 03 | The wood swallows the music. It hangs on its last note but one when the owl calls. Two bells mean no. |
| 04 | A hum far under the roots; half a second of nothing at the touch; the circle closes at 10.45. At 16.1, half a second of something dry and wrong. |
| 05 | Village dance, full band. It stops dead on the flash. The crown drops over his eyes with a dull thud; the big chord waits until he pushes it up. |
| 06 | The same dance forced on to a grid of 0.625 s. Funny until the band sticks on two beats. A flower snaps. |
| 07 | Four-part organum all the way up. It holds back while the man in the wheel is out of breath. Two notes of tenderness; then a clunk, and a long fall. |
| 08 | A parade, three steps a second. The whole city stops for the gilding, then goes on as if nothing had happened. |
| 09 | Paper wheels, a gong, the circle that is too big. It closes: silence. A tiny puncture: silence. Then the page tears. |
| 10 | One rabbit. Then everybody. The Marotte's hops cut through the band. The snail slides over the cut without stopping. |
| 11 | Carnival piper and four gags, one at a time. He runs out of breath when the sun comes. |
| 12 | Shawm and slow drums, one more instrument for each people; hard stop at 12.0; one dry flap as all the paper turns; a held breath; at 19.05 one gong stroke at half speed and a choir that opens like a fan. |
| 13 | Dufay without his words, no low notes. Twelve small glass notes as the angels join hands. A tone a third of a semitone too high pulls him away. |
| 14 | A wind harp and a floor that drops away. After all that weight, one tiny scrape. |
| 15 | Wide air. The valley's larks and tune, slowed until they are strange. Paper folds in two waves, a silence, then smaller and faster until nothing is left. |
| 16 | Points, waves, surfaces, a breath, a presence. The tune in whole-number ratios. One full stop. |
| 17 | A breath of air and nothing else from 10 to 15. One small bell. |
| 18 | Corks, twenty pricks of a needle, three groans, a twang; an awkward silence with a cough. The thread runs and the band comes back with the high flute. |
| 19 | One thin high tone, squeezed shut by a snail. Pages, boards, clasps, a puff. In the dark, one bell. |

## The silences
They are protected in the cue tables: a `mute` cue stops everything, echoes included, and a `hold` cue makes the report complain if anything is ever louder there.

| Where | Length | Level |
|---|---|---|
| 04, the touch, 8.0 | 0.5 s | nothing |
| 08, the statue, 9.4 (old picture 10.0) | 0.2 s (0.55 s) | nothing |
| 09, the ring closes, 12.0 | 1.0 s | nothing |
| 09, after the puncture, 14.7 | 0.5 s | nothing |
| 12, before the arms open, 17.95 | 0.9 s | nothing |
| 16, before the Geometer, 13.7 (old 18.3) | 0.25 s (0.6 s) | nothing |
| 16, everything goes, 28.3 (old 29.8) | 0.85 s | nothing |
| 17, the long hold, 10.1 to 15.0 | 4.9 s | a breath of air at about -52 dB, so it does not sound like a fault |

## Measurements
<!-- measured start -->
Written by the last full mix; the long version is out/audio/report.txt.

| | |
|---|---|
| Loudness of the whole film | -16.0 LUFS |
| True peak | -1.97 dBTP, and -1.97 dBTP after AAC encoding |
| Music, while sounding | -18.0 LUFS |
| Effects, while sounding | -19.3 LUFS |
| Beds, while sounding | -30.3 LUFS |
| Cues | 1322, none failed |
| Unplanned holes | none |
<!-- measured end -->

### Is it in time?
`audio/sync.py` looks for the waveform of every important hit in the finished mix and adds the attack of the sound itself. At 22:31: 322 hits, 294 found in the mix, 287 of them within 60 ms, half within 5 ms. Seven were further off: five on purpose (the paper in 15 bends, and the leaves in 19 lift, 0.15 s before the moment that counts), one was a wrong match with the louder knock before it (04, 12.5), one was a real fault and is mended (04, 2.0). For 28 the answer is uncertain, because the same sound comes again within 0.4 s, or it is a steady tone, or something louder covers it. The first version of this tool took "the nearest attack" and was worthless: with the sound moved 0.2 s it still passed 274 to 277 of 330 hits. The present one passes 0 to 6 of 322 when it looks 0.1 or 0.2 s beside the right place (`--control` repeats that test). It says when a sound happens. It does not say that the time in the table is right for the picture.

## What a person should listen to first
1. **Words.** Listen to 05, 07, 08, 12, 13 and 14 only for words. The filter was measured, not heard. Its effect on the singers is modest (the mouth shapes move about a third less). If one word survives, replace that cue with `syn:hum`.
2. **The bell** (17, 15.0). Everything hangs on it: is it small and warm, or thin?
3. **The animal and human throats** in 02, 07, 10, 11 and 18 (growl, grunt, groan, laugh, belch, cough). They are synthetic. If they sound like a computer, take them out; the jokes work without them.
4. **15, the folds.** Real paper, cut and speeded up. Is it wonderful, or a packet of crisps?
5. **06, the grid** (1.9 to 15.0). Chopped dance music can sound clever or simply broken.
6. **13, Dufay**, the calm centre, after the filter: still beautiful?
7. **18, the empty picture** (12.5 to 14.0, new cut): is the tiny fanfare funny and sad, or only a horn?
8. **12, the choir cluster** (19.05 to 24). It must be awe, not horror film.
9. **18, the joins** at 10.75 (string to full band) and where the ring closes (a jump inside the recording: 22.6 in the new cut, 20.6 in the old).
10. **04, 05 and 09, the circle.** Glass, or an organ exercise?
11. **Low notes on small speakers.** The deep sounds in 09, 12 and 14 will not exist on a laptop.

## Known weak spots
- Footsteps, needle, snail, puncture and throats are synthetic. A real sponge, card and needle recorded at a desk would be better.
- The marching is one 11 second recording cut into steps.
- 10 and 11 are the loudest and densest scenes. If the picture is as busy as the sound, take out the second bagpipe and the quarrel first.
- The two pipers and the street drums were recorded outdoors with people around them. No voices were found in the parts used, but only by looking at spectrograms.
- `sfx_demons_scream` is titled "for Sinbad" and `drone_ominous_storm` mentions Paramount. The archive offers both as CC0; both are easy to replace.
- Wikimedia Commons refused more downloads, so a dozen recordings in research/sound_pending.jsonl are still missing. Nothing in the mix waits for them.
- A limiter holds down the hardest knocks, by about 6 dB at most (08 where it lands, 06 around 12). If those sound flat, lower the knock, not the ceiling.
- About 45 quiet sounds are partly covered by others; `--check` lists them. Most are meant as texture.

## Working with it
    python audio/mix.py              mixes the film, writes out/audio/mix.wav, stems and report.txt
    python audio/mix.py --check      also lists cues that are buried under others
    python audio/mix.py --patch s09  renders one scene and sets it into the finished mix (8 s)
    python audio/mix.py --only s09   one scene, to out/audio/s09.wav
    python audio/mix.py --credits    rewrites the lists at the end of this page
    python audio/retime.py s09 --list                   the cue table
    python audio/retime.py s09 12.0=12.25               move a hit
    python audio/retime.py s09 --from 14 --to 23 --by 0.25
    python audio/retime.py all --match                  put the table in use that fits the picture on disk (see below)
    python audio/retime.py s08 --use new                the same by hand, for one scene
    python audio/sync.py s09         where the hits really are in the mix
    python audio/look.py spec|on|key|tune|beat NAME     look at any sound

- **Two tables.** In the critics' rounds ten scenes were re-cut (04, 05, 06, 07, 08, 10, 13, 16, 17, 18). audio/cues/alt has an `old` and a `new` table for each, and when.json says how to tell the pictures apart. `--match` chooses; it also says when a length in edit/film.json has to change (06 becomes 19.375, 08 17, 16 29.5, 18 30 s). It never touches a table that was edited by hand after the switch.
- **When a picture changes:** retime, patch, sync. Before the final film run the full mix once, because a patch does not set the loudness of the whole film again.
- `t` counts from the scene's start, so moving scenes needs nothing here. If a length changes in edit/film.json, run the full mix; `--patch` refuses.
- `"hit"` says which second of a recording must land on `t`. `"at"` says which time a cue is for when it has to begin earlier.
- `"key"` names a hit that must be in time; sync.py measures only those.
- 06 runs on a grid of 0.625 s (15 frames, 5 poses). 08 marches on multiples of a third of a second. 10 and 12 beat every 0.5 s.
- 02, 17, 18: the tune is placed so that a chosen note lands on a chosen picture. The notes in the tables say which. Move the whole music cue, not its length.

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
| Ave Regina caelorum, Guillaume Dufay | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_dufay_ave_regina` | 04, 07, 12, 13, 17, 18 |
| Sanctus, Messe de Nostre Dame, Guillaume de Machaut | Proyecto Machaut | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/ProyectoMachaut_Sanctus) | `vox_machaut_sanctus` | 12 |
| Deus misertus hominis (fragment), organum a 4, Notre Dame school | Auramundi (uploader) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/auramundiDeus_misertus_fragm) | `vox_perotin_deus_misertus` | 07, 10 |

**No credit required, thanked anyway (62 recordings).** Pages and titles are in research/sources/sound.jsonl.

| By | Licence | Files |
|---|---|---|
| USC Cinematic Arts / Sunset Editorial sound effects library | CC0 1.0 | `amb_birdsong_a`, `amb_crowd_applause`, `amb_crowd_low_murmur`, `amb_crowd_oohs_ahs`, `amb_crowd_outdoor`, `amb_crowd_whispers`, `amb_crowd_whispers_surreal`, `amb_wind_desolate`, `amb_wind_in_trees`, `amb_wind_singing`, `amb_wind_slow_howl`, `amb_wind_tonal`, `amb_wind_voices`, `bell_glass`, `bell_hand_chimes`, `bell_many_church`, `drone_low_rumble`, `drone_ominous_storm`, `perc_gong_crescendo`, `perc_gong_hit`, `sfx_battering_ram`, `sfx_blacksmith_anvil`, `sfx_cat_meows`, `sfx_children_laughing`, `sfx_chisel_mallet`, `sfx_cow_horn`, `sfx_creature_chatter`, `sfx_demons_scream`, `sfx_fire_kindling`, `sfx_giant_wings`, `sfx_heavy_cloth_shake`, `sfx_heavy_leather_wood`, `sfx_horse_gallop_bridle`, `sfx_horse_harness_bells`, `sfx_large_rock_rolls`, `sfx_large_wood_set_down`, `sfx_light_rockslide`, `sfx_marching_slow`, `sfx_meadowlark`, `sfx_owl`, `sfx_pages_turning`, `sfx_paper_heavy_crumple`, `sfx_paper_rattling`, `sfx_paper_rips`, `sfx_river_gentle`, `sfx_rooster`, `sfx_sheep_bells`, `sfx_sheet_movement`, `sfx_stone_on_stone`, `sfx_thunder_long_ring`, `sfx_torch`, `sfx_very_large_door_creaks`, `sfx_water_against_wood`, `sfx_wood_creaks_light`, `sfx_wood_pulley` |
| Jean-Francois Cavro (radio aporee) | Public domain (uploader mark) | `mus_bagpipe_carnival`, `mus_biniou_bombarde` |
| Frank Schulte (radio aporee) | Public domain (uploader mark) | `bell_village_bastendorf` |
| Keith and Elena Johnson | CC0 1.0 | `drone_singing_bowl_e` |
| Daniel Helman | Public domain (uploader mark) | `inst_shawm_handmade` |
| andy (radio aporee) | Public domain (uploader mark) | `perc_jack_in_the_green_drums` |
| Justin Bennett (radio aporee) | Public domain (uploader mark) | `sfx_river_lowther` |
<!-- credits end -->
