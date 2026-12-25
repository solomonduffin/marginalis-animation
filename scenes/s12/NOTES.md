# s12 THE TEN THOUSAND FORMS: VERSION 5 (24 December, 20:10, second repairs after a stranger watched it; DIRECTOR.md, last section). 31.0 s, 744 frames
**Story.** The strangers of the whole world come out of the tear and look at him. The friendliest comes near and smiles. He is seized with panic and points the Compass at his breast: a gold circle opens there, and what it passes is blank paper. He touches the cheek with one finger: it gives like a sheet. Behind him something comes up that he cannot send away. The floor breaks, he drops with it and stretches his hand up to the hole, which gets smaller and smaller.
**His faces, and no others:** `worry` 0 to 8.25 | panic (`shock`, eyes tiny, brows sad, mouth o) to 13.625 | `shock`, eyes on the turtle man, to 15.5 | `sad` to 17.375 | `wonder` to 26.75 | panic (falling) to the end. `tools/acting.py s12`: PASS.

| Time | Shot | What happens |
|---|---|---|
| 0 to 3.0 | wide, still | 0.3 to 1.6 the last picture of s11 is rolled up from right to left. The monk with the gong comes nearer in the light (0.875), stands on the torn edge (1.5), steps down (1.75), stands (2.25). The lord of Mexico comes out left of him (2.0), leaps (2.375) in one high arc over the tower and out to the right (to 3.0) |
| 3.0 to 6.25 | he large in front, the tear behind him, camera still, no scraps of land | the lord stands behind him already. The turtle man: light 3.0, edge 3.25, leaps 3.5, lands 4.0, bends towards him (4.125 to 4.5); he draws back (4.125). The winged head: light 4.375, edge 4.625, flies up over the sun and clear above his crown (4.875 to 5.5), hovers. 5.5 to 6.25 all look at him |
| 6.25 to 10.5 | close, camera still | the turtle man leans in (6.625) and smiles (7.125). He shrinks back (7.5). Panic (8.25). He thrusts the Compass at the breast of the smiling guest (8.875, there at 9.125) and holds it there half a second. Its legs open (9.625 to 10.0): between their points, on the guest, the gold circle; inside it he is already blank paper |
| 10.5 to 13.125 | wide, still | the ring runs outward from the guest (10.75 to 12.25); each figure turns over once like a card, five poses, and is blank. The turtle man smiles through it. He takes his arms back (12.5) |
| 13.125 to 18.125 | close | he sees it (13.625); one finger goes out (14.125), touches the cheek (14.625); the sheet gives and bends (to 15.125); he pulls the finger away (15.125), back to the Compass, both arms round it (15.5), the sheet rocks (to 15.9); `sad` (15.5), still. 16.5 the blue starts to rise behind him (seen from about 16.75); 16.875 he lifts his head; 17.375 he turns round, looks up |
| 18.125 to 22.5 | the wide picture | the blue covers sun and arch, not the hole: that goes away into the depth, up to the left. The whole Form is there at 20.375; its arms open pair by pair, 20.625 to 22.4 |
| 22.5 to 25.375 | close | the same puppet; the robe hangs from his shoulders BEHIND him, the hole between the arms and the heads. He leans back, his arms sink (23.125); the robe slides down behind him (23.75 to 24.9) |
| 25.375 to 27.375 | at the broken edge | the robe lies on the floor. The floor cracks round his feet (26.0), gives way (26.75), he drops with it (26.875), feet first, one arm round the Compass, the other hand stretched up to the hole |
| 27.375 to 31.0 | no cut; `fall.py` | the tower shoots up out of the picture (gone at 28.5); he falls on his back into the starry breast, turns over backwards slowly until his feet are uppermost (half a turn); a speck at 30.1, gone at 30.25; a star flashes there (30.3 to 30.65). The hole: radius 192 to 66, at the end where s13 has it: (640,-262) |

