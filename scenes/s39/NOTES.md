# s39 ALL HIS DAYS: 13 s, 312 frames

A vision, he is in it, carved. One take, no cut. **In one line: every step he ever took is still there, one long dragon of wood wound once round a page that is a globe; he is its head, and its tail, his first step, lies before his own feet.** He and his days act at 8 poses, the lens flies at 24.

## What happens
- **0 to 1.75, he walks.** Near, from the waist up, `calm`, before the night of gold stars. With every pose one more slat stands behind him: his own painted outline, a hand thick. The lens draws back: behind him is a whole flank of slats.
- **1.75 to 2.0** something holds him (he pulls forward; at 1.875 he is jerked back). **2.0 to 2.375 he looks back**, `shock`. Held until the lens leaves him (3.5).
- **2.75 to 3.25** at the bend one of his days steps out of the flank: crowned, `worry`, both hands at his head.
- **3.4 to 10.5, the flight along the body, against time**, round the globe:
  - 4.1 to 5.2 **the king**: red gown, ermine, crown, one hand high, rises out of the back; here the body itself is red.
  - 5.0 to 5.85 **he dances with the Marotte**, no crown any more; her red stick is a red band in the body.
  - 5.9 to 6.9 the lens goes over the back to the other side. 6.1 to 6.8 **he juggles** three balls.
  - 7.1 to 7.7 **a boy jumps** on the back. 8.0 to 8.75 **a smaller one bends down to a snail.** 9.1 to 9.7 **the smallest crawls** along the back. The body gets thinner, it is a child's body.
  - 10.2 to 10.5 over the tail: there he stands.
- **10.25 to 13, back at the front.** Before him stands the child he was, at the end of the tail. `wonder`, he looks at him (10.25). **10.75 to 11.75 he lifts his blue hand, and it stays in every pose: a fan of nine arms, like the ruff of a dragon.** From 11.0 the child lifts his hand too. 11.75 to 13.0 both hold.

## First and last frame
- **First:** he near, left of the middle, smiling, the front slats behind him, lapis night. From s37 (vellum) or s38 a clean cut. s38 did not exist when this was made; if it is built, it should end with ONE of him, crown on, Compass at the belt.
- **Last:** the child at the left, he with the fan of hands in the middle, the body sweeping back to the right over the globe, the night above. Then s40: the window in the same night.

## Sound events
0.0 to 1.625 a wooden step and a slat that clacks into place **every eighth of a second** (0.0, 0.125, ...) | 1.75 a pull, wood creaks | **1.875 jerk: stop, bells; one hollow knock runs away along the whole body** | 2.0 to 2.375 he turns round, a start | 2.75 to 3.25 the first day steps out, wood on wood | 3.4 the flight begins, wind, slats rush by like a stick along a fence (fastest 4 to 10) | 4.1 to 4.6 the king rises; 5.15 he goes by | 5.0 dance, bells; 5.85 she goes by | 5.9 to 6.9 over the back, a deep swing | 6.0 to 6.8 balls; 6.8 he goes by | jumps: boy lands about every 0.75 (7.125, 7.875) | 8.0 to 8.7 quiet, a snail; 8.75 goes by | 9.1 to 9.7 small hands on wood | 10.35 over the tail, the wind stops | 10.5 still | **10.75 to 11.75 nine soft wooden notes going up, one each eighth: the hand that stays** | 11.0 to 11.9 the child's hand | 11.9 to 13.0 nothing but the night.

## How it is built
- `life39.py`: his life in slats, counted backwards from the front (one slat = one pose = 1/8 s): pose, clothes, size at every place; the path round the globe (`lat`, `frame`, `put`; `pole` for the lens). `act39.py`: the clock: poses, faces, days (DAYS), lens (CAM: second, q along the body, X from the middle of the page, height, the same for the point it looks at, mm).
- `bake39.py`: the drawn puppet, pose by pose, stacked into a solid and cut into slats: `front` (20 single slats), chunks `0` to `5`, `faces` (sharp drawing for the front of each slat). About a minute each on the processor. `globe39.py`: the page (our vellum, ivy border of s17 twice round, gold as metal). `props39.py`: Marotte and snail swollen out of their drawings. `sky.png`: the night of s13/s40 without its dark edges. All in `assets/plates/s39/`, not in git; every script can make them again.
- `r39.py`: Blender. `python tools/blend.py "s39 all" scenes/s39/r39.py out/frames3d/s39 all`; number = film frame; finished pictures are kept, so move away what must be new. 1280 x 720, 64 samples, 4 s a picture, 21 minutes for all. Small looks on the processor, 2 s a picture: `CPU=1 SMALL=560 SPP=8 python -m kit.gpuq cpu "s39 poses" -- BLENDER -b --factory-startup -P scenes/s39/r39.py -- OUT 78,114`.
- `rig/`: copy of scenes/s37/rig (only the first import line differs). His belly as at the end of s37 (`FAT`). `gown()` dresses the king, `FAN` are copies of the arm. The young ones have larger heads (`head`) and are drawn 1.05 to 1.75 larger than the body they come from (`big`).
- The sun goes with the lens and changes sides between 6.55 and 7.75, so the flank we see is always lit. The motion blur is only of the lens.
- `scene.py` plays the pictures and grades them as s40.

## Tried and thrown out
- The flat page to the horizon of the test: half the picture was empty page. On a globe there is always a horizon with something coming over it, and the tail can come home.
- Smooth body with an even net of joints: a carpet. Now two thirds of each change happens in steps, slats stand prouder or lower.
- Days beside the body at the inner bends: the same colours as the body, not seen. King, boy and baby are on its back now, against the sky.
- Lens tied to the bends of the body: it swung too much. The days facing along the path: profiles; now each turns to the lens.

## Weak points
- The days go by quickly: each is clear for half a second to a second, against ACTING.md rule 9 (new figures at most every 1.2 s). Eight days in seven seconds is the limit; the juggler and the crawling child are the shortest.
- The crawling child (9.1 to 9.7) is small and reads as crawling only for whoever looks at it; it may be taken for a kneeling boy.
- 5.7 to 6.1: the fastest swing of the lens, over the back to the other side; much is blurred.
- 9.8 to 10.3: half a second with only the tail.
- 2.0 to 3.4: his face is seen in profile and small; the start is told by hands and turn.
- In the end he looks at the child, so his face is in profile and in half shade.
- In wide pictures the solid Fool and the front of his own body have the same colours; near he stands out, far they grow together.
- Pictures from Blender are 1280 wide (draft), enlarged and sharpened. Stars that move fast look scratched instead of streaked (few samples).
- In the king's stretch the sleeves of the body are blue and ochre, his own are red.
- **The end face is meant as `wonder` but reads grave, almost sad:** the corners of the carved mouth go down in profile. The child smiles, he does not. First thing to repair (frames 246 to 311).
- The mood jumps at the cut from s37: there he ends sad beside his black outline, here he walks smiling. s38 was meant to lie between.
- Order and picture differ in three things: the page is a globe, not a plain to the horizon; king, jumping boy and crawling child stand on the back instead of leaning out of the side; the front grows by nine arms, not by one hand.
- `python tools/acting.py s39`: PASS (calm 2.0 s, shock 1.75, wonder 2.75; at rest 40 %, just at the limit). It reads an invisible puppet that scene.py moves with the same clock, only 0 to 3.75 and 10.25 to 13; it sees neither the flight nor his days.
- `out/frames3d/s39_r1/` are the pictures of the round before (not used).
