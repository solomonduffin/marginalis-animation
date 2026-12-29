# Sound

**Everything you hear is temporary.** Solomon: "Don't worry about it now. I want to nail the visuals. For anything you end up changing, just put in some basic temporary sounds. I'll do a sound pass once we've finalized the film."

**Nobody has heard the sound of version 3.** No agent can hear, and Solomon has not said anything about it. It was made from the times of the finished pictures and checked by measurement. That shows when a sound comes and how loud it is. It does not show that it is the right sound, or that it is beautiful.

This page describes version 3: 34 scenes, 10:24 with two seconds of black at the end. Its numbers come from the first full mix of version 3, 29 December 2026, 14:26. Every scene has sound.

There is one table of sounds per scene, `audio/cues/sNN.json` (**the tables are the truth**, not this page). They use 55 recordings from `audio/raw/` (only on the laptop) and recipes in `audio/synth.py`. `audio/mix.py` mixes them to `out/audio/mix.wav`; `edit/film.py build` puts that under the picture.

## 1. For Solomon: ten places to listen to first
Film times of version 3, most important first.

| Film time | Scene, second | What happens | Question |
|---|---|---|---|
| 4:00.6 | s26 at 0.625 | Before it: silence with three dry cracks (3:58.6), the light, kept low, a tenth of a second of nothing. Then the page bursts | It should be the biggest sound of the film. Is it? By the meter it is only 0.3 dB louder than the next one |
| 8:20.9 | s16 at 15.58 | The Marotte's small bell in the great eye. Almost nothing while he decides (8:22.4 to 8:25.9). At 8:29.5 her bell again, fuller | Do you feel why he gives the Compass away? |
| 9:54.4 | s18 at 47.28 | The Fool's tune on one string. Its last note, always cut off before, comes at 9:58.0 with both his feet in the margin. Then the band, to 10:03.0 | Do you notice that the tune is whole at last? |
| 8:45.6 | s17 at 11.75 | The crown brushes the edge of the hole and never lands. At 8:49.8 one small bell | Does the silence hurt, and does it sound meant, not broken? |
| 0:09.3 | s21 at 0.75 | A goose lands on the boat: wings, two people cry "oh" (0:10.0), a honk (0:11.5), three laughs (0:11.9). At 0:23.4 (s22) a man splutters over his drink | All these throats are made by a machine. Funny, or a computer? It is the first joke of the film |
| 4:59.7 | s30 at 15.54 | A hole of nothing, the great horn (5:00.0), its echo, then true silence (5:02.5): one lit window. A tiny breath puts it out (5:03.1) | Is the horn huge, and is the quiet after it frightening? |
| 4:18.4 | s27 at 5.38 | The ploughman is carried off with one long cry. At 4:37.2 (s28) a sow squeals | Machine voices again. Fear, or a cartoon? |
| 0:58.6 | s02 at 13.55 | He comes in with his tune; it is cut as he falls (1:01.9). It comes back on one string (1:04.7); a book claps shut on it (1:08.3). Then only a spade | Sad and a little funny? |
| 1:50.5 | s04 at 19.0 | The gold ring closes. At 1:54.4 it jumps over the painted child: a thud, a small voice goes out, nothing | The voice is made by a machine: a child, or a toy? |
| 5:13.0 | s31 at 8.77 | Silence, SNIP (5:13.2), silence. From 5:16.2 a march grows, and on it the dance of s06, small and high (5:17.7) | Is the snip a joke? Is the march exciting, or noise? |

Four things to notice everywhere:
- **Words.** There must be none. A filter dissolves the words of singers and crowds, but nobody has heard the result. Listen to the choir at 2:45.8 and the single voice at 5:43.6 and 6:00.7. **One suspect place: 6:20.1** (s33 at 14.14). The small creak there is taken from a second of the recording where a man probably announces the take. It is quiet, but it stands in a silence.
- **Machine voices.** Besides those in the table: the screams at 3:03.9 and 3:05.5, the sneeze at 4:34.0, the sun at 4:43.2, his laugh at 7:26.5, the child at 9:25.7.
- **Hard knocks.** The snip in the air at 5:21.2, the cork that pops at 4:43.1 and the two fists at 5:58.0 may sound flat (see weak spots).
- **Held notes.** From 6:08.0 to 8:16.6 nearly every scene lies on one held G or D. That is two minutes. Calm, or dull?

