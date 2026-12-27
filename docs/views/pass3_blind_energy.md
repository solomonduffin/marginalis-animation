# Blind view, pass 3: where the film is alive and where it is not

Film: `out/film/the_margin_v2_small.mp4`, 9:20. Sound ignored.

**How blind this really was: not fully.** I opened no notes, scripts of the film, history or git log. But the brief reached me with background attached that I could not unsee: the text of a second critique of this film (among other things: the opening gets still, the birds are good, after the portal it is too calm, 4:35 to 5:35 is slow, the Aztec god scene is not liked, the Fool is not wanted at 7:00 to 7:11), the titles of a few commits and two lines of a memory index. So where I agree with that critique, do not count me as an independent second voice. Count the measurements and the exact times; those do not depend on what I had read. The names Fool and Aztec also come from there.

I watched still sheets (two frames a second everywhere, four to eight a second in about a third of the film), not running playback. Rhythm is judged from those and from the numbers.

## How it was measured

`out/check/blindA_motion.py` (per second, result in `blindA_motion.csv`), `blindA_regions.py` (per scene), `blindA_heat.py` (which figures move at all; pictures `out/frames/blindA_heat0.jpg`, `blindA_heat1.jpg`, red = moves).

- **Change**: mean absolute difference from frame to frame, 320 px wide, grey values 0 to 255. Camera moves count.
- **Alive**: share of the picture that changes from one pose to the next (3 frames) after the camera move has been taken out. This is the number for "how much is going on".

Limits: flashes and moving layers of depth count as alive. The petals of the portal shimmer all the time and flatter every shot they fill. Very faint movement falls below the threshold. Whole film: change 4.2, alive 7.5 % in the middle second.

## 1. The excitement curve

0 = I reach for my phone, 10 = I sit up.

