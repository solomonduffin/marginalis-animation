# s12 THE TEN THOUSAND FORMS: VERSION 3 (24 December, repairs after a stranger watched it, shortened by order of 14:54). 31.0 s, 744 frames
**Story.** The strangers of the whole world come out of the tear, one after another, and look at him. He is afraid: he holds up his palm to the friendliest of them, turns his face away, shuts his eyes and draws his circle: go away! They turn to blank paper. He touches the one who had smiled at him: paper. Behind him something comes up that he cannot send away.
**His faces, and no others:** `worry` 0 to 10.0 | eyes shut tight 10.0 to 14.875 | `shock` to 16.375 | `sad` to 18.375 | `wonder` to 27.125 | `shock` (falling) to the end.

| Time | Shot | What happens |
|---|---|---|
| 0 to 2.625 | wide, still | 0.3 to 1.6 the last picture of s11 is rolled up from right to left: under it the Japanese scroll, he on his tower, the red sun, the tear. The monk with the gong comes nearer in the light (0.875), stands on the torn edge (1.5), steps down (1.75), stands and looks at him (2.25) |
| 2.625 to 7.125 | he large in front, the tear behind him, camera still | one after another, each 1.25 s from the light to the ground, the next already in the light while one is still in the air: Japan, the turtle man (2.75, lands 4.0); Mexico, the lord, passes behind his back to his other side with a strip of his book (3.625, 4.875); Persia, the elephant demon with its rocks (4.5, 5.75); Ethiopia, the winged head with its arch, over his head (5.375, 6.625). At 5.0 he draws in, because now there is one behind him too. All stand still and look at him to 7.125 |
| 7.125 to 11.625 | close, camera still | the turtle man leans in (7.5 to 7.875) and smiles (8.0). He shrinks back (8.375). His open palm goes up between them: no (9.125). He turns his face away and shuts his eyes tight (10.0). The Compass goes up (10.5 to 10.875), draws a circle (10.875 to 11.125), held |
| 11.625 to 14.375 | wide, still | the ring runs outward (11.875 to 13.375); what it passes spins once like a card and is blank. He takes his arms back to his breast (13.625), eyes still shut |
| 14.375 to 19.375 | close, the same framing | he opens his eyes (14.875); his hand goes out (15.875) and touches the cheek (16.25): it rocks like a sheet of paper; he is sad and does not move. From 17.625 the blue comes up behind him; he feels it, turns round and looks up (18.375) |
| 19.375 to 23.625 | the same wide picture | the blue rises before the page and covers sun, arch and tear; the crowd stays where it stood; the whole Form is there at 21.875; its arms open pair by pair 22.1 to 23.5 |
| 23.625 to 25.875 | close | his face, the faces of the Form above him where he looks. He leans back to look higher (24.0), and so the robe slides from his shoulders (24.375), hangs a moment, falls (gone at 25.5) |
| 25.875 to 28.375 | from behind | a small man in blue and tan. One step back, still looking up (26.375); the floor cracks (26.75), breaks under his foot (27.125); he holds on to the Compass with both arms and stands on the edge (27.375); goes over slowly (27.875) |
| 28.375 to 31.0 | no cut; `fall.py` | the tower slides away up and to the left; he falls into the starry breast, both arms round the Compass, turning over once; gone at 30.7. Last frame: the stars of s13 |

## Sound events (second: what is heard)
0.3 to 1.6 long paper roll | 1.6 the light of the tear, near | 1.75 the monk steps off the edge | **2.25 he lands** (gong, very soft) | landings: **4.0 turtle man, 4.875 the lord of Mexico, 5.75 the elephant demon, 6.625 the winged head comes to rest (wings from 5.75)** | with each a piece of paper slides in: 4.25 to 4.875 right, 5.125 to 5.75 left, 6.0 to 6.625 from above | **6.625 all still, all look at him** | 7.5 to 7.875 the turtle man leans in, cloth | 8.0 a small friendly sound | 9.125 his palm goes up, cloth | 10.0 he shuts his eyes, breath held | 10.5 to 10.875 the Compass goes up | 10.875 to 11.125 thin ringing, the circle | **11.875 to 13.375 the ring runs outward, one people after another falls silent, flapping paper from the middle to both sides** | **13.375 to 17.6 silence** | 14.875 he opens his eyes, breath in | **16.25 hand on paper**, to 16.75 the sheet rocks | 17.625 very low breath begins | 18.375 he turns, one swish of the robe | 19.375 to 21.875 the tone opens until the whole Form is there | **22.1 to 23.5 nine pairs of arms, from the bottom up** | 24.0 he leans back | 24.375 to 24.75 the robe slides, 25.125 to 25.5 it falls | 26.375 one step | 26.75 to 26.875 stone cracks | **27.125 it breaks**, bits fall to 27.9 | 27.875 he goes over | 28.375 to 30.7 the fall, only stars | 30.6 one star gleams where he was

## How it is made
- `scene.py`: all shots, times in one block at the top. `ot(t)` turns the time of the film into the clock of version 1 for the Form (design, colours, faces and arms untouched), `fclock(t)` the same for the fall. `fool12.py`: one puppet for hugging, pushing away, lifting the Compass and falling (rig and arithmetic of s13, own copy in assets/cut/s12/foolhug); his fists are always computed ON a leg of the Compass. `fall.py`: the fall. Version 1: `v1/`; version 2: out/versions/s12_c1r1/.
- The tear is `kit/tear.py`; wide: middle (-588,-172), radius 202; behind him: (-650,-175), 300. It is not blanked by his circle; the blue covers it.
- `WHO` holds each people's place in both pictures. Gone since version 2: the red beast, the white three-eyed one, two of three Mexicans, one elephant, the great bird, one winged head, all bowing of the blank crowd (they stay as they stood).
- **When s11 is new, render s12 again:** the first 1.6 seconds show its last picture; setup fetches it by itself (assets/plates/s12/end11.png).

## Decisions
- 31.0 s, the director's longest length of 14:54. The 35 s of the first repair are in out/versions/s12_c1r2/; the 4 s came from the arrivals, the turned back and the fall, not from the smile, the circle, the touch or the Form.
- The arrivals are no longer in the wide picture: he stands large in front, so that his fear is seen while they come. The wide picture is first seen when his circle runs out.
- Wonder has a small open mouth, shock a wide one (`AWEM`).
- The fall has no cut before it: same drawing, same size, same place, same stars; only the camera goes with him.

## Weak spots
- 2.75 to 6.6: the arrivals overlap (as ordered): one is in the air while the next stands in the light. The lord of Mexico is out of sight behind the Fool for one pose (4.6); the winged head passes in front of the elephant demon (5.9).
- 19.375 to 23.625: before the Form he is small as a doll (the brief wants it); his face is read in the shot before and after.
- 23.625 to 25.875 is shorter than a face shot should be (2.5 s); seen from behind, his neck is a cut edge laid on the back of the coat.
- 25.875 to 28.375: his face is about a tenth of the frame; the accident is read from the floor and the body.
- 29.0 to 29.2: his lower shoe comes close to one of the giant's hands; nobody is meant to hold him. 29.6 to 30.2: those hands are enlarged and a little soft.

MOVED: every time after 1.5 s, see the list above. Last frame unchanged (the stars of s13); first frame is the last picture of the s11 of 14:50.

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
