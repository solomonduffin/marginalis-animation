# s34 Five red suns (14.0 s, version 3, new)

A vision, without the Fool. A ruled page on which a flat village lives. Red suns with gold rims come up in it, the fifth inside a house whose door is barred. The view tips: the page is a thin sheet in a night of gold stars, and the suns are slices of the fingers of a huge engraved hand that feels the cloth. It sinks away. The man in the house pats the place on the floor.

## What happens when
- 0 to .375 the bare ruled page of s33. .375 to 1.8 the village is written on it from left to right: brown ink, then colour (8 poses a second).
- 1.0 to 2.1 it lives: a man in yellow drinks behind his barred door, the man in green walks into the meadow, others walk and look, sheep, dog, a cock on the roof.
- 2.1 a red dot in the meadow; it widens to 3.4 (rings like a sawn trunk, gold rim). They look, point, start back; the dog barks.
- 3.4 two more, left and right; people run. 4.8 the fourth, at the right. 4.5 to 5.75 the view goes to the house.
- 5.4 the fifth, in the locked room, beside the drinking man. 5.5 he sees it; 5.75 he starts back, the jug falls; 6.0 to 9.2 he is pressed to his door.
- 6.9 to 8.75 the view tips and draws back. From 7.0 the slices rise off the page and pile up into fingers; below the edge the hand appears, its arm is only gold lines and night.
- 8.75 to 10.6 the hold: the fingers bend a little, one after the other; the thumb gropes in the room; the view goes round slowly and nearer. People and dog run in front. 9.5 to 10.3 the man reaches out to the thumb.
- 10.75 to 12.0 the fingers sink back into slices, the view goes up again; about 12.0 five flat red suns from above. 12.2 thumb, 12.3 small finger, 12.75 index and ring, 13.05 the middle one: gone.
- 12.75 to 14.0 he bends and pats the floor where it was. The others stand and look at the empty meadow.

## First and last frame
- First: `assets/plates/s33/page.png`, whole, with the same post settings as the last frame of s33.
- Last: the quiet flat page seen from straight above, nearer (.60 of the distance), the house with the man bent to his floor at the left, three people and the dog at the right. Hard cut to s35.

## Sound events
.375 to 1.8 pen and brush, small, running from left to right; 1.0 to 5.4 jug and swallow every 1.75 s (0, 1.75, 3.5, 5.25); 2.1 the dot (one low clean note), growing to 3.4; 2.5 to 3.5 dog barks; 3.45 second and third note; 3.5 man in green jumps, running feet to 4.7; 4.8 fourth note; 5.4 fifth note, indoors; 5.75 the jug falls, 6.2 it lies; 5.6 to 7.2 the cock flaps; 6.9 to 8.75 the great turn: everything small gets far away, a deep breath of cloth; 7.6 the lower edge lifts and the night is there; 8.75 to 10.6 almost silence, vellum creaking under fingers at 8.3, 8.9, 9.5, 10.1; 10.75 to 12.0 it sinks, the breath backwards; 12.2, 12.3, 12.75, 12.8, 13.05 the five notes go out; 12.875, 13.375, 13.875 he pats the boards (dry, small).

## How it is built
- `clock.py`: every time, the camera (`CAM`), the height of the page on the hand (`LV`), the bend of the fingers, `clip` = the height above which nothing is seen (0 = flat land). Used by Blender, the bake and the engine, so all three fit.
- `handmesh.py go` builds the hand once (`assets/plates/s34/hand.npz`), bends it with bones and cuts its true section at any height (.1 s). `hand.py`, `geo.py`: copies from out/check/solid.
- `discs.py` paints a section (red rings, gold rim), on the page and, while the slices rise, as the lid of every finger; and the sky.
- `bl_hand.py` (Blender, 2.4 s a frame, frames 166 to 299): the hand in white clay, where each spot of it lies (16 bit), and the light on the sheet. `python tools/blend.py "s34" scenes/s34/bl_hand.py out/frames3d/s34/bl 166 300`.
- `bake_hand.py` (processor, 1 s a frame) paints it at 1920 x 1080: flesh tones, engraved lines that are slices, creases, nails, ink, the arm as night. `python -m kit.gpuq cpu "s34 hand" -- .venv/Scripts/python.exe scenes/s34/bake_hand.py out/frames3d/s34/bl out/frames3d/s34 force`.
- `scene.py` draws the village live and lays it on the sheet as a mesh, so people and house can be changed WITHOUT new 3D frames. Only camera, hand and light need Blender again. `bake_house.py`: the house (beams, door, bread, pot are cut-outs of the film; shingles and the blue room are drawn).