## 2. For the next agent: when a picture changes
**How much temporary sound a changed scene needs:** one place (a wind, a river); one bed or drone for its one feeling, or honest silence; the ten to twenty-five moments a viewer must understand, each within 0.04 s of its pose; silence around the biggest moment. Take out every sound whose event is gone. Use only what is already here. Keep the motifs of part 3.

**Steps.** Work from the project folder, `python` is `.venv/Scripts/python.exe`. No graphics card is needed.
1. The new final is in `out/scenes/sNN.mp4`. `python tools/lengths.py` writes its real length into `edit/film.json` (10 s; `--check` only says what differs).
2. Get the new times from `scenes/sNN/NOTES.md` and check them on the picture: `python tools/frames.py out/scenes/s09.mp4 --t0 22 --t1 25 --every 0.125 --cols 8 --w 236 -o out/frames/sound_s09.jpg`.
3. Move the sounds:
   `python audio/retime.py s09 --list` shows the table (the format is explained at the top of `audio/mix.py`)
   `python audio/retime.py s09 --from 14 --to 23 --by 0.25` moves everything from 14 up to 23
   `python audio/retime.py s09 12.0=12.25 14.5=14.75` moves single hits
4. `python audio/mix.py --only s09` makes `out/audio/s09.wav` alone, with 2 s of its neighbours (about 8 s). It stops and names the line if a table has a mistake.
5. Same length as before: `python audio/mix.py --patch s09` sets it into the finished mix (8 s). **Any new length: the full mix**, `python audio/mix.py` (50 to 75 s). Before a film goes to Solomon always run the full mix.
6. Read `out/audio/report.txt`: failed sounds, "SLATE?" (a spoken announcement in a recording), "unplanned holes" (now none), silences marked TOO LOUD. `python audio/loud.py` lists the loudest moments: the burst (s26 at 0.6) must stay first.
7. `python audio/sync.py s09` looks for each named hit in the mix (4 s; the whole film 15 s).
8. `python edit/film.py build --name NAME` (about 2 minutes with `--draft`, 16 at full quality; unchanged scenes are reused). Draft settings only, until Solomon says go ahead.
9. If recordings came or went: `python audio/mix.py --credits` (list at the end of this page) and `python tools/credits.py` (docs/CREDITS.md).

**Still to do:** nothing for the temporary sound. Solomon makes a sound pass when the film is final.

**Traps**
- Times count from the start of the scene. If a scene gets longer, the sounds of all later scenes move by themselves.
- `retime.py` moves the start of a sound and never its length. Long beds need a new `len` by hand. Curves (`env`, `hp`, `lp`, `pan`) count from the start of their sound and must be stretched by hand too.
- Some lines hold many hits: `rep`/`every`, and `syn:many`, `folds`, `flips`, `walk`, `drums`, `grid`, `march`. They move as one block. Change the times in their `k`.
- `mute` and `hold` lines protect silences and must move too; `--from ... --by` does it.
- Most cuts have sound lying over them. Longest, without echo: the candle of s01 into s21 (1.7 s), the glass of s40 into s16 (1.7), the lute from s21, s22 and s23 into the next picture (1.5, 1.4, 1.2), the last glass note of s32 into s13 (1.4), the draught of s17 into s18 (1.2), the last chord of s18 into s19 (1.0). The wood of s03 begins 1.5 s before its cut. If one side changes, read the neighbour's table. `--patch` reaches only about 1 s over a cut; for longer tails run the full mix.
- **Some cuts are sewn with one sound on both sides**, at the same second of the recording or at the same pitch: s08 to s09 (the hum of the ring), s09 to s26 (a hum on B flat), s29 to s30 (the hole and the devils), s31 to s32 and s17 to s18 (the draught), s32 to s13 (the wind of his fall), s38 to s39 and s39 to s40 (the night air). Change both sides or none. The tune of home also runs over a cut: its last note is the first string of s22.
- Some cuts carry nothing, on purpose: s24 to s02 (snow, then a lark), s27 to s28 and s28 to s29 (hard cuts), s30 to s31 and s16 to s17 (through black).
- The mix is brought to -16 LUFS as a whole. A louder scene makes all others softer.
- One mix at a time: memory is short. The full mix also rewrites "Measurements" below.
- `sync.py` always lists misses. Now: 637 named hits, 580 found, 516 within 60 ms. The others are breaths, whooshes and pages that start softly or early, and tones that repeat. Look only for new ones.
- Tables of s10, s11, s12, s14 and s25 are still in `audio/cues/`. Those scenes left the film; nothing plays them. Some notes in other tables still name them, or say that the great tear belongs to s09. It is in s26 now.
- Earlier tables of version 3 are in `out/versions/cues_before_v3*/`.
- `audio/raw/.cache/` only grows (now 3 GB, it has been over 10). It may be deleted at any time; the next mix is then slower.
- A recording is refused unless `research/sources/sound.jsonl` lists it with `"use": "film"`. `tools/fetch_audio.py` downloads and lists, and refuses licences that do not fit the film (CC BY-NC-SA 4.0).

