# Sound

The whole film has a soundtrack: one cue table per scene, about 1440 sounds, mixed by a script and tied to the edit. Every time was taken from the finished pictures (24 December): each builder's list in scenes/sNN/NOTES.md, checked against strips of frames. **Nobody has listened to it yet.** It was checked with meters, a matched filter, spectrograms and contact sheets. Those say it is in time and at the right level. They cannot say whether it is beautiful.

## The five ideas
1. **One key.** Home is G, with D. The light in 09 slides from G up to B flat, and 10 and 11 stay there with the pipes. The gong in 12 (20.0) is G again and brings us back.
2. **One tune, never finished.** The Fool's tune is "Santa Maria, Strela do Dia" (13th century). It keeps being cut before its last note: by the fall in 02, by the owl in 03, by the laugh in 04, by the open hand in 07, by the Compass in 15, and in 16 by the full stop: there it begins when he gives the Compass away. In 17 it reaches its end for the first time, at 23.9, when he opens his eyes with the Marotte in his arms. In 18 the band finishes it too, at 25.7, as the poet smells the flower.
3. **The bell is that last note.** The Marotte's bell is a D, the note the tune is always waiting for. One recipe (`syn:bell`), never changed in pitch or length. In 05 it calls twice and nobody hears it.
4. **The perfect circle is one sound** (`syn:circle`): four gliding tones that lock into an exact fifth. 04, the miracles in 05, too large in 09, the ring that turns the gods to paper in 12, his own small cage in 13, and in 16 it turns out to be the Geometer's eye. In 17 and 18 it is drawn by hand: it wobbles and never locks.
5. **The page has echo, the outsiders have none.** Paper things sound in rooms, stone and air. Things from outside are dry and exact.

**No words.** Singers and crowds are taken from recordings, but a filter removes the words: for singers the mouth shapes are flattened and everything quicker than about 0.17 s is dissolved; crowds are cut into 0.21 s pieces, each turned round on the spot. It is applied automatically to every `vox_*` and crowd file (`nowords` in audio/dsp.py).

