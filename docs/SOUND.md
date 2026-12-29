# Sound

**Everything you hear is temporary.** Solomon: "Don't worry about it now. I want to nail the visuals. For anything you end up changing, just put in some basic temporary sounds. I'll do a sound pass once we've finalized the film."

**No agent can hear it, and Solomon has not said anything about it.** It was made from the times of the finished pictures, and checked by measurement. That shows when a sound comes and how loud it is. It does not show that it is the right sound, or that it is beautiful.

There is one table of sounds per scene, `audio/cues/sNN.json` (**the tables are the truth**, not this page). They use 56 recordings from `audio/raw/` (only on the laptop) and recipes in `audio/synth.py`. `audio/mix.py` mixes them to `out/audio/mix.wav`; `edit/film.py build` puts that under the picture.

## 1. For Solomon: ten places to listen to first
Film times of version 2, most important first.

| Film time | Scene, second | What happens | Question |
|---|---|---|---|
| 7:19.8 | s16 at 16.75 | The Marotte's small bell in the great eye. Almost nothing while he decides. At 7:28.5 her bell again, fuller | Do you feel why he gives the Compass away? |
| 7:43.8 | s17 at 11.75 | The crown brushes the edge of the hole and never lands. At 7:48.0 one small bell | Does the silence hurt, and does it sound meant, not broken? |
| 8:52.2 | s18 at 46.9 | The Fool's tune on one string. Its last note, always cut off before, comes at 8:55.8 with his foot in the margin. Then the band, to 9:00.7 | Do you notice that the tune is whole at last? |
| 0:58.6 | s02 at 13.55 | He comes in with his tune; it is cut as he falls (1:01.9). It comes back on one string; a book claps shut on it (1:08.3). Then only a spade | Sad and a little funny? |
| 3:51.4 | s09 at 16.38 | The gold goes out of his eyes; one thin tone through his terror; silence (3:58.7); the page tears (4:01.0) | It should be the biggest sound of the film. Is it? |
| 1:50.5 | s04 at 19.0 | The gold ring closes. At 1:54.4 it jumps over the painted child: a thud, a small voice goes out, nothing | The voice is made by a machine: a child, or a toy? |
| 4:15.4 | s10 at 10.9 | True silence: he thinks the hole is shut. A string snaps (4:16.5) and it bursts. The great horn blows at 4:27.5 | Is the flood exciting, or noise? |
| 6:01.4 | s13 at 10.38 | The angel's open hand: one glass note. Silence at 6:06. Two fists on the metal (6:09.0), then one voice alone | Do you understand that he said no? |
| 5:22.2 | s12 at 2.2 | Four guests hum one chord. Each voice stops as its owner turns to paper (from 5:31.1). At 5:40.6 one soft gong; the hum is back, enormous | Awe, or horror film? |
| 4:44.9 | s25 at 8.9 | One lit window, one cricket. The window goes dark (4:47.1) | Is it frightening? |

Three things to notice everywhere:
- **Words.** There must be none. A filter dissolves the words of singers and crowds, but nobody has heard the result. Listen to the choir at 2:46 and the voice at 5:55.
- **Machine voices.** The screams at 3:03.9 and 3:05.5, the laugh at 5:04.5 and the grey child at 8:24.0 are the most likely to sound like a computer.
- **Hard knocks.** The clap at 6:50.6, the cork at 5:14.5 and the two fists at 6:09.0 may sound flat (see weak spots).

## 2. For the next agent: when a picture changes
**How much temporary sound a changed scene needs:** one place (a wind, a river); one bed or drone for its one feeling, or honest silence; the ten to twenty-five moments a viewer must understand, each within 0.04 s of its pose; silence around the biggest moment. Take out every sound whose event is gone. Use only what is already here. Keep the motifs of part 3.

**Steps.** Work from the project folder, `python` is `.venv/Scripts/python.exe`. No graphics card is needed.
1. The new final is in `out/scenes/sNN.mp4`. `python tools/lengths.py` writes its real length into `edit/film.json` (10 s; `--check` only says what differs).
2. Get the new times from `scenes/sNN/NOTES.md` and check them on the picture: `python tools/frames.py out/scenes/s09.mp4 --t0 24 --t1 27 --every 0.125 --cols 8 --w 236 -o out/frames/sound_s09.jpg`.
3. Move the sounds:
   `python audio/retime.py s09 --list` shows the table (the format is explained at the top of `audio/mix.py`)
   `python audio/retime.py s09 --from 14 --to 23 --by 0.25` moves everything from 14 up to 23
   `python audio/retime.py s09 12.0=12.25 14.5=14.75` moves single hits