## 3. For whoever makes the real sound
Solomon: "I'll do a sound pass once we've finalized the film." In the first prompt they also offered to connect ElevenLabs or another tool, or to find sounds, after the animation is finished. Ask then; until then change only what a new picture needs. The `NOTES.md` of most new scenes ends its part about sound with a list "Not laid" or "Left out": events in the picture that have no sound yet.

### The ideas
1. **Home is G, with D above it.** Outside is B flat: the light of the tear slides from G to B flat (3:59.1), and s26 to s31 stay there. The low G of the many-headed one (5:24.4) brings home back. s36, s37 and s39 stand on D, s40, s16 and s17 on G. The end is in D, the key of the Fool's tune.
2. **The Fool's tune is never finished until the end.** It is "Santa Maria, Strela do Dia" (13th century). Cut before its last note, a D: by his fall (1:01.9), the book (1:08.2), the Marotte's falling smile (3:01.3), two paws on the edge of the hole (9:02.0). In s39 it runs backwards (7:46.5 to 7:51.5), also without its D. Finished at 9:58.0, and by the band at 10:03.0.
3. **The tune of home** is five notes on a lute, G A B A G. In May the goose breaks it off after one note (0:10.0); then it is whole, from 0:15.4 over the cut to 0:17.4. Slow in the snow (0:37.6), its last note an octave lower. Cut before its last note when the hole tears into his home (6:54.7). Whole twice when the world heals (9:43.3, 9:48.3).
4. **The Marotte's bell** (`syn:bell`) is that missing D. Always the same bell, never another pitch or length. First at 1:00.8, last in the dark at 10:21.4. In s15 the drawn Marotte has it once, far away (7:05.5). Do not give a small bell to anything else. Three things come near it now: see weak spots.
5. **The perfect circle** (`syn:circle`): four gliding tones that lock into an exact fifth. It is the Compass: 1:50.5, 3:31.8, 3:45.8, 5:07.7, and twice small in s05. In s16 it turns out to be the Geometer's eye (8:09.8); it looks at him once more in s18 (9:15.0). The closed ring hums on (`syn:ringtone`); out of tune, the same hum is the hole.
6. **One tear, one sound:** `syn:rip` at 4:00.6, and its ghost at 8:34.8. A small one runs ahead of it at 4:00.1. All other tears are other sounds. Where the hole is, the same draught blows, `amb_wind_tonal`: s26, s29 to s32, s13, s15, s17, s18.
7. **A warm hum with closed mouths** (`syn:hum`) is kindness: the painted child (s04), the many-headed one (s32), the angels (s13), the Marotte in his arms (s17), two goodbyes (s18). It is gone when the offer is over. The Reader (s33) also holds out a hand, and has no hum: it is not kind.
8. **Hell has one note and one drone:** a shawm slowed down, B flat with F under it (`inst_shawm_handmade`), in s26, s27, s28, s30 and s31. It stops when something is taken.
9. **Gold has one small gong**, `perc_gong_hit` at rate 1.96: the angel (4:08.8), the statue (4:45.3, 4:52.2, 4:53.0), the star (5:23.1).
10. **A written line of music** hangs in s36, and it is what we hear: F E D E F. Three times: from the machine (7:14.4), on gut from the page (7:15.5), sucked into the line (7:17.1). The small world is the dot of the D. If the squares move, the notes must change.

### What plays now
Numbers in brackets are seconds inside the scene. Pulses: lute 0.5 s in s21, then one chord a second; threshing 0.75 s (s23) and 0.625 s (s28); the procession of s08 and the night parade of s28 0.5 s; order (s06), the hauls of s27 and the chase of s30 0.625 s, exactly five poses; the paper march 0.25 s; the loom 0.375 s; sewing 0.875 s.