## Scene by scene
| | Idea |
|---|---|
| 01 | A candle, two clasps, leather, three leaves. Larks are heard before the valley is seen. |
| 02 | Only the drone of the song, until the digger sees the pig in his cap. Then somebody behind the house has a tune, cut when he trips. His best trick gets one jingle, and the answer is a spade that goes on digging. The tune leaves with him, stops when he stops to look back, and is swallowed by the wood. |
| 03 | The wood swallows the music; the owl cuts it. Crickets. Every eye shuts with one tiny click, and there is nothing, except a fox who pretends to snore. Two bells mean no. |
| 04 | A hum far under the roots. A painted hand grabs his sleeve; half a second of nothing at the touch; one deep breath as the light runs out over the wall; the circle closes at 11.3. At 16.4 something dry and wrong, for two seconds, until the violet star goes out; the ring is squeezed, groans and springs out with a thud, over a painted child. Its small voice goes out with its colour, and there is almost nothing until the dance of 05. |
| 05 | Village dance, full band. It holds its breath while the finished house just stands there, and stops dead on the flash. The Marotte rings: here I am! Nobody hears. The crown slides over his eyes with a dull thud; the big chord waits until he pushes it up. |
| 06 | The same dance forced on to a grid of 0.625 s. Funny until the band sticks on two beats. Three strokes over a poppy. A flower snaps, and the gold comes back as the note of the relic, low. |
| 07 | Four-part organum all the way up. It holds back while the man in the wheel is out of breath. Two notes of tenderness; the Compass springs open; the Marotte asks twice; then a long fall with everything backwards. |
| 08 | A parade, three steps a second. The whole city stops for the gilding: only leaf, one metal shoe that will not move, and one soldier's boots. Then it goes on as if nothing had happened. |
| 09 | Paper wheels, a gong, the circle that is too big. It closes: silence. A tiny puncture: silence. Then the page tears, heavy as leather. |
| 10 | One rabbit. Then everybody. One clear voice sings over a lute; a tug of war ends with a smack, and it sings on as if nothing had happened. The snail slides over the cut without stopping. |
| 11 | Carnival piper and gags, one at a time. A rude horn, a belly laugh. The piper stops dead when the light flares by the tower. He commands, and the town shuts its eyes: six small claps, two more, and a sigh. Then the Compass clicks shut on the sun, the larks stop, and he drags the evening down with one long heavy pull that ends in a gong. |
| 12 | Shawm and slow drums, one more instrument for each people; one held chord; a ring runs out and a wave of paper leaves nothing. Silence, one small call. A held breath; a robe falls; at 20.0 one gong stroke at half speed and a choir that opens like a fan. |
| 13 | Dufay without his words, no low notes. Twelve small glass notes as the angels join hands. She holds out her open hand; the answer is three dry ticks of the Compass. He draws a circle; silence; one voice alone. |
| 14 | A wind harp and a floor that drops away. The tower creaks and sinks over; he slides and holds on. On the nail of a giant he draws a small gold ring: six dry strokes that climb, and one clear ping when it closes at 11.5. After all that weight, one tiny scrape, and very small people cheer. |
| 15 | Wide air. The larks and the tune of home, for two seconds. One ruled line, one crack of card, and the whole valley folds, large and dry, then smaller and faster until nothing is left. |
| 16 | Points, waves, surfaces, a breath, a presence. The great eye blinks, a lid more felt than heard; the Marotte stands in it, and her bell rings once in the dark; one breath, then nothing until his hand opens. The tune in whole-number ratios, from the moment the Compass leaves his hand to the click on the ring. One full stop. |
| 17 | A breath of air. The crown goes into the hole and never lands. One small bell. |
| 18 | A hand in a hand, and three corks, one by one; then all of them at once. Twenty pricks of a needle, three groans, a twang; an awkward silence with a cough. The empty picture echoes. He laughs the laugh of 04, clean this time, and at 16.8 the band comes back and plays the tune to its last note, on the daisy (25.7). |
| 19 | One thin high tone, squeezed shut by a snail. Pages, boards, clasps, a puff. In the dark, one bell. |

## The silences
They are protected in the cue tables: a `mute` cue stops everything, echoes included, and a `hold` cue makes the report complain if anything is ever louder there.

| Film time | Scene | What we see | Length | What is left | Measured (RMS) |
|---|---|---|---|---|---|
| 0:22.2 | 02 at 13.7 | after his best trick: nobody moves | 0.28 s | far water | -48 dB |
| 0:23.7 | 02 at 15.2 | his hurt face | 0.9 s | a far spade, wind | -34 dB |
| 0:30.6 | 03 at 3.06 | every eye in the wood is shut | 0.3 s | nearly nothing | -88 dB |
| 0:46.1 | 04 at 8.13 | the touch | 0.46 s | nothing | -97 dB |
| 0:57.2 | 04 at 19.25 | the painted child is grey | 0.7 s | one very small movement | -53 dB |
| 1:46.6 | 07 at 13.25 | the open hand; the tune stops | 0.5 s | nearly nothing | -52 dB |
| 1:59.0 | 08 at 6.6 | the city stops for the gilding | 3 s | single small sounds, nothing between them | -25 dB |
| 2:21.4 | 09 at 12.02 | the ring closes | 0.95 s | nothing | -87 dB |
| 2:24.1 | 09 at 14.7 | after the puncture | 0.5 s | nothing | below -100 dB |
| 3:04.1 | 11 at 13.75 | the last house has shut its eyes; his face falls | 0.5 s | one low sigh | -32 dB |
| 3:20.0 | 12 at 13.1 | all the gods are blank paper | 0.6 s | nothing | below -100 dB |
| 3:24.8 | 12 at 17.95 | before the arms open | 0.7 s | nothing | below -100 dB |
| 3:48.2 | 13 at 16.34 | he is alone inside his circle | 0.5 s | nothing | below -100 dB |
| 4:07.6 | 14 at 13.75 | the giant puts its head on one side and looks | 0.3 s | the last of the grinding, far away | -47 dB |
| 4:25.1 | 15 at 13.2 | one breath before the valley folds for the last time | 0.7 s | thin air | -46 dB |
| 4:41.3 | 16 at 11.4 | before the Geometer | 0.2 s | nothing | below -100 dB |
| 4:52.6 | 16 at 22.7 | he looks at the Marotte in the great eye, and decides | 0.75 s | nothing; before it only her bell (21.9) and one breath | -59 dB |
| 4:58.2 | 16 at 28.3 | everything goes | 0.85 s | nothing | below -100 dB |
| 5:12.1 | 17 at 12.75 | the crown falls and never lands | 2.2 s | a breath of air, so that it does not sound like a fault | -49 dB |
| 5:37.3 | 18 at 8.9 | the seam holds | 0.45 s | nearly nothing | -51 dB |
| 6:03.8 | 19 at 5.42 | the snail stops on the edge of the page | 0.17 s | the room | -42 dB |