4. `python audio/mix.py --only s09` makes `out/audio/s09.wav` alone, with 2 s of its neighbours (about 8 s). It stops and names the line if a table has a mistake.
5. Same length as before: `python audio/mix.py --patch s09` sets it into the finished mix (8 s). **Any new length: the full mix**, `python audio/mix.py` (50 to 75 s). Before a film goes to Solomon always run the full mix.
6. Read `out/audio/report.txt`: failed sounds, "unplanned holes" (must be none), silences marked TOO LOUD. `python audio/loud.py` lists the loudest moments: the tear (s09 at 26.0) must stay first.
7. `python audio/sync.py s09` looks for each named hit in the mix (4 s; the whole film 15 s).
8. `python edit/film.py build --name NAME` (about 2 minutes with `--draft`, 16 at full quality; unchanged scenes are reused).
9. If recordings came or went: `python audio/mix.py --credits` (list at the end of this page) and `python tools/credits.py` (docs/CREDITS.md).

**Traps**
- Times count from the start of the scene. If a scene gets longer, the sounds of all later scenes move by themselves.
- `retime.py` moves the start of a sound and never its length. Long beds need a new `len` by hand. Curves (`env`, `hp`, `lp`, `pan`) count from the start of their sound and must be stretched by hand too.
- Some lines hold many hits: `rep`/`every`, and `syn:many`, `folds`, `flips`, `walk`, `drums`, `grid`, `march`. They move as one block. Change the times in their `k`.
- `mute` and `hold` lines protect silences and must move too; `--from ... --by` does it.
- Nearly every cut has sound lying over it. Longest: the lute from s21, s22 and s23 into the next picture (1.5 to 2 s), light s09 to s10 (1.5), gong s11 to s12 (1.3), wind and the cold high D s14 to s15 (1.6 and 1.85), draught s17 to s18 (1.35), last chord s18 to s19 (1.35). If one side changes, read the neighbour's table. `--patch` reaches only about 1 s over a cut; for longer tails run the full mix. Two cuts carry nothing, on purpose: s24 to s02 (snow, then a lark) and s15 to s16 (into black).
- The mix is brought to -16 LUFS as a whole. A louder scene makes all others softer.
- One mix at a time: memory is short. The full mix also rewrites "Measurements" below.
- `sync.py` always lists misses. Now: 481 named hits, 440 found, 385 within 60 ms. The others are breaths, whooshes and pages that start softly or early, and tones that repeat. Look only for new ones.
- `audio/raw/.cache/` only grows (over 10 GB). It may be deleted at any time; the next mix is then slower.
- A recording is refused unless `research/sources/sound.jsonl` lists it with `"use": "film"`. `tools/fetch_audio.py` downloads and lists, and refuses licences that do not fit the film (CC BY-NC-SA 4.0).

## 3. For whoever makes the real sound
Solomon: "I'll do a sound pass once we've finalized the film." In the first prompt they also offered to connect ElevenLabs or another tool, or to find sounds, after the animation is finished. Ask then; until then change only what a new picture needs.

### The ideas
1. **Home is G, with D above it.** Outside is B flat: the light of the tear slides from G to B flat (3:59.6), and s10, s25 and s11 stay there. The four guests of s12 bring G back. The end is in D, the key of the Fool's tune.
2. **The Fool's tune is never finished until the end.** It is "Santa Maria, Strela do Dia" (13th century). Cut before its last note, a D: by his fall (1:01.9), the book (1:08.2), the Marotte's falling smile (3:01.3), two paws on the edge of the hole (8:00.1). Finished at 8:55.8, and by the band at 9:00.7.
3. **The tune of home** is five notes on a lute, G A B A G: whole in May (0:09.0), slow in the snow (0:37.6), cut before its last note when the hole tears into his home (6:46.9), whole twice when the world heals (8:41.1, 8:46.6).
4. **The Marotte's bell** (`syn:bell`) is that missing D. Always the same bell, never another pitch or length. Do not give a small bell to anything else.
5. **The perfect circle** (`syn:circle`): four gliding tones that lock into an exact fifth. It is the Compass, and in s16 it turns out to be the Geometer's eye. The closed ring hums on (`syn:ringtone`); out of tune, the same hum is the hole.
6. **One tear, one sound:** `syn:rip` at 4:01.0, and its ghost at 7:33.0. All other tears are other sounds. Wherever the hole is, the same draught blows, `amb_wind_tonal`.
7. **A warm hum with closed mouths** (`syn:hum`) is kindness: the painted child, the guests, the angels, the giant. It is gone when the offer is over.