| Starts | Scene | Now |
|---|---|---|
| 0:00 | s01 The book opens | Candle, two clasps (1.2, 1.6), old wood, the board lands (4.25), three leaves. The May river, before we are in it (5.3), and three strings of the lute (7.0) |
| 0:08.5 | s21 May, the river | River, light wind. The lute (0.5) breaks off on a wrong note as the goose lands (1.5). Splashes, a honk (3.0), three laughs (3.38). The falcon flies without a bell (5.25). The goose is off (6.12), the lute plays again (6.88) |
| 0:17 | s22 July, the hay | Warm wind, a lark, grasshoppers. One chord a second; two scythes hiss between them. He drinks (5.5). No string for the hare (6.0): a splutter and a splash (6.38). The lute again (7.38) |
| 0:25.5 | s23 November, the yard | Cold wind. The threshing is the music, with one low string under each blow. After the hard blow (3.75) only wings: three pigeons, then the whole flock. The work goes on (6.25); a pigeon has the last word (8.1) |
| 0:34 | s24 Winter, first snow | Wind. Two chops (0.62, 1.25). One tiny high G for the snowflake (2.25), then nothing. The lute slowly (3.62), steps in snow; three windows light up as B, D and G (6.25, 8.62, 8.88) |
| 0:45 | s02 The good valley | Lark, plough, a running dog, only the drone of the tune (1.98 to 11.5). A cap flies and lands on a pig (10.75). The tune comes with him (13.55), her bell (15.75), he falls (17.12). Again on one string (19.65), cut by the book (23.25). Then a spade that goes on, and her bell, very small (26.88) |
| 1:17 | s03 The dark wood | Creaks, crickets, a low G. Eyes click open; one click shuts them all (4.62), then nothing. The light: one tone, G and D, that only swells (5.62). The bell says no (8.75, 9.5) |
| 1:31.5 | s04 The relic | Cave. A warm hum when the child waves (5.05). He lets go of the Marotte (14.5), silence. The ring closes in a gold chord (19.0) and turns sour (21.38). Thud, and the child's voice goes out (22.88) |
| 1:57.5 | s05 Miracles | Village dance, full band. Stops dead for the roof in the air (10.25) and as he lands (12.5). The crown drops over his eyes (18.25); a big chord when he pushes it up (19.0) |
| 2:20 | s06 Order | The same dance, only clipped beats, at three strokes of the Compass (2.38, 4.25, 6.25). All hats land as one sound (12.62). The portraits turn angry (16.0), a low beating hum. The stem breaks (20.75), only air. A low chord for the gold (23.12) |
| 2:45 | s07 The tower | Four-part organum all the way up (0.75 to 11.5). On the throne only the ratchet of his halo. Her tune, cut (16.25). He opens his hand (18.75): the long fall |
| 3:08 | s08 The city of eyes | Drum, feet and horns of a procession (2.62). A lark for the daisy, cut by the great eye (8.75). Gold leaf creeps up the poet. The mirror: one low note, the circle (22.12), and the face goes out like a lamp (23.75) |
| 3:35 | s09 The ritual | One slow gong roll; the circle, too large, closes (10.75) and everything stops. Creaking skin, a small hole (14.0). One thin tone while the gold goes out of his eyes (16.38). Something runs under the skin (19.38). Silence with three cracks (23.62), the light, kept low (24.12) |
| 4:00 | s26 The burst | THE TEAR (0.62), many voices. The draught, a slowed crowd, the devils' drone. SNAP (3.88); everything holds its breath under the giant hand (4.88). A devil wipes its feet on him (6.38). Gong and one voice for the angel (8.75). Wings (10.6), bitten off (11.6): a quiet valley, and one low breath |
| 4:13 | s27 Hell lands on the valley | Wind, lark and plough of s02, cut short (0.4). A hole, then the hit (2.62). Fire, a bolting horse, the drone; the ground crumples (3.42). The ploughman's long cry (5.38). The castle top lands (7.2). Drum, four hauls and heaves (from 7.62). Smoke (11.5) |
| 4:25.2 | s28 Threshing day | The quiet yard of s23. One deep knock answers from below (2.12). One very polite blow (3.75). The head breaks out (4.75). A mallet on its nose, grain, a swallow, a sneeze (8.75). The gate (9.25), drum and gong of the night parade (9.5). The sow squeals (12.0); one snort in the dark (13.65) |
| 4:39.2 | s29 The sun as a cork | The hole in full. The Compass bites on the sun (0.75). Plugged with a cork (1.75): almost nothing. The sun gulps (2.75), its cheeks swell in three steps, a tiny gap, POP (3.88), and it screams past us |
| 4:44.2 | s30 The river of devils | A chase on one drum. The statue rushes by with a small gong (1.08). Into the river (2.62). Winter, nearly quiet (5.5). The kick (8.0). The giant swallows the statue and the music (11.25). Her bell (12.62), torn away. One long breath in, nothing, the horn (15.75). Silence, a candle goes out (18.88), black |
| 5:04.2 | s31 The paper devils | The hole roars (0.5). His circle (2.5), the torn leaf claps shut (4.12), silence. Hands behind it; the line snaps (6.25), the leaf bursts (6.5). SNIP between two silences (9.0). A march (12.0) with the dance of s06 in B flat, two more snips (13.5, 14.5), one late wrong note (15.12). They throw him; SNIP in the air (17.0). All stand still (18.38) |
| 5:22.7 | s32 The brake | A star lands, one gong (0.42). Nearly nothing. Sixty gasp at once (1.62), three claps (2.38, 3.0, 3.5). The warm hum, enormous (5.2); the arms open with a soft gong (6.88). The robe falls (9.2), near silence. Four low tones shut the eyes (11.5). The tower breaks (13.75), he falls, a small high glass note (17.11) |
| 5:40 | s13 The blue heaven | One glass note for each pair of joined hands; a soft catch (3.25); one voice, plainchant. Her open hand (10.38). Silence (14.95). Two fists (18.0). The voice alone (20.75), one warm swell |
| 6:06 | s33 The Reader | Summer wind, a lark, both taken away. A row of cards ticks in (2.0). One bare cold tone, G and D, only grows and stops dead (10.9). Knocks as even as a clock lift out tree, sheep, houses, castle. Its hand stands (12.9), silence. He snatches the Compass back (15.08). Slow teeth, a fist round nothing (17.06). The page is turned (19.15) |
| 6:26.2 | s34 Five golden suns | Birds of a small painted morning. Each sun is one glass note: G, B, D, high G, low G (2.04 to 4.62). He drinks and has seen nothing (4.0). The page tips (5.8), five fingers tear through (6.6), cloth between two fingers. The notes go out (9.85). He pats the boards (10.88) |
| 6:38 | s35 The Loom | The river, pulled up as threads. Sixteen leaves tick in (0.29). A wind harp on G. Three strings: blue, orange, green (1.96 to 2.75). The loom, eight beats (4.38). Night bursts out (5.2). A wave of leaves, one held chord (7.45), we go in |
| 6:48.5 | s15 The folded land | Thin air. He draws an arc (1.26); home stands up with lute and lark (2.5). His laugh falters and the tune with it (5.0); the hole tears in (6.25). One soft clap covers it (10.0), two pats (10.5, 10.88). One crack by itself (11.25). The land folds, four beats from 13.25, then faster and faster (to 16.4). Eight clicks take the drawn Marotte; one far bell (17.0) |
| 7:06.5 | s36 The Stave | Pleats open. A deep D grows with the light. A gate as large as a church (2.6), the slab locks (4.0), a bowl answers. Clacks, dull knocks nearer and nearer, one blink of all windows (7.04). The written line three times (7.95, 9.02, 10.62). The night is rolled up (8.65). One string on D (11.74) |
| 7:18.6 | s37 The Fool has a back | A small quiet room. A stiff card turns five times (from 0.25). Parchment tears, he breaks out (3.88). He swells with creaks (5.5); the nose pops (6.5). Two hollow knocks on himself (7.12), a laugh (7.88). His back: all joints rattle (10.25). Bump, he is too thick (13.0). Then one low D |
| 7:34.1 | s38 Two doors | Night air. The left door creaks open (0.42) and gives a low D that swells with every ring of gold; the right door (1.1) a second tone a little higher, and the two beat. A crack: he is two (2.63). Two runners on wood (3.38). The tones are breathed in (4.25), a bright stroke on D and A: they touch and are seven (4.66). Knees on the floor in three pairs (6.0), a hollow knock on his breast (6.75). The door slams (7.48) and only the first tone is left |
| 7:43.1 | s39 All his days | Night air, a low D. A wooden slat with every pose, until it holds him (1.88). His tune backwards (3.4) while his days fly past; her bell once (6.04), a child laughs (7.55). Nine wooden notes for nine arms (8.75), one high string (9.75) |
| 7:54.1 | s40 The rose window | The same night air. One large glass bell (0.04), a hum on G, an organ (2.8). A tone that rises and never gets higher (4.6). A bell at every door, higher and faster (6.13 to 7.8). Cut to black: silence (8.0). One soft ring (8.4), then more and more, a chord of overtones, four notes down to G (10.2) |
| 8:05.3 | s16 The Geometer | One very low G. The high ringing of s40 turns to plaster; soft touches, the feathers. The eye opens with the circle (4.46). Silence (4.7). One hard bright note, the light (9.12). Dust, silence (11.25). Her bell (15.58), almost nothing (17.1), the Compass lies in the palm (21.9), her bell (24.12). The spark goes into his breast, low and warm (26.72) |
| 8:33.8 | s17 The blank page | The hole breathes; the ghost of the tear (1.0). The crown (11.75), silence, a bell (16.0). She hops in, he catches her (22.5): a warm chord, and her tune without its last note (23.5) |
| 9:07.1 | s18 The mending | Soft farewells, one echo of each guest. The child gets its red (17.38) and its voice back (18.62). One stitch, one pull (26.25 to 29.75), silence (30.92). The daisy, one bright D (32.75). The lute heals the land, twice (36.25, 41.25). His tune (47.28), its last note (50.88), the band (52.27) |
| 10:04.6 | s19 The book closes | The last hum of the hole, a thin D, until a snail puts its foot on it (4.25). Then the room of s01: candle, leaves, the book shuts (12.75). The snail blows the candle out (15.67). In the dark, one bell (16.83) |