## Measurements
<!-- measured start -->
Written by the last full mix; the long version is out/audio/report.txt.

| | |
|---|---|
| Loudness of the whole film | -16.0 LUFS |
| True peak | -3.02 dBTP, and -2.19 dBTP after AAC encoding |
| Music, while sounding | -17.8 LUFS |
| Effects, while sounding | -18.6 LUFS |
| Beds, while sounding | -30.0 LUFS |
| Cues | 1440, none failed |
| Unplanned holes | none |
<!-- measured end -->

### Is it in time?
Three checks, because nobody here can hear.
1. **Table against picture.** The times in the tables come from the builders' lists, compared with strips of frames, and with the strongest change in the picture around every named hit.
2. **Mix against table.** `audio/sync.py` looks for the waveform of every named hit in the finished mix. 436 hits: 395 found, 385 of them within 60 ms, half within 5 ms; 10 further off; 41 uncertain. The ones further off: five are paper that lifts or gathers about 0.15 s before the moment that counts (15 and 19, on purpose), one is a slow slide of the snail (19), and four are wrong matches with a neighbour that sounds the same (04, 07 twice, 14). Uncertain means that the same sound comes again within 0.4 s, or is a steady tone, or is covered by something louder; those hits are not proved. The test itself was tested (`--control`): looking 0.1 or 0.2 s beside the right place it passes only 1 to 8 hits instead of 382.
3. **Mix against everything.** The strongest attacks of each scene, found in the finished mix without looking at the tables, were compared with the named events. 142 of 190 lie within 60 ms of a named event. The others are mostly steps, drums and pages, which are in the tables but have no name.

These tests say when a sound happens. They do not say that it is the right sound.

## What a person should listen to first
Ten moments, in the order of how much the film needs them. The times are film times.

