# s27 Hell lands on the valley: the order (version 3, new scene)
**Rules here:** this is a CHAOS scene. Section 3 of research/pass3/chaos.md replaces rules 2, 4, 6, 8, 9 and 10 of docs/ACTING.md; `tools/acting.py` need not say PASS, `tools/chaos.py sNN` must (no more than two light-dark changes a second, big hits at least 4 s apart, 40 to 70 % of the picture changes from pose to pose, with short rests). Do NOT make it calm again. Warm hell, and cold light only on him and the hole. One current in each shot, one main event for everybody, in the third of the picture where the current leads. Demons of all cultures, Europe about a third (rules in research/pass3/world_demons.md section 1; Pazuzu, Lamashtu and the Sri Lankan masks stay out). Really frightening is right, blood and gore never, and everybody comes back unhurt.
**Shared tools, use them, do not build your own:** kit/flow.py (crowds, bursts, far masses, hidden events as a table, hits), kit/gags.py (the running jokes: always the same persons), kit/chaosfool.py (him: STOP, PULL, PUSH, HANDS ON THE HEAD, SHEARS), kit/paperdevil.py, kit/tear.py.
**Hidden events** (chaos_plan.md section 2, the rows of this scene): first the main event of each shot, then the starred rows of the running jokes, then others as many as the picture bears. If a still cannot be read with a squint, hidden events go out first.
Solomon: "chaotic and too busy", "WOAH", "tons of demons terrorizing", "a few funny or interesting or wild things happening around the scene, at different sizes, in different layers, all at once. Someone with a sharp eye or someone who watches multiple times might see new things each time."

**Feeling:** the world itself is hit. Solomon: "Love it. Paper tearing, burning chaos, so fun." **The one picture:** the edge of one painting cutting into another.
**Beats:** chaos_plan.md, H2. 2a (0 to 2.5) the frame of 0:45 (first frame of s02), peaceful; a shadow with a straight edge crosses the fields; all animals have stopped and look up; the ploughman takes off his cap and looks up. 2b (2.5 to 4) low, from the side: a whole other painting, burning and brown, with its own horizon, comes down edge first and cuts into the ground; HIT; two poses of nothing. 2c (4 to 8.5) the valley crumples like paper (the movement that was tried first: see the last section "What the test gave" below). 2d (8.5 to 10.5) near: he stands with one foot on each painting and they drift apart; PULL at both edges, `worry`; the Compass sticks beside his foot. 2e (10.5 to 13) far back, the whole page: two paintings locked in one torn frame, both burning, demons at work on both; he is a red dot against the cold hole. Smoke closes; hard cut to the peaceful yard of s28.
**Material:** the burning land assets/plates/hell3 (seven layers, layers.json; it has soft filled places: not for close views), figures of assets/cut/hell3 and demons3.

## What the test gave (judged by the director, 27 December)
**Chosen for 2c: way B, the paper theatre** (`scenes/s27/wayB/crumple.py`, test `research/pass3/img/crumple_B.mp4`, calls: `import sys; sys.path[:0]=['scenes/s27/wayB','scenes/s02']; import crumple; S.cr=crumple.Crumple(S)`, `S.cr.draw(t)`, t from 0 to 4.5). Torn vellum rims and the glowing line of the burn look made by hand, and it stays sharp. Way A (`wayA`, 3D) stays where it is and is not used; do not delete it.
Set `crumple.HIT=False`: the blow happens in 2b. Cut into 2c just before the crest comes in (its time 0.35).
**To mend in it, in this order:** (1) 1.5 to 3.0 s is a heap of green shards of one size: fewer and larger ones, and one clear leading shape that runs from left to right; (2) thrown people get flung limbs and a face of fright instead of their walking pose; (3) the sower and the horse apart; (4) the painter from s02 sits and paints calmly on her shard while it carries her past (V11), taken over from way A, where it was the best joke; (5) the towers of the castle not stretched; (6) from 3.3 s to the end it is nearly still: one late event, for example the last tower breaks off and the burning line eats on to the right.
**2b and 2e** use the same two hell sheets and the same burning edge, so that it is one event. The dark red ground in gaps before hell arrives: bare vellum instead.