## Sound events (second: what is heard)
0.3 to 1.6 long paper roll | 1.6 the light of the tear, near | 1.75 the monk steps off the edge, **2.25 lands** (gong, very soft) | 2.375 the lord leaps, a swish over the tower to 3.0 | **4.0 the turtle man lands** (heavy, soft) | 4.625 to 5.5 wings | **5.5 all still, all look at him** | 6.625 to 7.0 the turtle man leans in, cloth | 7.125 a small friendly sound | **8.25 he gasps**, the Compass rattles | **8.875 to 9.125 the Compass is thrust forward** | **9.625 to 10.0 its legs open, thin ringing, the circle** | **10.75 to 12.25 the ring runs outward, flapping paper: turtle man 10.9, monk 11.4, lord 11.65, winged head 12.15** | **12.25 to 16.5 silence** | 13.625 breath in: he sees it | **14.625 fingertip on paper, the sheet gives; 15.125 lets go, the sheet rocks to 15.9** | 16.5 very low breath begins (the blue is seen from 16.75) | 17.375 he turns, one swish of the robe | 18.125 to 20.4 the tone opens until the whole Form is there; the crackle of the hole goes far away | **20.625 to 22.4 nine pairs of arms, from the bottom up** | 23.125 he leans back | 23.75 to 24.9 the robe slides | **26.0 to 26.4 the floor cracks** | **26.75 it gives way, gasp** | 26.875 he drops, stones | 27.4 to 28.4 air, the tower rushes past | 28.4 to 30.3 falling, everything goes far away, the crackle of the hole thinner and thinner | 30.3 to 30.65 one star rings | to 31.0 the night of s13

## How it is made
- `scene.py`: all shots, times in one block at the top (those of the fall in `fall.py`). `ot(t)` turns the time of the film into the clock of version 1 for the Form, `fclock(t)` the same for the fall. `fool12.py`: ONE puppet in every shot of the scene (rig and arithmetic of s13, own copy in assets/cut/s12/foolhug), from 17.5 on mirrored (`flip=True`). `TL` throws the pendant of the crown aside, clear of his eyes.
- `sheet()`: a blank guest is drawn whole into its own layer and laid down as ONE sheet of paper, so it has no cut lines inside; `bend` makes it give (`give(p)`).
- `bake_finger.py`: the hand with one finger put out, made from his own fist (handL_v4) -> assets/cut/s12/foolhug/hand_finger.png. `aim_finger` brings its tip exactly to the cheek.
- The circle always lies between the two points of the Compass (`F12.tips`): opening the legs makes it larger.
- `fall.py`: `screen` (his place), `tower` (how the tower leaves), `turn`, `hole` (place and size of the hole); his free arm is computed towards the hole (`to=`).
- The tear is `kit/tear.py`. **When s11 is new, render s12 again:** setup fetches its last picture by itself.

## Decisions
- The elephant demon and the scraps of land in the arrival shot are gone (director, last section, 5), and the Persian rocks in the wide shots with him.
- The hole changes from the upper left (to 25.375) to the upper right at the cut to the edge, because s13 begins with it there.
- He does not try the Compass on the Form: no new business.
- Earlier states: out/versions/s12_c1r1/ (28.5 s), s12_c1r2_35s/ (35 s), s12_c1r3/ (31 s, raised palm), s12_c1r2/ (31 s, version 4, the state before this repair). The 35 s state used to lie in s12_c1r2/; it was written over at 19:37 by the copy made before this repair and put together again from commit 5cdaf0e (code), its own old NOTES.md and out/film/src_a/s12.mp4 (film).

## Weak spots
- 0 to 1.6: the picture of s11 means nothing if one sees s12 alone; it is the join to s11.
- The lord of Mexico leaves the picture over the tower at 2.9 and stands behind the Fool after the cut.
- 18.125 to 22.5: he is small as a doll (the brief wants it); his face is read before and after.
- 22.5 to 25.375: the faces of the Form are 2.45 times enlarged and a little softer than he is.
- 27.4 to 27.9: he passes in front of the tower wall, and his shoes cross the finger tips of the Form, before he is alone against the blue. 28.6 to 28.8 his shoes come near the hole.

MOVED: every time after 1.75 s, see the list above. First frame unchanged. Last frame: as before (stars of s13, hole at the same place and size).
Final: see the time of out/scenes/s12.mp4.

---
# VERSION 1 (what Solomon saw; history)

**Idea.** The evening over the besieged town is rolled away like a sheet of paper: the red sun was painted on a Japanese scroll all along. Every people of the world's books arrives with its own strip of its own painted world, until the page is full. One of them looks at the Fool and smiles. He does not see it: he raises the Compass. His thin gold ring runs out over all of them, and where it passes they turn to blank paper. He calls; nobody turns round. Behind him, unnoticed, the answer rises; he notices it last of all, turns round and looks up. The robe falls, he is a small man in blue and tan, and he falls into the night in the breast of the Form. The Marotte jumps after him.