| Time | What | Score | Change | Alive % | Why |
|---|---|---|---|---|---|
| 0:00-0:08 | candle, book opens, dive into the page | 6 | 6.3 | 10 | A promise, and a real camera move. |
| 0:08-0:17 | boat | 2 | 0.6 | 2 | Drifts in, then I am looking at a postcard. |
| 0:17-0:25 | mowers | 2 | 0.4 | 2 | A few scythe strokes, then everybody stops. |
| 0:25-0:34 | threshing yard | 3 | 0.4 | 1 | The flock of birds is the only event. |
| 0:34-0:45 | winter, night falls, windows light up | 5 | 0.7 | 1 | Hardly moves and works: something changes, a mood arrives. |
| 0:45-0:59 | dog and butterfly through the village | 7 | 6.6 | 14 | A chase pulls me through; the world finally breathes. |
| 0:59-1:17 | Fool, snail, pratfall, ignored | 6 | 4.7 | 12 | The fall is good; the Fool's showing off to people who do not look goes on a bit. |
| 1:17-1:32 | dark wood, eyes, spark | 6 | 3.1 | 11 | Clear pull, 1:23-1:28 is one held pose. |
| 1:32-1:44 | cave, giant stone hand, painted people | 5 | 2.4 | 10 | Lovely place, polite conversation. |
| 1:44-1:57 | takes the compass, first circle | 7 | 3.2 | 8 | Dropping the stick for the gold hurts; the red man goes grey. |
| 1:57-2:10 | stage: bread, roof | 7 | 5.7 | 16 | Cause, effect, joke, next. |
| 2:10-2:21 | crowned | 5 | 2.4 | 10 | Tableau. |
| 2:21-2:34 | remakes the land | 6 | 2.0 | 7 | Good idea a stroke; the house flattened with the man inside is the best of it. |
| 2:34-2:45 | portraits, poppy | 5 | 2.5 | 5 | Quiet cruelty, right to be small. |
| 2:45-2:56 | tower shoots up | 8 | 9.8 | 21 | One upward rush through a building site. |
| 2:56-3:09 | throne, the stick is thrown down | 8 | 10.7 | 29 | The best cut in the film: hand opens, long fall. |
| 3:09-3:22 | gold statue, man turned to gold | 5 | 3.7 | 7 | Sinister idea, crowd on a conveyor. |
| 3:22-3:36 | mirror | 6 | 3.0 | 10 | Calm, and the calm is menacing. |
| 3:36-3:47 | cosmic machine | 7 | 8.0 | 19 | Scale, spiral eyes, the grin. |
| 3:47-4:00 | drills through the page, faces push up from below | 8 | 3.9 | 12 | Dread done properly. I lean in. |
| 4:00-4:05 | **the tear** | 8 | 8.1 | 30 | Hits for two seconds, then the shapes wait. |
| 4:05-4:13 | five guests, one after another | 6 | 7.3 | 24 | Loud, but it is a slide show. |
| 4:13-4:20 | hole closed, bursts open again | 8 | 7.9 | 21 | Best joke of the disaster. |
| 4:20-4:26 | mouth of hell, demon, devil | 7 | 7.2 | 23 | Big. Then the devil poses for 1.7 s. |
| 4:26-4:37 | cat band, angels, animals, giant snail | 5 | 9.1 | 20 | Moves a lot, threatens nobody. A carnival. |
| 4:37-4:45 | hell mouth in the garden | 4 | 3.7 | 12 | Demon steals a hat, rabbit pulls up a tree. |
| 4:45-4:58 | house swallowed, light blown out, dark, Fool wipes brow | 3 | 1.9 | 6 | The world ends and the film lowers its voice. |
| 4:58-5:09 | sunny town, goat, painter and devil | 3 | 6.3 | 11 | A new sketch in good weather. Most of the motion is the snail wiping the picture. |
| 5:09-5:21 | plugs the hole with the sun, red sky | 5 | 2.1 | 13 | Strong idea, slowly acted; red sky is wasted on a shadow play. |
| 5:21-5:37 | visiting gods, turned white | 3 | 1.5 | 6 | People being introduced to each other. |
| 5:37-5:50 | the thousand-headed one, Fool falls | 6 | 4.7 | 11 | Arrival big, then a wall of faces that never move. |
| 5:50-6:00 | falls into blue, rings of angels | 8 | 5.3 | 18 | Finally something I could not have predicted. |
| 6:00-6:13 | angel offers a hand | 5 | 5.2 | 10 | Tender, right to be calm, a good third too long. |
| 6:13-6:20 | through the sun into the burning city | 9 | 9.3 | 27 | Real speed, real change of world. |
| 6:20-6:37 | giant and his hand | 3 | 2.2 | 5 | The wildest set, then two parked figures. |
| 6:37-6:52 | grey plain, land drawn again | 5 | 1.9 | 4 | A rest after the smoke; the paper now has thickness. |
| 6:52-7:03 | land folds, becomes a planet | 9 | 6.0 | 19 | The rules of the picture break in front of me. |
| 7:03-7:14 | rings, sphere, winged eye | 8 | 5.2 | 19 | Strange and beautiful; the little figure at the left only blocks it. |
| 7:14-7:32 | scan, trade of compass for stick | 6 | 1.4 | 6 | Scan strong; the trade runs 12 s for one decision. |
| 7:32-7:46 | burnt page, crown thrown away | 7 | 6.3 | 11 | Earned silence. |
| 7:46-8:00 | stick comes home, colour returns | 7 | 2.0 | 4 | Smallest motion, biggest feeling. |
| 8:00-8:22 | the guests come back one by one | 4 | 2.2 | 6 | A second roll call, same order of business. |
| 8:22-8:40 | sews up the hole | 7 | 2.4 | 8 | The pull from 8:32 is satisfying. |
| 8:40-8:52 | picture grows back | 7 | 5.3 | 10 | Payoff, hats fly off, gold man thaws. |
| 8:52-9:09 | life in the margin | 5 | 5.0 | 6 | Sweet, long. |
| 9:09-9:20 | snail climbs out, book shuts, candle | 7 | 4.2 | 9 | Good last joke. |

Shape in one line: slow start, good climb from 1:44 to 4:20, **falls off a cliff from 4:26 to 5:37**, climbs again in two jumps (5:50, 6:13) with a hole between 6:20 and 6:52, lands well.

Number and feeling disagree in two places, and both teach something. 4:26-4:37 is among the busiest stretches in the film and scores 5: moving is not the same as mattering. 7:46-8:00 is among the stillest and scores 7.

## 2. Too calm, and rightly calm

**Worst mismatch: 4:37 to 5:37, and inside it 4:45 to 4:58.** The end of the world has begun; the minute has change 2.9 and alive 9 %, against 8.1 and 23 % in the 37 seconds before. From 4:45 to 4:58 it is 1.9 and 6 %. The stretch where the Fool throws a stick off a tower (2:56-3:09: 10.7 and 29 %) shakes the picture more than hell on earth does. I read that as: the film thinks the stick matters more. For the story that may be true. For the eye it is upside down.