### What plays now
Numbers in brackets are seconds inside the scene. Pulses: lute and sewing one a second, threshing 0.75 s, the procession of s08 0.5 s, order (s06, the flood, the devils' drum) 0.625 s, exactly five poses.

| Starts | Scene | Now |
|---|---|---|
| 0:00 | s01 The book opens | Candle, two clasps (1.2, 1.6), old wood, three leaves, the board lands (4.25). The May river, before we are in it (5.3) |
| 0:08.5 | s21 May | River, hooves. The lute (0.5 to 4.5); none while two people greet each other |
| 0:17 | s22 July | Warm wind, a lark, grasshoppers. The lute answers; two scythes hiss between its chords. None for the butterflies |
| 0:25.5 | s23 November | The threshing is the music. After the hard blow (3.75) only the wings of the pigeons |
| 0:34 | s24 First snow | Wind. One tiny high G for the snowflake (2.25). The lute slowly; three windows light up as B, D and G |
| 0:45 | s02 The good valley | Lark, plough, only the drone of the tune. The tune comes with him (13.55) and again on one string (19.65), cut both times. Then a spade that goes on |
| 1:17 | s03 The dark wood | Creaks, crickets, a low G. Eyes click open; one click shuts them all (4.62), then nothing. The light: one tone, G and D, that only swells. The bell says no (8.75, 9.5) |
| 1:31.5 | s04 The relic | Cave. A warm hum when the child waves (5.05). He lets go of the Marotte (14.5), silence. The ring closes in a gold chord (19.0). Thud, and the child's voice goes out (22.88) |
| 1:57.5 | s05 Miracles | Village dance, full band. Stops dead for the roof in the air (10.25) and as he lands (12.5). The crown drops over his eyes (18.25); a big chord when he pushes it up (19.0) |
| 2:20 | s06 Order | The same dance, only clipped beats, at three strokes of the Compass (2.25, 4.13, 6.13). All hats land as one sound (12.62). The stem breaks (20.75), only air. A low chord for the gold (23.12) |
| 2:45 | s07 The tower | Four-part organum all the way up (0.75 to 11.5). On the throne only the ratchet of his halo. Her tune, cut (16.25). He opens his hand (18.75): the long fall |
| 3:08 | s08 The city of eyes | Drum, feet and horns of a procession (2.6). A lark for the daisy, cut by the great eye (8.75). Gold leaf creeps up the poet. The mirror: one low note, the circle (22.12), and the face goes out like a lamp (23.75) |
| 3:35 | s09 The ritual | One slow gong roll; the circle, too large, closes (10.75) and everything stops. Creaking skin, a small hole (14.0). One thin tone. Silence, light (24.62), the tear (26.0) |
| 4:04.5 | s10 The flood | Five beings beat on the page. He pulls it shut (10.0), silence, it bursts (12.75). Hell's mouth with a shawm drone, an animal band, the horn (23.03). One clear voice |
| 4:36 | s25 The demons' hour | Jaws land (2.25); the drone; a fire that breathes; a low drum. The quiet house (8.9). The giant blows out the hole (13.62). SNAP (16.62), a rolling crown, almost nothing |
| 4:59 | s11 The town besieged | Carnival piper (2.1 to 10.5), a rude horn, a laugh. Then only the hum of the hole. The sun as a cork (15.5), one lark; the sun slips out, a gong (18.6). Eyes click shut; one bell |
| 5:20 | s12 The ten thousand forms | Four hummed voices; he strikes (9.12); they stop one by one; silence (12.6). The same hum, enormous; the arms open with a gong (20.62). The floor gives way (26.75) |
| 5:51 | s13 The blue heaven | One glass note for each pair of joined hands; a soft catch (3.25); one voice, plainchant. Her open hand (10.38). Silence (14.95). Two fists (18.0). The voice alone (20.75) |
| 6:17 | s14 The builders of the impossible | A wind harp, stone. The warm hum is the offer (5.9). One gold ping: the Compass wins (10.0). The hum goes, stone fingers close (13.47). Too late (15.38); the tower falls (17.25) |
| 6:38 | s15 The folded land | He draws an arc; home stands up with lute and lark; the hole tears in (8.88). One flat clap covers it (12.58). The land folds by itself, faster and faster (15.25 to 18.45). Her bell (20.62); the folds take her |
| 7:03 | s16 The Geometer | One very low G. Dust. The eye opens with the circle (8.54). Silence (14.62). Her bell (16.75), nothing (19.6), the Compass changes hands (23.25), her bell (25.5) |
| 7:32 | s17 The blank page | The hole breathes. The crown (11.75), silence, a bell (16.0). She hops in, he catches her (22.5): a warm chord, and her tune without its last note |
| 8:05.3 | s18 The mending | Soft farewells, one echo of each guest. The child gets its red and its voice back (17.75). One stitch, one pull a second (26.13 to 30.13), silence (31.68). The lute heals the land (35.88). The last note (50.5), the band |
| 9:02 | s19 The book closes | The last hum of the hole under a snail's foot (3.0). Candle, leaves, the book shuts (11.5). It blows the candle out (14.58). In the dark, one bell (15.7) |

### The planned silences
"Left" is what is still heard, with its measured level (RMS). The report marks six as TOO LOUD (*), by about 1 dB: harmless.

| Film time | Scene, second | Length | What we see | Left |
|---|---|---|---|---|
| 0:36.7 | s24 at 2.7 | 0.75 | a snowflake in an open hand | -36 dB |
| 1:10.0 | s02 at 25.0 | 0.9 | his hurt face | wind, -26 |
| 1:21.9 | s03 at 4.9 | 0.65 | every eye in the wood is shut | nothing |
| 1:45.4 | s04 at 13.9 | 0.55 | the Marotte has taken fright | cave air, -37 * |
| 1:46.8 | s04 at 15.25 | 0.75 | his empty hand | -44 |
| 1:55.4 | s04 at 23.85 | 0.85 | the child is grey | -41 * |
| 2:41.3 | s06 at 21.3 | 1.65 | his own eyes, after the flower | air, -42 |
| 3:01.3 | s07 at 16.3 | 0.75 | the Marotte's smile falls | the ratchet, -29 |
| 3:21.4 | s08 at 13.4 | 0.33 | the poet is a statue | nothing |
| 3:49.2 | s09 at 14.21 | 0.26 | a hole in the page | nothing |
| 3:52.6 | s09 at 17.6 | 1.75 | terror | one thin tone, -32 * |
| 3:58.8 | s09 at 23.8 | 0.8 | before the light bursts out | one dry crack |
| 4:15.5 | s10 at 10.95 | 1.03 | he thinks the hole is shut | nothing |
| 4:44.9 | s25 at 8.9 | 2.2 | the house with one lit window | cricket, breath, -37 * |
| 4:47.2 | s25 at 11.22 | 0.6 | the window is dark | -73 |
| 4:55.1 | s25 at 19.1 | 1.45 | his hand goes to his crown | dead air, -39 * |
| 5:32.7 | s12 at 12.7 | 0.8 | all guests are blank paper | nothing |
| 6:06.1 | s13 at 15.05 | 1.7 | two hands, a finger's breadth apart | -52 |
| 6:10.3 | s13 at 19.3 | 0.75 | her hand is still open | air, -41 |
| 6:28.5 | s14 at 11.5 | 1.0 | he holds his breath | gold ping, -31 |
| 6:51.0 | s15 at 13.0 | 1.05 | the hole is covered | air, -35 |
| 7:02.6 | s15 at 24.6 | 0.4 | the folded ball, alone | -56 |
| 7:17.7 | s16 at 14.65 | 0.7 | his colour has gone | nothing |
| 7:22.6 | s16 at 19.6 | 2.3 | he decides | a thin D, -45 |
| 7:31.8 | s16 at 28.76 | 0.24 | dark | nothing |
| 7:46.0 | s17 at 14.0 | 1.95 | the crown never lands | the hole breathes, -44 * |
| 8:37.0 | s18 at 31.75 | 0.7 | the hole is sewn shut | nothing |
| 8:39.0 | s18 at 33.7 | 0.6 | nobody moves | air, -41 |
| 9:05.8 | s19 at 3.79 | 0.32 | the last pinhole is closed | -57 |

### Weak spots
- Steps, needle, snail, breaths, scythes, flails, rain and all animal and human throats are synthetic. Real ones would be better.
- **The film is loud too often.** The tear (-9.6 LUFS) is the loudest moment, but the gold ring at 1:50.8 (-10.0), the throne at 2:55.1 (-10.2) and the village dance (-10.5) are almost as loud. It may not feel big.
- The limiter holds the hardest knocks down by up to 17 dB (`report.txt` says where). Lower the knock, not the ceiling.
- The warm hum is a C at its natural speed. Only s04, s10 and s12 tune it to the music around it (`rate`: 0.75 is G, 1.125 is D). In s13, s14, s17 and s18 it lies as a C against G and D. Listen whether that is warm or sour.
- The lowest notes (s16, the floor of the tear) do not exist on a laptop.
- s10 is the densest scene. If it is noise, take out its band first (21.5, 26.75).
- 77 of the 133 recordings are unused (bells, organ, dances, choirs). 19 of them are marked `refonly` in `sound.jsonl`: never use those.
- `python audio/look.py spec|on|key|tune|beat NAME` shows spectrogram, attacks, key, melody or pulse of any recording. `python audio/mix.py --check` lists sounds that are buried under others.

## Measurements
<!-- measured start -->
Written by the last full mix; the long version is out/audio/report.txt.

| | |
|---|---|
| Loudness of the whole film | -16.0 LUFS |
| True peak | -2.20 dBTP, and -1.99 dBTP after AAC encoding |
| Music, while sounding | -18.5 LUFS |
| Effects, while sounding | -16.6 LUFS |
| Beds, while sounding | -25.1 LUFS |
| Cues | 1315, none failed |
| Unplanned holes | s38+1, s38+2, s38+3, s38+4, s38+5, s38+6, s38+7, s38+8 |
<!-- measured end -->

## Recordings and licences
Written by `python audio/mix.py --credits`; do not edit by hand. Pictures and recordings together: docs/CREDITS.md.

<!-- credits start -->
**Must be credited (7).**

| Recording | By | Licence | Source | File | Scenes |
|---|---|---|---|---|---|
| Desert Resonator aeolian harp | Steven Rowell (radio aporee) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/aporee_13090_15320) | `drone_aeolian_harp` | 14 |
| Branle du chandelier, Le maitre de maison, Branle des chevaux | Alerions | CC BY-NC-SA 2.0 FR | [Internet Archive](https://archive.org/details/jamendo-129024) | `mus_branle_chandelier_chevaux` | 05, 06 |
| Santa Maria, Strela do Dia (CSM 100) | Jaime Heras | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/jamendo-498919) | `mus_strela_do_dia` | 02, 18 |
| skylark singing from post | david m (radio aporee) | CC BY 3.0 | [Internet Archive](https://archive.org/details/aporee_60707_69766) | `sfx_skylark_malton` | 02, 11, 15, 18, 22 |
| Alma Redemptoris, plainchant, solemn tone | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_alma_redemptoris_plainchant` | 10, 13 |
| Ave Regina caelorum, Guillaume Dufay | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_dufay_ave_regina` | 04, 10, 12, 13, 14, 17, 18 |
| Deus misertus hominis (fragment), organum a 4, Notre Dame school | Auramundi (uploader) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/auramundiDeus_misertus_fragm) | `vox_perotin_deus_misertus` | 07 |