## Shots
| Time | Shot |
|---|---|
| 0 to 1.5 | s11's last picture is rolled up from the right to the left |
| 1.5 to 5 | close: the night parade. Three far ones cross the sun as dark shapes, one with a rake passes low in front, below the sun (1.4 to 3.1), the camera comes up to the oni, who stops (2.375), blinks, looks straight into the camera with both pupils (2.625 to 4.0, quite still), grins (3.375), a green one runs by near the lens (4 to 6.2) |
| 5 to 8.3 | one long move back; the lords jump down from above, out of their folded book (the first three before the book itself is in the picture); Persian rocks, Ethiopian arch, our own meadow slide in |
| 8.3 to 10.25 | the full page; everybody has come |
| 10.25 to 11.875 | close to the Fool (45 percent of the frame high): proud, winds up, lifts the Compass, draws a small ring. Left of the tower the frog-faced lady looks at him (10.5) and smiles (11.0) |
| 11.875 to 13.5 | wide: the ring runs outwards; hills, clouds, rocks, arch, sea and strips lose their paint exactly inside the ring, the figures turn round as it passes (12.0 to 13.0), the red sun too; half a second of nothing |
| 13.5 to 17.5 | one shot. Close, blank backs, the sun a pale disc: still pleased (13.5); he bends to the blank face of the lady who had smiled at him, whole in the picture beside his hand, and the smile goes (13.75 to 14.0); calls her with his open hand (14.125), lets the head hang (14.625); the blue comes up behind him (from 14.5), then the crown and the veiled faces (15.0 to 15.7), and he does not see it. He looks aside (15.375), gapes (15.625), his left hand open, turns (15.75), his face over his shoulder, looking up (15.875 to 16.375, four poses); from 16.375 we see him from behind, head laid back, the Compass sinking. From 16.375 to 17.5 the camera draws back until the whole Form is there |
| 17.5 to 18.375 | wide: nothing moves but the gold |
| 18.375 to 20.0 | close, from behind, the starry breast before him: still (to 18.75); the robe slides off (18.75 to 19.4), he looks after it over his shoulder, then down at himself (19.125); from 19.5 he looks up again, a small man in blue and tan |
| 20.0 to 21.625 | wide: the wheel opens pair by pair from the bottom up (20.0 to 21.2), behind it a darker ring of open hands (20.55 to 21.4), then still |
| 21.625 to 22.625 | close, from behind: he starts (21.75), steps back towards us (21.875, 22.0), his heel goes over the broken edge (22.125), he goes over (22.25) and hangs at the tipping point, arms going round (to 22.625) |
| 22.625 to 25 | wide, without tower and crowd (`fall.py`): he is in the air before the starry breast, clear of all hands, and falls in one arc, turning over himself at 8 poses a second; the camera hangs on him, stars and garland go up past him, the hands slide out at the sides (last one 24.4); the Marotte dives after him head first (in the picture from 22.8); both get smaller and go out in two stars of s13's first picture (24.6, 24.7) |

## Sources (all "use": film)
- The Form: `vishvarupa_mia` (Minneapolis Institute of Art), cut by `cut_form.py`, `patch_cheeks.py`, `bake_hair.py`, calmed by `bake_world2.py breast` and `bake_world3.py breast`. Faces, arms, crown, garlands are the painter's own pixels. NOT in the painting: the strands of the breast are lapis with stars from the start; the four small faces and the leaf with writing in the breast are covered with the painting's own strands; the back of one round shield is painted in; the wheel is nine arms a side, sixteen different drawings and one open blessing hand that stands on both sides; their forearms are drawn out longer so that every arm goes behind the shoulder, with the weapons silver again as they were painted before the silver went black (`bake_wheel.py`); the ring behind them is its own open hand; the hand that held the leaf is that open hand too, the rest is mended by `bake_body.py`; the blue ground is rebuilt from its ground; the gold rays are drawn, one stroke each (`bake_wheel.py`).
- Japanese world: `yashima_screen`, `ichinotani_screen` (gold clouds, pines, hills, waves), `night_parade_mia`, cast puppets of docs/cast/world.md. `bake_world3.py` gives the clouds clean scalloped edges and paints out the writing on the oni and the lantern (own copies: assets/cut/s12/oni_rig, lantern_rig).
- Persia `white_div_shahnama`; Ethiopia `w838_canon_table_birds`, `w659_archangel_michael` (Walters, W.659 CC BY-NC-SA); book strip `nuttall_75`, screenfold Codex Borgia; meadow: our own page (out/handover/page_full_clean.png); tower: assets/cut/s09/tower.png through s11's front and back halves; rabbits Walters W.102; opening picture: last frame of `out/scenes/s11.mp4`.