Other mismatches, in order:
- **5:21-5:37**, gods of other peoples come through a hole in the sky: 1.5 / 6 %. They step out, find a place, stand. The Fool stands beside them holding the compass.
- **0:12-0:34**, the living world we are meant to miss later: twenty-odd seconds at about 1 %.
- **6:20-6:37**, a giant as large as a city: 2.2 / 5 %. The giant looks, puts down a hand, takes it away.
- **4:02.6-4:04**, the shapes in the fresh hole: hover for a second and a half (alive falls to 3 % at 4:03). As a held breath that is a fine idea, but what is released is one visitor at a time.
- **4:58-5:09**, straight after darkness and a stolen sun of a crown: blue sky, clean town, a goat takes a hat. The disaster resets to zero.

Calm is right here, leave it: night in winter (0:38-0:45), mirror (3:22-3:36), drill and the bulging page (3:47-3:58), angel's offer (but shorter), grey plain (6:37-6:41), everything from the burnt page to the return of colour (7:32-8:00), the end.

## 3. Cardboard

Checked with pose counts and the red maps, not only by eye.

- **0:12-0:17 boat**: the hull drifts on by hairs until about 0:15.8. One rider lifts an arm, the lute player a hand, and all are done by 0:15.5. The paddle does not paddle. A swan slides in at the bottom left at 0:16, when the scene is over.
- **0:21-0:25 field**: the man in red makes his last real stroke around 0:21, the one in orange at 0:22.5, the woman at the right edge at 0:21, the man on the cart at 0:18. For the last three seconds only a butterfly lives. A scythe standing still in the grass is the worst frame for this.
- **0:25-0:34 yard**: the man in blue with the flail stops at 0:29.4 in mid-work, the one in red at 0:28.7. The baker in the blue hat and the pigs at the trough: **no pose change found in the whole scene**. The birds take over at 0:29.5, so the men seem to have been switched off to make room.
- **2:10-2:12 adoration**: the big kneelers at the front stay stiff, also while the crown rises between them at 2:11.3; the small crowd behind them sways.
- **2:54.5-2:56 throne**: the Fool is a statue, only the halo turns.
- **4:03-4:04**: the shapes in the hole; the tall winged one does not stir.
- **4:10-4:11**: the block of faces of the thousand-headed one is frozen, only the arms fan.
- **4:23.6-4:25.2**: the big devil, one slow change from scowl to grin.
- **4:37-4:38.2 garden**: four people in hats, one blink in a second and a quarter. Meant as "before the storm", reads as "not started yet".
- **4:38.6-4:41.9 garden**: a mouth of hell the size of a cathedral lands next to them. Nobody runs. Each of the four gets one reaction, hands to the head, and only once their own hat is gone (4:40.5, 4:41.7). Until then the woman in purple and the boy at the left stand a few steps from a demon and the flames and only sway. They mourn a hat, not the end of the world. This is the most damaging cardboard in the film.
- **4:37-4:54 Fool on the tower, top left**: a thumbnail watching. No attempt to do anything.
- **4:45-4:48 house**: a black thing eats it; whoever is in the lit window never reacts.
- **5:00-5:02 town**: the man in green, the painter, three people on the wall: waiting for their cue.
- **5:18-5:21**: the shadow crowd. It should be the horror picture and is a backdrop, only the stick moves.
- **5:42.5-5:45.4**: thousand-headed one in close-up: **no pose change at all** in three seconds, in the shot made to show it off. The arms hang like oars.
- **6:25.5-6:29.4**: the giant's hand: **no pose change at all** for four seconds next to the Fool. A prop.
- **7:20-7:30**: the winged eye's hand and lids move, all the rest is furniture.

## 4. The biggest event

The tear, 3:59.5 to 4:05. Preparation is excellent: the hole in the sun's forehead, the thread of light, gasp, things pushing up under the paper from 3:54. The burst itself (4:01.2-4:02.2: tower breaks, Fool is thrown through the air, cracks run into the frame) **hits**. It hits for about two seconds.

