# s39 ALL HIS DAYS: 11 s, 264 frames

A vision, he is in it, carved. One take, no cut. **In one line: every step he ever took is still there, one long dragon of wood wound once round a page that is a globe; he is its head, and its tail, his first step, lies before his own feet.** He and his days act at 8 poses, the lens flies at 24.

## What happens
- **0 to 1.75, he walks.** Near, from the waist up, `calm`, before the night of gold stars. With every pose one more slat stands behind him: his own painted outline, a hand thick. The lens draws back: behind him is a whole flank of slats.
- **1.75 to 2.0** something holds him (he pulls forward; at 1.875 he is jerked back). **2.0 to 2.375 he looks back**, `shock`. Held until the lens leaves him (3.5).
- **2.75 to 3.25** at the bend one of his days steps out of the flank: crowned, `worry`, both hands at his head.
- **3.4 to 8.5, the flight along the body, against time**, round the globe, always on the same flank (the sun side). Four days, each alone before the night, each stands crisp for more than half a second:
  - 4.4 to 5.15 **the king**: red gown, ermine, crown, one hand high, on the back; here the body itself is red.
  - 5.2 to 6.1 **he dances with the Marotte**, no crown any more. The lens goes by outside of him.
  - 6.4 to 7.2 **a boy bends down to a snail**, seen from the side, sky round both.
  - 7.55 to 8.25 **a small child with a big head crawls towards us**, laughing.
  - 8.3 to 8.5 round the tail: there he stands.
- **8.5 to 11, back at the front.** Before him stands the child he was, at the end of the tail. `wonder`, he looks at him. **8.75 to 9.75 he lifts his blue hand, and it stays in every pose: a fan of nine arms, like the ruff of a dragon.** From 9.0 the child lifts his hand too. 9.75 to 11.0 both hold.

## First and last frame
- **First:** he near, left of the middle, smiling, the front slats behind him, lapis night. Hard cut from s38, which ends with one of him, crown on, Compass at the belt, in the same night.
- **Last:** the child at the left, he with the fan of hands in the middle, the body sweeping back to the right over the globe, the night above. Then s40: the window in the same night.

## Sound events
**Temporary, made without hearing it; the table `audio/cues/s39.json` is the truth.** Compared with the finished picture on 29 December. One place (thin wind of the starry night), one bed (low D, its octave and A, the key of his tune), then the hits.
- 0.0 to 1.625 a wooden clack every eighth of a second. 1.75 he pulls, a creak. **1.875 jerk:** a knock and his cap bells; the knock runs away to the right along the whole body (2.0 to 2.6). Then nearly nothing.
- 2.875, 3.0, 3.25 a day steps out, wood on wood (at 2.75 nothing is to be seen yet).
- **3.4 to 8.4 the flight against time: his tune played backwards**, its last note, the D, left out as always. Slats like a stick along a fence. Gusts at the moments when the picture moves most: 3.7 the lens leaves him, 5.17 the king goes by, 6.04 the dancer, 7.15 the boy, 8.2 the child.
- 4.375 the king, a small low chord (D and A). 5.25 the dancer's cap bells. 6.04 the Marotte's bell, once. 6.5 the snail. 7.55 the small child laughs.
- 8.4 tune, slats and wind stop. **8.75 to 9.75 nine soft wooden notes, one for each arm:** overtones 4 to 12 of the low D, ending open on A. 9.75 one high string, the child's hand is up.
- 9.9 to 11.0 only the bed and the night, gone 0.7 s after the cut. Nothing here needs a sound of s38 or s40.