### The planned silences
From the `hold` lines of the tables. "Left" is what is still heard, with its measured level (RMS). The report marks four as TOO LOUD (*), by less than 1 dB: harmless.

| Film time | Scene, second | Length | What we see | Left |
|---|---|---|---|---|
| 0:36.7 | s24 at 2.7 | 0.75 | a snowflake in an open hand | -35 dB |
| 1:10.4 | s02 at 25.35 | 0.9 | his hurt face | wind, -25 dB |
| 1:21.9 | s03 at 4.9 | 0.65 | every eye in the wood is shut | nothing |
| 1:45.4 | s04 at 13.9 | 0.55 | the Marotte has taken fright | cave air, -36 dB * |
| 1:46.8 | s04 at 15.25 | 0.75 | his empty hand | cave air, -43 dB |
| 1:55.4 | s04 at 23.85 | 0.85 | the child is grey | cave air, -41 dB * |
| 2:41.3 | s06 at 21.3 | 1.65 | his own eyes, after the flower | air, -42 dB |
| 3:01.3 | s07 at 16.3 | 0.75 | the Marotte's smile falls | the ratchet, -28 dB |
| 3:21.4 | s08 at 13.4 | 0.33 | the poet is a statue | nothing |
| 3:49.2 | s09 at 14.21 | 0.26 | a hole in the page | nothing |
| 3:52.9 | s09 at 17.85 | 1.2 | terror | one thin tone, -34 dB |
| 3:59.0 | s09 at 24.02 | 0.09 | after the last crack, before the light stands up | nothing |
| 4:11.7 | s26 at 11.7 | 0.45 | the quiet valley from high above | light wind, -32 dB |
| 4:59.7 | s30 at 15.54 | 0.18 | the bull holds his breath before the horn | nothing |
| 5:02.5 | s30 at 18.3 | 0.5 | one lit window in the dark | nothing |
| 5:03.4 | s30 at 19.15 | 0.33 | black | nothing |
| 5:08.6 | s31 at 4.4 | 0.31 | the torn leaf is shut, he listens | nothing |
| 5:13.0 | s31 at 8.77 | 0.18 | the shears are open | nothing |
| 5:13.5 | s31 at 9.27 | 0.44 | two halves of a paper devil stand there | nothing |
| 5:14.4 | s31 at 10.2 | 0.27 | nearly proud, nothing moves | the draught, very low, -35 dB |
| 5:23.8 | s32 at 1.1 | 0.45 | everything has stopped | the draught, a trace, -40 dB |
| 5:32.7 | s32 at 10 | 0.85 | he looks down at himself without the robe | the hum, far back, -32 dB |
| 5:55.0 | s13 at 15.05 | 1.7 | two hands, a finger's breadth apart | a trace of air, -51 dB |
| 5:59.3 | s13 at 19.3 | 0.75 | her hand is still open | air, -40 dB |
| 6:16.9 | s33 at 10.95 | 0.4 | all cards have turned to him | air, -42 dB |
| 6:19.7 | s33 at 13.7 | 0.42 | two open hands | air, -41 dB |
| 6:23.3 | s33 at 17.35 | 0.7 | two fists, equally large | air, -42 dB |
| 6:59.5 | s15 at 11 | 0.22 | the hole is covered: relief | air, -33 dB * |
| 7:06.1 | s15 at 17.6 | 0.4 | the folded ball, alone | air, -41 dB * |
| 8:02.1 | s40 at 8.01 | 0.36 | black, before the first gold ring | nothing |
| 8:10.1 | s16 at 4.72 | 1.38 | the eye looks at us | nothing |
| 8:16.6 | s16 at 11.27 | 0.84 | the shadow alone | nothing |
| 8:22.4 | s16 at 17.1 | 3.5 | he decides | one thin D, -46 dB |
| 8:33.7 | s16 at 28.38 | 0.12 | dark | nothing |
| 8:47.8 | s17 at 14 | 1.95 | the crown never lands | the hole breathes, -43 dB * |
| 9:38.1 | s18 at 31 | 0.95 | the hole is sewn shut, nobody moves | nothing |
| 10:09.6 | s19 at 5.03 | 0.32 | the last pinhole is closed | air, -56 dB |