1. **4:51.8** (16 at 21.9). The great eye blinks, and the Marotte stands in it: one small dry bell, one breath, then nothing until his hand opens (23.5). It is the reason why he gives the Compass away. The most important second of the soundtrack: do you feel it, or only hear a bell?
2. **5:10.8** (17 at 11.4). The crown goes into the hole and never lands; more than two seconds of almost nothing; at 15.0 the small bell. Is the silence long enough to hurt, and does it sound meant, not broken?
3. **0:21.5** (02 at 13). His best trick, a proud jingle, then nothing; two boots turn away, a book claps up, and the spade goes on. Sad and a little funny?
4. **4:18.6** (15 at 6.7). The ruled line becomes a fold. The paper is real, cut and speeded up. Large and dry, or a packet of crisps?
5. **4:03.9** (14 at 10). The gold ring on the giant's nail: measuring, a snap, six dry strokes that climb, one ping at 11.5. Is it a small wonder, or a ticking clock? And at 13.1, after all that weight, one tiny scrape: do people laugh?
6. **5:29.4** (18 at 1). The rescue, twenty pricks of a needle, the last stitch at 6.75; then at 16.8 the band comes back and plays the tune to its end (25.7, he smells the daisy). Is it joy, or too much at once?
7. **3:19.4** (12 at 12.5). The ring runs out and every god turns to paper; silence; at 20.0 the gong and a choir that opens like a fan. It must be awe, not a horror film.
8. **0:56.5** (04 at 18.5). The ring runs over the painted child: groan, thud, two scrapes, a small voice that goes out, then almost nothing for most of a second, and the village band. Does it hurt before the band wipes it away, or is it too short to notice?
9. **0:46.1** (04 at 8.1). The touch: half a second of nothing, one deep breath, and at 11.3 the circle closes. Glass and light, or an organ exercise?
10. **2:41.4** (10 at 9). One clear voice against the whole flood, the tug of war, the smack, and she sings on. Is the scene a feast, or noise?

And two things everywhere: **words** (the filter that takes them out of the singers was measured, not heard; if one survives, replace that cue with `syn:hum`; start with the singers of 13, at 3:32), and **low notes** (the deepest sounds in 09, 12 and 14 will not exist on a laptop).

## Known weak spots
- **Nobody has heard it.** Every choice was made from measurements and from what the recordings are known to be.
- Footsteps, needle, snail, puncture, breaths and throats are synthetic. A real sponge, card and needle recorded at a desk would be better.
- The animal and human throats (02, 07, 10, 11, 18: growl, grunt, groan, laugh, cough) are the most likely to sound like a computer. The jokes work without them: take out `syn:throat`, `syn:laugh` and `syn:groan` first.
- The marching in 08 is one 11 second recording cut into steps.
- 10 and 11 are the densest scenes. If they feel like noise, take out the bagpipe of 10 first.
- The two pipers and the street drums were recorded outdoors with people around them. No voices were found in the parts used, but only by looking at spectrograms.
- `drone_ominous_storm` mentions Paramount in its title. The archive offers it as CC0; it is easy to replace.
- A limiter holds down the hardest knocks, by about 7 dB at most. If those sound flat, lower the knock, not the ceiling.
- About 100 quiet sounds are partly covered by others; `--check` lists them. They are meant as texture.
- Wikimedia Commons refused more downloads, so a dozen recordings in research/sound_pending.jsonl are still missing. Nothing in the mix waits for them.

## Working with it
    python audio/mix.py              mixes the film, writes out/audio/mix.wav, stems and report.txt (peak and gain differ a little from run to run)
    python audio/mix.py --check      the same full mix, and lists cues that are buried under others
    python audio/mix.py --patch s09  renders one scene and sets it into the finished mix (8 s)
    python audio/mix.py --only s09   one scene, to out/audio/s09.wav
    python audio/mix.py --credits    rewrites the lists at the end of this page
    python audio/retime.py s09 --list                   the cue table
    python audio/retime.py s09 12.0=12.25               move a hit
    python audio/retime.py s09 --from 14 --to 23 --by 0.25
    python audio/sync.py s09         where the hits really are in the mix
    python audio/look.py spec|on|key|tune|beat NAME     look at any sound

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
| Desert Resonator aeolian harp | Steven Rowell (radio aporee) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/aporee_13090_15320) | `drone_aeolian_harp` | 12, 14 |
| Cycles 08 | Marc Egea | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/016MarcEgea_cycles) | `drone_egea_cycle08` | 16 |
| Waterphone and boats, river IJssel | Justin Bennett (radio aporee) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/aporee_40696_46468) | `drone_waterphone_river` | 15 |
| Branle du chandelier, Le maitre de maison, Branle des chevaux | Alerions | CC BY-NC-SA 2.0 FR | [Internet Archive](https://archive.org/details/jamendo-129024) | `mus_branle_chandelier_chevaux` | 05, 06 |
| Santa Maria, Strela do Dia (CSM 100) | Jaime Heras | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/jamendo-498919) | `mus_strela_do_dia` | 02, 15, 18 |
| skylark singing from post | david m (radio aporee) | CC BY 3.0 | [Internet Archive](https://archive.org/details/aporee_60707_69766) | `sfx_skylark_malton` | 01, 02, 05, 11, 15, 18 |
| Alma Redemptoris, plainchant, solemn tone | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_alma_redemptoris_plainchant` | 04, 10, 13 |
| Ave Regina caelorum, Guillaume Dufay | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_dufay_ave_regina` | 04, 07, 12, 13, 14, 17, 18 |
| Sanctus, Messe de Nostre Dame, Guillaume de Machaut | Proyecto Machaut | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/ProyectoMachaut_Sanctus) | `vox_machaut_sanctus` | 12 |
| Deus misertus hominis (fragment), organum a 4, Notre Dame school | Auramundi (uploader) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/auramundiDeus_misertus_fragm) | `vox_perotin_deus_misertus` | 07 |

