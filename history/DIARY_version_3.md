# Log of the third pass: the build of version 3
| time | what |
|---|---|
| 27 December 2026, 00:18 | Start. Read the handoff, Solomon's words, the changelist and the plans; watched version 2 and the moving tests. RTX 4080 (12 GB), 413 GB free. Low render settings, and they stay |
| 00:22 | The two untried movements first: the valley that crumples like paper (two ways side by side, the better one stays) and the flight along the river of devils. Beside them the shared tools: crowds (kit/flow.py), running jokes (kit/gags.py), the Fool in the chaos and the paper devil |
| 00:28 | Orders for all 27 new or changed scenes are written (last section of every DIRECTOR.md), a benchmark picture for every one (edit/bench.json), the new order of the film in edit/film.json: 10:41 |
| 00:30 | First rough cut of the whole new film, with the tests of the research as stand-ins |

## Decisions of the director
- The gauntlet is back as a workflow (edit/workflows/gauntlet.js): a stranger who retells the scene, a blind critic with the benchmark picture and the older version, a repair; at most four rounds.
- The white pause at the end of the ritual (s09) is cut away; its last picture is the column of light.
- The bar line that ends the Stave (s36) is the Fool seen edge-on in s37; its place is that of the draft.

## 27 December, 01:50: the risky tests are in
- **Crumpling valley:** both ways work. Chosen: way B, the paper theatre in our own engine (torn vellum rims, glowing burn line, hits within half a second, sharp). Way A (3D) has the better depth but looks like computer graphics, its hit is weak, and it stays unused. Its best joke comes over: the painter who paints on calmly while the ground carries her past.
- **Flight along the river:** accepted. The four painted places can be told apart, the statue leads the eye. To mend: his arms at the start, hell at the end too evenly red-brown, the horn rising at the end.
- **Tools:** kit/flow.py, gags.py, chaosfool.py, paperdevil.py work. Weak poses are named in the orders.
- Opening, s08 and s09 are through their first or second round. s36 beat its benchmark in both blind pairs.
- Rule kept: s26 is built alone first as the standard for the other chaos scenes.

## 27 December, 04:50: five new scenes judged
- **s26 The burst** is accepted as the standard: he is always readable in red before the white heart, the crowd goes in arms, one big creature at a time does something to somebody. The other six chaos scenes copy its numbers.
- **s16 The Geometer** (new first half): rings lie down and become its wings; the wood goes to dust, only the shadow stays and opens its eyes. Accepted.
- **s37 The Fool gets a back:** he finds out that he is solid, and that he is hollow behind. Accepted, last repair running.
- **s40 The rose window**, **s33 The Reader**, **s36 The Stave**: accepted, last repairs running.
- Given out at 04:45: s27 to s32 side by side; s34 and s15, then s39, s35 and s38. Neighbours agree on one shared still first.

## 27 December, 05:05: the first six scenes are through
- **Nose of the king (s08, s09):** looked at old and new side by side at full size: the same crazed person, no caricature. It is still the hooked one in the close views of s06 and s07, so both get the same patch (the accepted list says s03 to s08).
- **s37** better after its repairs: he turns, finds the hollow back, tries to climb back into his outline and is too thick for it.
- **s33** has a real temptation now: he holds out his open hand, then clutches the Compass, and the black hand closes.
- Still open: the Compass lies on the floor at the end of s09 and is in his fist at the start of s26 (finishing round).

## 27 December, 05:25: first previews of the six chaos scenes
All six hold together as scenes already. Best: the head in the threshing floor (s28), the sun as a cork (s29), the bull and the stars (s30), the crowd of lights before the many-headed one (s32). Corrections written into the orders: s31 (paper devils at the climax thin out to haze, must be solid, larger, fewer), s27 (the great fold is too regular and gives s15 away; he must pull), small ones for the others.
Nose: s06 and s07 have it too and go through a round of judges.
- 05:27: s06 and s07 through the judges: both understood; in the blind test old nose against new nose the new one was picked both times. The strangers' other notes are about accepted parts and stay unanswered on purpose.
- s26 is final after three rounds.