Beside these there are very short holes before a hit (`mute` lines, 0.06 to 0.34 s), so that the hit feels larger: 4:00.5, 4:03.8, 4:04.9, 4:15.5, 4:18.2, 4:20.1, 5:10.6, 5:21.1, 5:25.0. At 3:45.8 everything stops for 0.6 s except the pure fifth of the closed ring.

### Weak spots
- s38: the two tones that beat (7:35.2 to 7:41.6) may sound sour instead of strange. The touch of the lines (4.66) measures a little louder than the slam of the door (7.48).
- **Spoken announcements:** many recordings begin with a voice. One had slipped into s33 at 14.14 and was replaced on 29 December. The mix names such places ("SLATE?"); it names none now.
- Steps, needle, snail, breaths, scythes, flails, rain and nearly all throats, animal and human, are synthetic. Real ones would be better. Most doubtful: goose, laughs, cries, splutter, sow, sneeze.
- **The film is loud too often.** The burst (-10.2 LUFS) is the loudest moment, but the gold ring at 1:56.9 (-10.3), the horn at 5:00.4 (-10.6), the throne at 2:55.1 (-10.6) and the devil's head at 4:29.9 (-11.0) are almost as loud. It may not feel big.
- **From 4:00 to 5:22.7 there is little rest**, and five of six scenes have the same drone. If it is noise, take out the drone first (`inst_shawm_handmade`), then the slowed crowds.
- The limiter holds the hardest knocks down by up to 17 dB: the snip at 5:21.2 (17), the pop at 4:43.1 (15), the two fists at 5:58.0 (14). `report.txt` lists all places. Lower the knock, not the ceiling.
- **Near the Marotte's bell.** The glass bell of s40 rings at every door, twice on D (8:00.2, 8:01.6). Small glass notes at the very pitch of her bell: the Compass in the palm (8:27.2), between her two bells, and the star (5:39.8). The harness of the plough horse has small real bells (0:45, 4:13), though they were left out of s21 and s22 for her sake.
- **The hole is covered twice, with two sounds:** a hard clap in s31 (5:08.3), a soft one in s15 (6:58.5). The draught of the hole also blows in s09 from 3:37.4 to 3:45.8, as height, before there is a hole. In s27 and s28 it does not blow.
- **One sound for two things:** the dry metal of the snips in s31 is also the fists on the Compass (s13 at 18.0, s33 at 15.21).
- The warm hum is a C at its natural speed. s04, s32 and s18 tune it to the music around it (`rate`: 0.75 is G, 1.125 is D). In s13 and s17 it lies as a C against G and D. Listen whether that is warm or sour.
- The lowest notes (the bed of s16, the horn, the floor of the burst) do not exist on a laptop.
- 78 of the 133 recordings are unused (bells, organ, dances, choirs). 18 of them are marked `refonly` in `sound.jsonl` and one `no`: never use those.
- `python audio/look.py spec|on|key|tune|beat NAME` shows spectrogram, attacks, key, melody or pulse of any recording. `python audio/mix.py --check` lists sounds that are buried under others.