**No credit required, thanked anyway (60 recordings).** Pages and titles are in research/sources/sound.jsonl.

| By | Licence | Files |
|---|---|---|
| USC Cinematic Arts / Sunset Editorial sound effects library | CC0 1.0 | `amb_birdsong_a`, `amb_crowd_low_murmur`, `amb_crowd_oohs_ahs`, `amb_crowd_outdoor`, `amb_crowd_whispers`, `amb_crowd_whispers_surreal`, `amb_wind_desolate`, `amb_wind_in_trees`, `amb_wind_singing`, `amb_wind_slow_howl`, `amb_wind_tonal`, `amb_wind_voices`, `bell_glass`, `bell_hand_chimes`, `bell_many_church`, `drone_low_rumble`, `drone_ominous_storm`, `perc_gong_crescendo`, `perc_gong_hit`, `sfx_battering_ram`, `sfx_blacksmith_anvil`, `sfx_cat_meows`, `sfx_children_laughing`, `sfx_chisel_mallet`, `sfx_cow_horn`, `sfx_creature_chatter`, `sfx_fire_kindling`, `sfx_giant_wings`, `sfx_heavy_cloth_shake`, `sfx_heavy_leather_wood`, `sfx_horse_gallop_bridle`, `sfx_horse_harness_bells`, `sfx_large_rock_rolls`, `sfx_large_wood_set_down`, `sfx_light_rockslide`, `sfx_marching_slow`, `sfx_meadowlark`, `sfx_owl`, `sfx_pages_turning`, `sfx_paper_heavy_crumple`, `sfx_paper_rattling`, `sfx_paper_rips`, `sfx_river_gentle`, `sfx_rooster`, `sfx_sheep_bells`, `sfx_sheet_movement`, `sfx_stone_on_stone`, `sfx_thunder_long_ring`, `sfx_torch`, `sfx_very_large_door_creaks`, `sfx_water_against_wood`, `sfx_wood_creaks_light`, `sfx_wood_pulley` |
| Jean-Francois Cavro (radio aporee) | Public domain (uploader mark) | `mus_bagpipe_carnival`, `mus_biniou_bombarde` |
| Frank Schulte (radio aporee) | Public domain (uploader mark) | `bell_village_bastendorf` |
| Keith and Elena Johnson | CC0 1.0 | `drone_singing_bowl_e` |
| Daniel Helman | Public domain (uploader mark) | `inst_shawm_handmade` |
| andy (radio aporee) | Public domain (uploader mark) | `perc_jack_in_the_green_drums` |
| Justin Bennett (radio aporee) | Public domain (uploader mark) | `sfx_river_lowther` |
<!-- credits end -->