## 27 December, 05:42: opening final, s15 in repair
- s21, s22, s23, s24, s02 and s40 are final. In s24 the builder went beyond the order (a cut to a nearer view, so that the flake in the hand is seen; the older man lays the bundle on the younger one's back): looked at it, confirmed, it is the better scene.
- s02: the Fool's straight arm at 22 to 24 s stays, he was to be left as he is.
- s15 (18 s): story clear, but the wall behind him at the blanket loses the place, and the Marotte appears from nowhere: both in the order now. The trim in edit/film.json is gone.
- s40 to s16: no visible change at the cut.

## 27 December, 09:45: the six chaos scenes, the visions and the mending have been looked at
- s27 to s32 went through two rounds (s31 three). Looked at every one on a sheet. Accepted: the corrections of 05:25 are in (the crushed valley no longer gives s15 away, the red devils pull the two paintings apart, the sow runs, solid paper devils, three claps).
- The blind critic still prefers the old paintings in most pairs. Clearest chaos scene for strangers: s29 (sun as a plug). Least clear: s30, both strangers said NOT clear.
- tools/chaos.py: s27, s28, s29, s31 pass; s30 and s32 have one point each to look at (s32 is meant to be quiet from 7c on).
- Flicker: one builder found that kit/tear.py can leave old pictures in reused layers (cured inside s30). A test for flicker over s09, s13, s15, s17, s18, s26 to s32 found nothing except a short spot in s30 at 3.1 s.
- s34, s35, s15, s18, s19 looked at: accepted as they stand, s34 and s19 are still in their last round. The stranger still calls s15 not clear (whom he reaches for); after that report the Marotte was put larger and at his side.
- s27 is 12.2 s now, edit/film.json follows.

## 27 December, 09:45: third rough cut (10:40), three viewers
- out/film/v3_rough3.mp4 looked at from 3:56 to 5:46 as one run: works; calm fields and dark breathing places between the blows.
- s39 (first build, 13 s) looked at: the dragon of all his days is there, younger selves in it. Judges follow.
- s38 Two doors stays in: it is built beside the last repairs and keeps nothing waiting.
- The three whole-film viewers (stranger, editor, auditor with Solomon's points) began on the third rough cut; s38 is a stand-in there.

## 27 December, 10:00: three viewers saw the third rough cut; the finishing round
- The stranger told the whole story correctly, with the wound (the raised book) as its motor. Auditor with Solomon's points: solved 2, 3, 5, 7, 8, 10; partly 1 (the boat), 4 (fear), 6 (top of the scale), 9 (jokes too small on the last page).
- Editor: "The film is no longer too calm. The problem has moved: it is now 6:33 to 8:32."
- Orders written into 13 scenes (last section of DIRECTOR.md): boat gets one event; the ploughman's abduction is cleared; he runs after his statue in the ride; garlands shorter; robe gets its own beat; card hand, finger page, loom, stave, days and rose window shorter by about 11 s together; thread out of a clean tear in the jacket instead of a gash at the throat; larger jokes on the last page.
- My own mistake: the Marotte stood in s15 from the first second (my order of 05:40). Now she is only a drawing there that does not answer.
- Not followed: shorter opening pictures (Solomon likes their length), angel scene (Solomon: leave its length), shorter Geometer lines (Solomon loves them), the calm farmyard (contrast), the cave s04 (looked again: the grey child is held 2.4 s), the Fool in the finger page (Solomon: he need not always be there).

## 27 December, 12:40: pause
Solomon's usage ran out; all agents stopped, nothing lost. State and next steps: docs/RESUME.md.

## 29 December, 10:45: the build goes on
- Solomon asked to go on. Seven finishing orders and the gauntlet of s38 started at 10:38, s34 and s16 at 10:41.
- Compass between s09 and s26: it lies on the floor, the burst throws it up after him, turning over, and he catches it (s26, 0.625 to 1.125). Final of s26 rendered, length the same.
- 11:45: s21 (goose lands in the boat), s31, s34, s16, s15 and s18 through the finishing round, looked at on sheets, accepted. s27 and s30: chase and king are much better, but in both new abductions the devil held a person from behind in a way that can be read as sexual. Not acceptable in this film: ordered again, the devil hovers above, the person hangs upright below. Rule for every later scene.
- 12:20: s33 (the hand offers itself at once), s35, s36, s40 shorter, s32 (the robe has its own beat), s19 (the last page stands, four jokes one after another) looked at, accepted. s27: the ploughman hangs in the claws of Bruegel's winged demon, which hovers above him; s30: the woman likewise, upright, from above. Both accepted.
- s38 Two doors has its first build: clear order of doors, rings, seven of him, six bow. With its judges now.
- Hidden events (chaos_plan.md): most of the 111 are built, nearly all starred ones. No more are added: the pictures are full.

### 29 December, 12:22: the fourth rough cut (10:27) and its three viewers

s39 is accepted (11 s). `out/film/v3_rough4.mp4` was seen by a stranger, an editor and an auditor; their reports are in `research/pass3/viewers_rough4.txt`. The chaos is no longer called calm. What they still name: 6:29 to 8:19 has too little of the Fool; the giving of the Compass has almost no face; and several pictures can be misread. Sixteen scenes got a last small order (last section of their DIRECTOR.md): s04, s08, s15, s16, s18, s26, s27, s28, s30, s31, s32, s33, s34, s36, s37, s40. The many-headed holy figure leaves the two places where it was debris or a joke (s26, s18) and stays only in s32. Not followed: cuts in the opening and in the angel scene, because Solomon has decided those lengths.

Temporary sound now lies under s02, s21 to s24 and s26 to s29. No one has heard it; it is checked by times and levels only.

### 29 December, 13:19: first eight last orders accepted; a check for flashing light

s16, s18, s26, s30, s33, s34, s37 and s40 are done and looked at. The giving of the Compass has a near view of the face now; the thread is thin wool out of a seam; the red cut fingers are gold suns; the bearers of the statue are clearly devils; the many-headed holy figure is no longer among the devils (s26) nor in the farewell (s18).

New tool `tools/flash.py`: measures flashes a second after the rule of WCAG 2.3.1 (limit 3), a little too strictly, and no certificate. My order for s40 had raised that scene from 1.5 to 5, so its rushing walls are being dimmed. Slightly over in light: s01, s27, s29, s30, s32, s35; in red firelight: s27, s28, s29, s30. Not changed: Solomon wanted this chaos. Before a public showing the finished film needs a proper test for photosensitive viewers.

### 29 December, 13:51: the other eight last orders accepted

s04, s08, s15, s27, s28, s31, s32 and s36 are done and looked at, and s19 was made again on the new last page. The king's arm at the mirror is a red sleeve with fur and an elbow; the hole is shut by a torn leaf; the machine in space turns its panels and looks at us. s40 is back at 1.5 flashes a second. Still at work: the second round of s38, and the temporary sound of s15, s31, s32, s36 and s40.

### 29 December, 14:30: the picture of version 3 is complete

s38 came back from its second repair and is accepted: the floor swells like water, he becomes two, two lines of light meet and are seven, and six of him kneel to the seventh, who does not know why. s29 and s30 were made again, so that devils carry the golden king from the first picture on. All 33 cuts and a sheet of the whole film (a picture every 2 seconds) were looked at: no gap and no stand-in is left. `tools/joins.py` had still counted the scenes that left the film; repaired. In s33 a creak had been taken from the spoken part of its recording; another stretch is used now. No fresh viewer has seen the scenes as they are after the fourth rough cut.

### 29 December, 14:31: version 3 is built

`out/film/the_margin_v3.mp4`, 10:24, 34 scenes, draft settings, 1920 x 1080. s38 has its temporary sound (one door gives one tone, two doors two tones that beat). Full mix: 1342 cues, none failed, no hole, no spoken announcement; the burst is the loudest moment, but only by 0.1 dB before the gold ring in s04. The film decodes without errors and picture and sound are equally long. Now it waits for Solomon.

### 29 December, 16:07: Solomon's third critique

Solomon watched version 3 and sent seven points (docs/SOLOMON.md, last section): the sow that runs at the lens goes, the yokai stay; the beginning a little shorter; a new introduction for the Fool; no laughing at the bird on the boat and no pointing at the flock; the portal out of the angel scene; the rose window as the slow optical illusion it was in the film of the pause; about 15 seconds of mathematics without the Fool; a quicker end. Nothing was built: six readers gathered the facts for each point (research/pass4/), two fresh readers tested the handoff. Version 4 begins in a new chat with docs/NEXT_PROMPT.md.
