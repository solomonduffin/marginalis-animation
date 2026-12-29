# s34 Five red suns (12.75 s, version 3, finishing round)

A vision, without the Fool. A ruled page on which a painted village lives. Red suns with gold rims open in its meadow, the fifth inside a house whose door is barred. The view tips: the page is a thin sheet in a night of gold stars, and the suns were slices of the fingers of a huge engraved hand. Thumb and index close on the cloth and rub it, as one feels a fabric; it stands up in a fold between them. The hand sinks away, the suns go out. The man in the house kneels and feels the boards where it stood.

## What happens when
- 0 the bare ruled page of s33 (two pictures). From .083 the first lines stand on it (house, tree, plough); to .7 the village is painted on it from left to right: brown ink, then colour (8 poses a second); the meadow runs out like wet colour.
- .8 to 2.0 it lives: the dog hunts the pig along the front, the man in green walks into the meadow, the woman in orange comes from the house, three neighbours stand talking at the right, a man in yellow drinks on his stool behind his barred door, the cock flaps.
- 2.0 the first sun, before the man in green; 2.125 he jumps, everybody turns. 2.6 the second opens behind him, 2.625 he jumps again. 2.875 to 4.5 he runs right round the first sun and away to the others. 3.05 the third opens over the woman in orange; 3.0 she jumps, 3.125 to 4.125 she runs along the front to the others. 3.55 the fourth opens above the neighbours; 3.625, 3.75 they jump. From 4.5 all stand together at the right in front.
- 4.05 to 4.8 the view goes to the house. 4.625 to 5.5 he drinks, large.
- 5.3 a dot in the locked room. 5.5 the jug sinks, 5.625 he sees it, 5.875 he is up from the stool, 6.0 in the air, 6.125 against his door; there he stands trembling, the jug still in his hand.
- 6.6 to 8.3 the view tips and draws back. From 6.7 the slices rise off the page and pile up into fingers; the vellum tears round each of them and turns up in flaps.
- 8.3 to 9.5 the hold, the view stands still. 8.6 to 9.15 index and thumb close and take the cloth along, a fold rises between them and lifts the wall of the house; they touch and hold it, 9.2 to 9.45; 9.5 to 9.95 they let go and it lies flat. ONE closing, no second wiggle.
- 9.5 to 10.7 the view goes back up, 9.7 to 10.55 the fingers sink back into slices. 10.7 the view is straight above. The five go out on the whole page: thumb about 10.85, small 10.95, index 11.05, ring 11.2, middle 11.35.
- 10.875 the dog, which has crouched since 4.6, lies down on its belly; 11.125 its head goes down on its paws and it stays so.
- 11.3 to 11.95 the view goes nearer. 11.5 he steps away from the door, 11.625 kneels, puts his hand to the boards at 11.875, lifts it at 12.125, puts it down again at 12.25 and keeps it there; 12.5 he lifts his face. Nobody else is in the picture.

## First and last frame
- First: `assets/plates/s33/page.png`, whole, with the same post settings as the last frame of s33.
- Last: the quiet flat page from straight above, nearer (.595 of the distance): the whole house with the cock on it, the man on his knees with his hand on the floor, the empty meadow and trees at the right. Hard cut to s35.

## Sound events
.08 to .7 brush and pen, small, from left to right; .75 to 1.9 dog's feet and pig; 1.1 to 1.5 cock flaps; 2.0 first sun (one low clean note), growing to 2.6; 2.25 to 3.9 dog barks; 2.125 and 2.625 man in green jumps; 2.6 second note; 3.05 third; 3.0 the woman jumps; 3.55 fourth; 3.625 and 3.75 neighbours jump; running feet 2.875 to 4.5; 4.625 to 5.5 swallowing; 5.3 fifth note, indoors; 5.625 breath held; 5.875 he leaps, 6.125 his back hits the door (the jug does NOT fall any more); 5.9 to 7.0 the cock flaps; 6.6 to 8.3 the great turn: everything small gets far away, a deep breath of cloth, 6.8 to 7.7 vellum tears softly five times; 7.2 the edge lifts and the night is there; 8.3 to 8.6 almost silence; 8.6 to 9.15 cloth gathered into a fold; 9.2 to 9.45 held between two fingers, quiet (no rubbing any more); 9.5 to 9.95 it falls flat; 9.7 to 10.55 it sinks, the breath backwards; notes go out 10.85, 10.95, 11.05, 11.2, 11.35; 10.875 the dog lies down, 11.125 its head goes down (a soft sigh, or nothing); 11.875, 12.25 he pats the boards (dry, small).