## The shared tools are ready (27 December)
Pictures: docs/cast/gags.jpg, docs/cast/chaosfool.jpg, docs/cast/paperdevil.jpg, tests research/pass3/img/flow_test.mp4, gags_test.mp4, chaosfool_test.mp4, paperdevil_test.mp4. How to call them: the text at the top of each file in kit/. What the director saw in the tests:
- kit/flow.py: burst and stream are strong. Take a crew of 100 or more for a burst, or twins show. Figures above about 600 px that must seize something need a real drawing or hinges, the bend of the paper is not enough. In night pictures give every group its own patch of light, or it turns brown on brown.
- kit/chaosfool.py: use STOP, STOP2, AFTER, SHEARS, HEAD and SPLIT. STAND, BACK and SIT are weak, only for a moment or far away. No figure passes in front of his face or his feet.
- kit/paperdevil.py: place him well to the side of the row; `fold=20` to `30` where it must read as folded paper.
- Read scenes/s26 (NOTES.md and its final) as soon as it is there: it is the standard for density, light and size of the figures.

## The director has seen your first preview (27 December, 05:25)
(1) 3.8 to 6.5 s: the great fold that rises is as regular as a fan or a chequered blanket. It looks like computer graphics and it gives away the folded land of s15, which comes later and lives on exactly that order. Here paper is CRUSHED: crooked creases, pieces of very different size, torn ends, no repeating stripes. The first crest of way B (its 0.75 to 1.25 s) had it right. (2) 8.6 to 10.5 s he only stands there with folded arms. He must hold the two paintings by their torn edges, one in each fist, and pull them together with his whole body while they slide apart: legs spread, the gap growing under him. (3) 2.7 s is calm and small; the blow at 3 s needs one shadowed moment before it, then the slab. The end, two paintings in one burning frame, is excellent: keep it.

## FINISHING ORDER (27 December, 10:00), after three viewers saw the whole film. It outranks everything above it.
Do only this; everything else in the scene is accepted and stays. First and last frame stay as they are unless a point says otherwise.
1. **The ploughman being taken is the heart of the scene and is buried** (now about 5 to 6.5 s). Take the headless dancer with the arms up out of the foreground (he may dance far behind) and give the freed second to this: the red winged devil seizes the ploughman, lifts him, we see his frightened face large and clear, and the devil carries him off up out of the picture. Nobody passes in front.
2. **The king between the two paintings (about 7.6 to 10.1 s) looks like a flat, calm paper doll.** A frightened, straining face (teeth, brows, from the chaos faces), the whole body leans and jerks with each heave of the gangs, the robe tears a little at one seam, his feet slip. No squeezing or widening of the body like rubber.
3. The flight along the crest stays. Length stays or gets shorter.

longest length 12.25 s

## REPAIR OF THE ABDUCTION (29 December, 11:40). It outranks everything above it.
The big change of this morning is good (one event, large, dark behind, face held), and the king is much better. One thing must go: **from 5.25 to 6.75 s the devil holds the bent man from behind against its belly, and that reads as sexual. Nothing in this film may read so, not for one pose.**
1. New hold: **the devil is ABOVE him, in the air, wings wide.** It has him by the scruff of his coat (or by both wrists) with stretched arms; he hangs upright below its feet, turned to us, clear air or land between the two bodies. His legs kick, his arms reach down for the plough, the same frightened face (wide eyes, open mouth), a quarter of the frame high, held about 1 s. Then up and out of the picture. At no time does its body touch his, nobody is bent over, nobody sits or stands behind him.
2. 4.5 to 5.25 likewise: it catches his boot or his collar from above or from the side, never from behind at his hips.
3. The devil is a flat drawing with a mild, almost smiling face: give it a frightening one (open jaws with teeth, a glowing eye, from the project's own cut demons or the chaos kit) and some shading, so that it stands beside the painted man. If another winged demon in assets/cut/hell3 or demons3 does this better, take that one, as long as the red ones who pull at the king still fit.
4. The man's legs and coat in the near view: no pale paper rim that is thicker than elsewhere, not softer than his face.
Look at EVERY pose from 4.0 to 7.0 s at full size as a stranger would. Everything else stays, length too.

longest length 12.25 s


## LAST ORDER (29 December, 12:35), after three viewers saw the fourth rough cut. It outranks everything above it.
Do only this; everything else is accepted and stays. First and last frame stay unless a point says otherwise. Check every changed pose at full size with this question: could a stranger read it as sexual, as gore, or as mocking a living religion or a people?
1. About 8.0 to 10.1 s the stretched strip of green land runs across the FRONT of his robe, so that his body looks cut open with a landscape in it. The strips end in his fists or run behind him, never over the body.
No time moves.

longest length 12.25 s