## How it is built
- `life39.py`: his life in slats, counted backwards from the front (one slat = one pose = 1/8 s): pose, clothes, size at every place; the path round the globe (`lat`, `frame`, `put`; `pole` for the lens). `act39.py`: the clock: poses, faces, days (DAYS), lens (CAM: second, q along the body, X from the middle of the page, height, the same for the point it looks at, mm).
- `bake39.py`: the drawn puppet, pose by pose, stacked into a solid and cut into slats: `front` (20 single slats), chunks `0` to `5`, `faces` (sharp drawing for the front of each slat). About a minute each on the processor. `globe39.py`: the page (our vellum, ivy border of s17 twice round, gold as metal). `props39.py`: Marotte and snail swollen out of their drawings. `sky.png`: the night of s13/s40 without its dark edges. All in `assets/plates/s39/`, not in git; every script can make them again.
- `r39.py`: Blender. `python tools/blend.py "s39 all" scenes/s39/r39.py out/frames3d/s39 all`; number = film frame; finished pictures are kept, so move away what must be new. 1280 x 720, 64 samples, 4 s a picture. Pictures 0 to 77 and 220 to 263 are the old ones (old 268 to 311); 78 to 219 are new. Small looks on the processor, 2 s a picture: `CPU=1 SMALL=560 SPP=8 python -m kit.gpuq cpu "s39 poses" -- BLENDER -b --factory-startup -P scenes/s39/r39.py -- OUT 78,114`.
- `rig/`: copy of scenes/s37/rig (only the first import line differs). His belly as at the end of s37 (`FAT`). `gown()` dresses the king, `FAN` are copies of the arm. The young ones have larger heads (`head`) and are drawn 1.05 to 1.75 larger than the body they come from (`big`).
- The sun goes with the lens; the flight stays on the lit flank and the sun changes sides only at the tail, 7.8 to 8.6. The motion blur is only of the lens and very small (`motion_blur_shutter` .04), so that everything stands crisp.
- `dx` in DAYS: how much farther from the body a day stands, so that there is sky between; `ph`: its place in its own movement.
- `scene.py` plays the pictures and grades them as s40.

## Tried and thrown out
- The flat page to the horizon of the test: half the picture was empty page. On a globe there is always a horizon with something coming over it, and the tail can come home.
- Smooth body with an even net of joints: a carpet. Now two thirds of each change happens in steps, slats stand prouder or lower.
- **Finishing round:** the juggler and the jumping boy are out, and with them the lens going over the back to the other flank: that made the striped blur. All days beside the body stand at the outer bends of one flank (q 9.0, 15.7, 22.3) and never touch it. A cut-off repair before this one (a bird's view of the whole dragon at 4 s, five steps instead of the fan) was thrown away: the end with the fan is the moment of the scene.
- Days beside the body at the inner bends: the same colours as the body, not seen. The king is on its back, against the sky.
- Lens tied to the bends of the body: it swung too much. The days facing along the path: profiles; now each turns to the lens.

## Weak points
- Between two days the lens is fast (two gusts of a third of a second, 6.1 to 6.4 and 7.2 to 7.5); there is mostly sky and page there.
- 2.0 to 3.4: his face is seen in profile and small; the start is told by hands and turn.
- In the end he looks at the child, so his face is in profile and in half shade.
- In wide pictures the solid Fool and the front of his own body have the same colours; near he stands out, far they grow together.
- Pictures from Blender are 1280 wide (draft), enlarged and sharpened. Stars that move fast look scratched instead of streaked (few samples).
- In the king's stretch the sleeves of the body are blue and ochre, his own are red.
- **The end face is meant as `wonder` but reads grave, almost sad:** the corners of the carved mouth go down in profile. The child smiles, he does not. First thing to repair (frames 204 to 263).
- s38 ends with `worry`, here he walks `calm`.
- Order and picture differ in three things: the page is a globe, not a plain to the horizon; the king stands on the back instead of leaning out of the side; the front grows by nine arms, not by one hand.
- `python tools/acting.py s39`: PASS (calm 2.0 s, shock 1.75, wonder 2.75; at rest 40 %, just at the limit). It reads an invisible puppet that scene.py moves with the same clock, only 0 to 3.75 and 8.25 to 11; it sees neither the flight nor his days.
- `out/frames3d/s39_r2/` are the pictures of the 13 s version, `s39_r1/` older ones (not used).