## How it is built
- `clock.py`: every time, the camera (`CAM`), the height of the page on the hand (`LV`), `pinch`, `rub`, `side`, `curl` (what the fingers do), `clip` = the height above which nothing is seen (0 = flat land), and `place` = where each spot of the sheet lies: waves, torn collars round the fingers, the fold and how thumb and index drag the cloth along (`DT`, `DI` measured from the true sections). Used by Blender, the bake and the engine, so all fit. Change anything between 6.6 and 10.7 and the 3D frames must be made again.
- `hand.py` the shape of the hand, `handmesh.py go` builds it once (`assets/plates/s34/hand.npz`, 1 min), bends it with bones, cuts its true section at any height (.1 s); `rings(t)` = the five holes without the pinch. `geo.py`: copy from out/check/solid.
- `bake_land.py` (10 s): the meadow with high horizon, road, flowers, bare margin; also the dark patch under a foot and the stool. `bake_cast.py` (15 s): villagers, beasts, trees, buildings, jug, cut anew into `assets/plates/s34/cast/`: pale rim off, one ink line round every outline. `bake_house.py`: the house (10 s). `bake_lie.py`: the two drawings of the dog lying down (`lieA`, `lieB`, with the dog maker of s02).
- `discs.py` paints a section (red rings, gold rim) on the page and, while the slices rise, as the lid of every finger; `torn` the turned-up vellum; and the sky.
- `bl_hand.py` (Blender, frames 159 to 257; 199 to 257 are new in `bl5`, the older ones in `bl4`): the hand in white clay, where each spot of it lies (16 bit), and the light on the sheet. `python tools/blend.py "s34" scenes/s34/bl_hand.py out/frames3d/s34/bl5 159 258`. An unseen dark plane under the front keeps the great light off the wrist.
- `bake_hand.py` (processor, .4 s a frame) paints it at 1920 x 1080. `python -m kit.gpuq cpu "s34 hand" -- .venv/Scripts/python.exe scenes/s34/bake_hand.py out/frames3d/s34/bl5 out/frames3d/s34 199 258 force` (without the numbers it paints all that is in the folder).
- `scene.py` draws the village live and lays it on the sheet as a mesh, so people and house can be changed WITHOUT new 3D frames. People are larger the nearer they stand (`SIZE`). `S34FR=folder/` takes hand and light from another folder (tests).

## Tried and thrown out
- Before the finishing round (`out/versions/s34_v3fin_finish`, with its old 3D frames in `frames3d/`): two strokes of thumb and index, 14.0 s, the dog crouching to the end.
- Round 1 (`out/versions/s34_v3r2`): figures of one size evenly strewn over bare parchment; fingers bending away from us one after the other (seen from the back of the hand they look like stumps, and the touch is hidden behind them: it read as drumming); the flying jug (nobody saw it, and at the end he seemed to reach for it); dog and woman at the empty place (nobody understood it, and it drew the eye from the man).
- Round 0 (`out/versions/s34_v3r1`): pale rims and paper shadows; view drifting during the hold.
- Older: level of the page below 1.3 on the hand (fingers grow together).

## Weak points
- The leap of the man (5.875 to 6.125) is only three poses; it is understood by where he stands afterwards.
- 3.5 to 3.75 the woman in orange runs past in front of the dog. In the hold the people are small; they only look and point.
- When index and thumb close, a dark gap opens at the left of the thumb: the cloth does not follow it quite. It reads as a torn hole.
- 11.5 to 11.625 he goes from standing to kneeling with one pose between, while the view moves; the jug is by then on the stool, nobody sees him put it there.
- Blender at draft size (1280 x 720, 64 samples): the outline of the hand is a little soft; the painting on it is made at 1920 x 1080.

## Checks
- `tools/acting.py s34 --who vil_yellow`: PASS (6 faces, none too short, body at rest 83 %). The other villagers were not measured.
- First frame against `s33_last.png`: mean difference 2.2 of 255 (as before). Last frame: the same picture as before the finishing round. 306 frames, 12.75 s.