Then:
- 4:02.5-4:04 shapes hold still, white flash.
- 4:05-4:12.4 devil, stone hand, golden angel, thousand arms, winged eye. Always the same spot, always about a second of posing, always off past the camera. After the second I know the pattern; after the third I count.
- 4:13-4:20 the hole is closed and springs open. Very good. The Fool grabs their head, and holds that pose for over a second.
- 4:20-4:37 hell opens, then cats with trumpets, then angels drifting up out of the frame, then a walk of funny animals, then two seconds of snail shell as a curtain.
- 4:37-5:37 five separate small sketches (garden, dark, town, sun, gods), each with one gag, each with its own calm beginning, the hole now the size of a coin in the corner.

What I expected and did not get:
1. **All of them at once.** Never once are there more monsters than I can count.
2. **Something being destroyed.** One tree, one house, one statue, a few hats, a candle's worth of light. The chequered fields, avenue, city and castle the Fool spent a minute building stand untouched behind it all. That was the thing to break.
3. **People in terror.** I know the painter, the reader, the builders, the boat, the dog. Nobody flees; the most I get is four people missing their hats. The painter paints a devil who sits for a portrait. As a single joke in the middle of panic that would be brilliant; here there is no panic round it.
4. **The Fool fighting it.** Three gestures in ninety seconds: close the hole, wipe the brow, plug it with the sun. In between they watch.
5. **The page itself giving way.** It cracked at 4:01 and then behaves. The frame, the border and the ground never shake again.
6. **A rise.** Each sketch starts lower than the last one ended.

## 5. The five moments with the most life

1. **3:03-3:08 the stick is thrown** and falls past clouds, robe, wheel, workers, earth, into the red city. The film goes back over everything we just climbed, at three times the speed.
2. **6:52-6:58 the land folds** into ridges, rises, curls into a ball. The ground stops being ground.
3. **6:14-6:19 into the sun, out over the burning city.** Two worlds in five seconds and one unbroken pull.
4. **4:15.5-4:17.5 the smug smile, the gold line snaps, the hole bursts back.** Expectation, a tiny ping, catastrophe.
5. **1:01.5-1:02.6 the Fool trips over the snail.** One second, whole body, full weight.

Close behind: the dog with the letter (0:48-0:54), bread piling up (2:03-2:05), the thread pulling the hole shut (8:32-8:36).

What they do that the dull ones do not:
- **One thing causes the next in the same shot.** The dull ones put things side by side.
- **Something travels a long way** through the picture and takes the camera along. The dull ones happen on one spot in front of a fixed camera.
- **A body loses its balance.** The dull ones have figures upright, moving a head and one arm.
- **The world answers.** Ground, paper, building change. In the dull ones the background is wallpaper.
- **They get out while still moving.** The dull ones finish the action, then wait for the cut.

## 6. Three changes, in order of effect

1. **Make 4:04 to about 4:55 one flood instead of a row of visits.** Start at the top: everything comes out in the first five seconds, overlapping, from several cracks, too much to count, page and camera shaking. No portraits, no empty blue sky; they pour straight into the land the Fool built and break it: avenue, chequered fields, castle, portraits. Have two or three things happen in every picture, big in front, small behind. Only then thin out, and let the hell mouth, devil and the rest have their single shots as breathers. Cut or shorten what stops the flood: the shell curtain (4:35-4:36.8), the empty garden (4:37-4:38.2), the house (4:45-4:48), the sunny reset (4:58-5:03). Target to check against: alive above 25 % for most of that minute (today 9 %), and more than 2:56-3:09.
2. **Give it victims and a Fool who fights.** The people we know run, hide, get carried off, cling to things, from one picture to the next, and everybody in reach reacts. The Fool is in the middle instead of on a post in the corner: closing one hole while two others open, pushing back, being dragged, each fix making it worse. The compass gag at 4:13-4:20 is the pattern; there should be four of those, faster every time. The sun plug at 5:09 is then the last and most desperate one.
3. **No figure stops before the cut.** Everywhere, but first in the opening (0:12-0:34) and in the two big creatures (5:42-5:45, 6:20-6:32). Opening: a second line of action in each picture that crosses it and hands over to the next (as the dog does at 0:46), work that goes on through the cut, pigs and baker alive. Creatures: faces that turn and answer each other, a hand whose fingers do something to the Fool. And cut on movement: the opening pictures lose nothing if they end two seconds earlier or keep going for those two seconds.

Do not raise everything. If the flood is really a flood, the mirror, the angel, the grey plain and the burnt page get stronger without a single change.