## Measurements
<!-- measured start -->
Written by the last full mix; the long version is out/audio/report.txt.

| | |
|---|---|
| Loudness of the whole film | -16.1 LUFS |
| True peak | -3.19 dBTP, and -2.11 dBTP after AAC encoding |
| Music, while sounding | -17.9 LUFS |
| Effects, while sounding | -16.1 LUFS |
| Beds, while sounding | -24.6 LUFS |
| Cues | 1342, none failed |
| Unplanned holes | none |
<!-- measured end -->

## Recordings and licences
Written by `python audio/mix.py --credits`; do not edit by hand. Pictures and recordings together: docs/CREDITS.md.

<!-- credits start -->
**Must be credited (7).**

| Recording | By | Licence | Source | File | Scenes |
|---|---|---|---|---|---|
| Desert Resonator aeolian harp | Steven Rowell (radio aporee) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/aporee_13090_15320) | `drone_aeolian_harp` | 35 |
| Branle du chandelier, Le maitre de maison, Branle des chevaux | Alerions | CC BY-NC-SA 2.0 FR | [Internet Archive](https://archive.org/details/jamendo-129024) | `mus_branle_chandelier_chevaux` | 05, 06, 31 |
| Santa Maria, Strela do Dia (CSM 100) | Jaime Heras | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/jamendo-498919) | `mus_strela_do_dia` | 02, 18 |
| skylark singing from post | david m (radio aporee) | CC BY 3.0 | [Internet Archive](https://archive.org/details/aporee_60707_69766) | `sfx_skylark_malton` | 02, 15, 18, 22, 27, 33, 36 |
| Alma Redemptoris, plainchant, solemn tone | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_alma_redemptoris_plainchant` | 13, 26 |
| Ave Regina caelorum, Guillaume Dufay | Zefiro (live early music ensemble) | CC BY-NC 3.0 | [Internet Archive](https://archive.org/details/Zefiro-MarianAntiphons_158) | `vox_dufay_ave_regina` | 04, 13, 17, 18, 32 |
| Deus misertus hominis (fragment), organum a 4, Notre Dame school | Auramundi (uploader) | CC BY-NC-SA 3.0 | [Internet Archive](https://archive.org/details/auramundiDeus_misertus_fragm) | `vox_perotin_deus_misertus` | 07 |

**No credit required, thanked anyway (48 recordings).** Pages and titles are in research/sources/sound.jsonl.

| By | Licence | Files |
|---|---|---|
| USC Cinematic Arts / Sunset Editorial sound effects library | CC0 1.0 | `amb_birdsong_a`, `amb_crowd_horrified`, `amb_crowd_low_murmur`, `amb_crowd_oohs_ahs`, `amb_crowd_outdoor`, `amb_crowd_screams`, `amb_wind_desolate`, `amb_wind_in_trees`, `amb_wind_slow_howl`, `amb_wind_tonal`, `bell_glass`, `drone_low_rumble`, `perc_gong_crescendo`, `perc_gong_hit`, `sfx_battering_ram`, `sfx_children_laughing`, `sfx_chop_wood`, `sfx_cow_horn`, `sfx_demons_scream`, `sfx_fire_kindling`, `sfx_giant_wings`, `sfx_heavy_cloth_shake`, `sfx_heavy_leather_wood`, `sfx_horse_gallop_bridle`, `sfx_horse_harness_bells`, `sfx_large_rock_rolls`, `sfx_large_wood_set_down`, `sfx_light_rockslide`, `sfx_marching_slow`, `sfx_meadowlark`, `sfx_pages_turning`, `sfx_paper_heavy_crumple`, `sfx_paper_rattling`, `sfx_paper_rips`, `sfx_raven_scolding`, `sfx_river_gentle`, `sfx_sheep_bells`, `sfx_sheet_movement`, `sfx_stone_on_stone`, `sfx_thunder_long_ring`, `sfx_very_large_door_creaks`, `sfx_water_against_wood`, `sfx_wings_cloth`, `sfx_wood_creaks_light`, `sfx_wood_pulley` |
| Keith and Elena Johnson | CC0 1.0 | `drone_singing_bowl_e` |
| Daniel Helman | Public domain (uploader mark) | `inst_shawm_handmade` |
| Justin Bennett (radio aporee) | Public domain (uploader mark) | `sfx_river_lowther` |
<!-- credits end -->