## Sound cues (second: what is heard)
- 0.12 to 1.5: a long paper roll, right to left; lowest hiss at 0.8
- 1.5 to 10.25: procession, a small drum on the oni's step (every 0.5; he is silent from 2.375 to 4.0), shuffles; one more people, one more instrument
- 1.4 to 3.1: near steps of the one with the rake, right to left
- 2.625: he looks at us: the drum has stopped, half a second of nothing
- 3.375: a small grin, a click of teeth
- 4.0 to 6.2: light running feet near the lens, right to left
- 4.75: the folded book slaps on (out of the picture, soft); leaves open 4.9 to 7.4, one clack about every 0.6
- 6.125, 6.625, 7.125, 7.625, 8.125: five landings
- 6.5, 6.75: Persian rocks slide in, paper on paper; 7.25 the arch comes down, settles 7.9; 8.0 the grass strip
- 7.0 to 10.2: the great bird, long sweep right to left; 7.9 and 8.25 two big winged heads come down, rest at 9.4 and 9.75
- 8.4 to 10.1: rabbits, late, hopping; 7.5 to 10.25 the Marotte's bell, hopping right to left, stops at 10.25
- **10.25: everybody stands; all the instruments hold one chord**
- 10.875: breath in; 11.125 the Compass goes up, a thin ringing starts and draws a circle until 11.5
- **11.5 to 13.0: the ring grows and runs outwards, the ringing opens; from 12.0 to 13.0 a wave of paper flaps from the middle to both sides, one instrument after another is gone**
- **13.0 to 14.1: silence** (13.75: only the cloth of his robe, as he bends down to look at her)
- 14.125 to 14.5: his small call (one breath, no word); nobody answers
- 14.5: very low breath begins; the blue ground rises until 17.3
- 15.0 to 15.7: the crown and the first faces come up behind him; 15 to 17.4 the four tiers unfold; the crowd bows, paper creak, from the middle outwards
- 15.375: he hears it: the breath gets a tone. 15.625 he breathes in, sharp
- **15.75: he turns round, one swish of the heavy robe; 15.875 he stands and looks up**
- 16.375 to 17.5: we draw back, the tone opens until the whole Form is there
- **17.5 to 18.75: a held breath**
- 18.75 to 19.5: the heavy robe falls in on itself, hits the floor at 19.25, spreads and stays there
- 20.0 to 21.2: nine pairs of arms open, from the bottom up, one every 0.08; 20.55 to 21.4 the quiet ring behind them
- 21.4 to 21.875: the whole Form, open and still: the longest note
- 21.75: he starts, breath in; 21.875 and 22.0 two steps back; **22.125 the heel over the edge, a bit of stone**; 22.25 he goes over, the bells of the cap turn over, he hangs there; **22.625 he is in the air**
- 22.75: the Marotte dives after him, one bell; 24.6 and 24.75 two stars gleam once, very soft
- 22.625: the fall begins, fastest at 23.6, at rest at 25.0: only stars
- the gold breathes with a period of 4.6 s, brightest at 17.2 and 21.8

## Decisions
- The Form keeps its own calm camera and 24 poses a second; everybody else is paper at 8. No joke is played on it. In the two close shots its camera follows ours.
- The living turn round, each at its own moment (`tturn(x,y)`, from the radius of the ring `RT(t)`); the leaves of the book too. What is painted on the page does not turn: a blank copy lies over it, cut by a soft disc that grows with the ring (`World.wash`, `World.disc`).
- His arms are the shared ones (rig v3) in all shots; `bake_back.py` copies them into assets/cut/s12/fool_back: run it again if the shared arms change. His left hand is open from 13.75 to 21.875.
- From 15.75 on he is seen from behind. `bake_back.py` makes the parts (assets/cut/s12/fool_back): the clean left panel of his own robe laid out twice, his own ermine, a hood of his own blue and tan cloth, the coat without buttons. Same joints and names as the shared rig, which is only read. It also gives the oni the face `us`.
- The Form has its own camera in that shot too (`formcam`): close to him it is only twice as large as in the wide picture, so it stays far away and huge.
- He falls down and away from us (`fall.py`, 24 December, 06:20); s13 brings him in feet first, near, after three quarters of a second of stars.

## Weak spots
- 5.75 to 6.75: the first lords drop in from above before the book they come from is in the picture.
- 12.1 to 12.7: some figures are still in colour a pose or two after the ring has passed them; the ground under them is already blank.
- The wheel floor of the tower carries small number signs of the old print (the tower is shared by the whole film).
- 15.1 to 15.5: the crown of the Form passes right behind his head.
- 14.6 to 16.3 the blue ground is enlarged about two and a half times and a little soft.
- 15.875 to 16.25: his head is before the lowest row of faces; the veil keeps them apart.