**No credit required, thanked anyway (49 recordings).** Pages and titles are in research/sources/sound.jsonl.

| By | Licence | Files |
|---|---|---|
| USC Cinematic Arts / Sunset Editorial sound effects library | CC0 1.0 | `amb_birdsong_a`, `amb_crowd_low_murmur`, `amb_crowd_oohs_ahs`, `amb_crowd_outdoor`, `amb_wind_desolate`, `amb_wind_in_trees`, `amb_wind_slow_howl`, `amb_wind_tonal`, `amb_wind_voices`, `drone_low_rumble`, `perc_gong_crescendo`, `perc_gong_hit`, `sfx_battering_ram`, `sfx_children_laughing`, `sfx_chop_wood`, `sfx_cow_horn`, `sfx_demons_scream`, `sfx_fire_kindling`, `sfx_giant_wings`, `sfx_heavy_cloth_shake`, `sfx_heavy_leather_wood`, `sfx_horse_gallop_bridle`, `sfx_horse_harness_bells`, `sfx_large_rock_rolls`, `sfx_large_wood_set_down`, `sfx_light_rockslide`, `sfx_marching_slow`, `sfx_meadowlark`, `sfx_pages_turning`, `sfx_paper_heavy_crumple`, `sfx_paper_rattling`, `sfx_paper_rips`, `sfx_raven_scolding`, `sfx_river_gentle`, `sfx_sheep_bells`, `sfx_sheet_movement`, `sfx_stone_on_stone`, `sfx_thunder_long_ring`, `sfx_very_large_door_creaks`, `sfx_water_against_wood`, `sfx_wings_cloth`, `sfx_wood_creaks_light`, `sfx_wood_pulley` |
| Jean-Francois Cavro (radio aporee) | Public domain (uploader mark) | `mus_bagpipe_carnival`, `mus_biniou_bombarde` |
| Keith and Elena Johnson | CC0 1.0 | `drone_singing_bowl_e` |
| Daniel Helman | Public domain (uploader mark) | `inst_shawm_handmade` |
| andy (radio aporee) | Public domain (uploader mark) | `perc_jack_in_the_green_drums` |
| Justin Bennett (radio aporee) | Public domain (uploader mark) | `sfx_river_lowther` |
<!-- credits end -->