- 22.125: the three bits of stone fall a little to the left of his heel, not right under it.
- 5 to 10 s: many newcomers in little time; the lords land without much weight. Not touched in round 2.
- 22.8 to 23.1: the Marotte passes before the garland. 23.4 to 24.1: the hands are enlarged and a little soft.

## If a neighbour changes
- s11's last frame: setup runs `last11.py` by itself when `out/scenes/s11.mp4` is newer, and plays out/handover/s11_tail/00..17.jpg on the sheet (0 to .75 s) if they belong to that video; else the still. Render s12 again.
- s13's stars: run `bake_stars.py`, then render s12 again.
- The parts: `bake_world.py`, `bake_world2.py`, `bake_world3.py`, `bake_back.py`, `bake_back2.py`, `bake_wheel.py`, `bake_body.py`, in this order.

MOVED: 16.25 -> 16.375, he shows us the back of his head (his look up over the shoulder is held four poses, from 15.875); no sound hangs on it
MOVED: 21.875 -> 22.375, his feet leave the floor (new before it, for the director's point of 04:55: 21.75 he starts, 21.875 and 22.0 steps back, 22.125 heel over the edge, 22.25 he goes over); the Marotte still leaps at 22.375
MOVED: 19.4 -> 19.25, the robe hits the floor and stays there (it no longer goes over the edge)
MOVED: 21.4 -> 21.2, the last big pair of arms is open (the darker ring behind is open at 21.4)
MOVED: 22.375 -> 22.625, he is in the air (the tipping point is held three poses, from 22.25)
MOVED: 22.375 -> 22.75, the Marotte comes after him (it dives, it no longer leaps up)
Repair of 06:20: `fall.py` is the whole fall; `bake_hair3.py` (after bake_hair.py) covers the small red face the tower used to hide and the thorns at the hands, only used from 22.625 on; old version in out/versions/s12_peak

# Temporary sound, round 1 (24 December, for the 31.0 s version, final of 20:31)
audio/cues/s12.json, 59 lines, 28 named hits. The table before: out/versions/cues_before/s12.json. Measured, not heard by a person.
**What plays.** Place: the draught of the tear (`amb_wind_tonal`, as in s11, s13, s17), near while the tear is in the picture, a trace after the silence, far away when the hole goes into the depth, thin again in the fall. Music, first half: four friendly voices, the closed-mouth hum of s13 and s14, one for each guest: the monk G (2.25), the lord D (2.96), the turtle man B (4.0, it comes nearer with his smile), the winged head high G (5.5). **Each voice stops at the pose where its owner is paper**, the warm B first. Over them from 8.25 the thin steel note of the Compass, then the perfect circle (`syn:circle`, locks at 10.0, runs outward 10.75 to 12.25). Music, second half: a very low G out of nothing (16.5), then the same hum, enormous, from 18.0; with the arms (20.7 to 21.5) the D, the B and the high G come back; it takes no notice of his fall, he only goes away from it.
Hits: paper roll 0.3 to 1.4 · monk 2.25 with a small gong · lord leaps 2.38, down 2.96 · **turtle man lands 4.0** · wings 4.625 · he leans in 6.6 · smile 7.125 · **panic 8.25** · **strikes 9.125** · circle 10.0 · **paper: turtle man 11.125, monk 11.625, lord 11.875, winged head 12.375** · he sees it 13.625 · **finger 14.625** · he lets go 15.125 · he is sorry 15.75 · the blue 16.5 (first seen at 16.83) · he turns 17.375 · **arms and one soft gong 20.625** · he looks higher 23.125 · robe 23.75, on the floor 24.9 · cracks 26.0, 26.125, 26.25, 26.375 · **gives way 26.75** · drops 26.9 · tower rushes past to 28.5 · one star 30.375.
**The silence.** 12.6 to 13.55: nothing at all. Then only a trace of air (about -54 dB), one breath in, the finger. 16.3 to 16.6 is nearly nothing again, before the blue.
**Levels.** Loudest moment: the arms, -15.2 LUFS for 0.4 s; the ring -15.4; the floor -16.0; the tear of s09 is -10.3.
**For a composer.** The chord is G major, and the turtle man is its third: when he is paper the chord is hollow. The Form is made of the voices he has wiped out. The gong and the hum of s11 lie over the first 1.3 s, so the roll is the only thing before 1.4. The air of the fall is the same wind and the same seconds of it as the open air of s13; the two cross 30.5 to 31.4.
**Not as in the list above:** the four times of the ring there (10.9, 11.4, 11.65, 12.15) are the beginnings of the turns; the sounds sit where the figure is first white.
