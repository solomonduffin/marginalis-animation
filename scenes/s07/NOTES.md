# s07 THE TOWER: 23.0 s, 552 frames

All times are scene seconds, checked on the final. The film time is 2:45.0 plus the scene time.

**Version 3 (27 December 2026): only the king's nose is new**, the same soft nose as in s08 and s09 (`soft_nose(S,S.king,always=True)` in `setup`, manual at the top of `scenes/s08/NOTES.md`). It is on him in every frame, wide shots too, so it never jumps. It sits without seam in all five poses of the turning head, mirrored and tilted. Times, poses, light, sounds, first and last frame are those of version 2. Before: `out/versions/s07_v3_before/`.

## What happens
- **0 to 3.25, it builds itself.** A gold line on black. 0.25 to 0.5 his hand comes in, red sleeve, ermine cuff. 0.5 it sets the point of the Compass on the line. From 0.75 the point runs up, light opens, stones jump out of the line and clap into a tower; his hand has gone by 2.25. Three men carry stones in at the door, one after the other. 3.25 planks land like a lid.
- **3.4 to 9.5, the rise.** One movement of the camera, never quite still. 4.0 to 6.4 a man in a treadwheel. From 5.6 the hem of a red robe, then nothing but robe. 6.75 to 8.25 two trumpeters. 8.2 to 9.0 up through a gold cloud, and there he sits.
- **9.5 to 10.75, the throne.** Still. A halo like a saw blade turns behind him. 9.75 to 10.125 three small men on the left bow, and stay bowed. 10.75 to 11.375 the camera comes near and stands until 17.75.
- **11.375 to 16.25, the Marotte.** She leans beside him against the halo and stretches up to him. 12.125 to 12.625 his head turns to her in five poses, the face unmoved. 12.75 an open hand comes, 13.25 closes on her stick, 13.375 to 13.75 lifts her. 13.875 she lays her cheek on his, eyes shut, for a second. 15.125 to 15.375 he moves her upright before his face. 15.5 to 15.875 his head tilts slowly. **16.25 her smile falls.**
- **17.125 to 20.0, the drop.** The Compass in his other hand flares; 17.25 to 17.75 he turns to it. 17.75 to 18.25 his arm with her drifts out over the dark, the camera goes back. **18.625 the hand opens, 18.75 she drops**, screaming; gone at 19.2. The camera comes nearer and **stays, 19.25 to 20.0**: gold stare, empty open hand.
- **20.0 to 23.0, the fall.** The camera goes after her, 20.45 she is in the picture. Down past cloud, 21.0 trumpeters, 21.5 wheel, 22.0 yard; 22.46 through the torn edge of the ground into red-brown earth.

His face is `blank` with wide golden rings for eyes in every frame of the scene.

## First and last frame
- **First:** the gold line at x = 0 on black, the last frame of s06. Practically equal.
- **Last:** the small Marotte falling in brown streaks. It is a contract with s08, which goes on with the same movement: Marotte centre (0,0), 300 tall, turned -126, face `shock`; streaks `assets/cut/s08/streak.png` at y = 400, going up 1760 a second. Picture: `out/handover/s07_last.png`. s08's first frame is one step later; the cut can hardly be seen.

## Sound events
0.25 sleeve | 0.5 steel point | 0.75 to 2.375 a rising scratch | 1.0 to 3.0 seven stones, low to high | 1.25 to 4.2 heavy steps | **3.25 planks** | 3.9 to 6.3 wheel, rope | **6.75 two trumpets, one blast** | 8.1 to 9.4 gust through the cloud | 9.0 to 19.2 ratchet of the halo | 9.75 three men bow | 11.375 her bells | 12.125 cap bells, his head turns | 13.25 fist closes | 13.375 her tune | 14.125 her cheek | 15.5 creak, his head tilts | **16.25 her smile falls: silence** | **17.125 the Compass flares** | 17.75 sleeve | **18.75 she drops: bell**, 18.85 a thin scream | 19.85 wind | 20.0 tumbling | 20.46 scream again | 21.04 trumpet | 21.54 wheel | **22.46 through the earth.**

## Sound now
Temporary, measured, never heard by anybody. Looked through on 29 December 2026: the picture of version 3 has exactly the times of version 2 (compared frame by frame), the hits still land, nothing was changed in the table.

One place: wind of the height, from 0.75 to 0.45 s past the end. Voices without words carry us up, open on the throne and leave at 11.5. After that he has no music of his own, only the ratchet, which stops for nobody. Her tune (the Fool's tune, first heard in s02, on one string) should end at 16.25; instead of the last note there is a silence of 0.85 s. One steel note is the Compass: from 17.125 until the hand opens, small again over his face at 19.3. Wind and tumbling run over the cut into s08.

## How it is built
- `scene.py`: flat cut-outs with planes in depth, no 3D. The tower is drawn in old, taller coordinates; `SB`, `SU` let it down. `_RV` is the speed of the rise. `BF` are his poses, `BM` hers. The fall hangs on `T0` and `DUR`: move both together.
- **Every pose of his arms is one painting** in `assets/cut/s07/king3`, found by its angle and size in `arms.json`. After any change of `fR`, `sz` or `foreL` in the poses run `bake_v2.py` again, or the drawing is not found.
- `cpu.py OUT.jpg 0.9,3.7` shows the layout without the graphics card.
- Pictures: `assets/cut/s07/`, `assets/plates/s07/` (not in git, only the scripts can remake them). `cut1-5.json` cut the props from scans (`tools/cut.py`). `bake_wall` (tower), `bake_wood` (planks, wheel, ropes), `bake_top` (sky, throne, halo), `bake_king` and `bake_dir2` (hands, hedge), `bake_compass`, `bake_r1` (clouds, throne, robe), `bake_last` (cushion, floors, Marotte), `bake_r2` (robe, arms, hands), `bake_peak` (the four hands that open), `bake_v2` (all arms), `bake_c1` (wheel, Marotte, long arm of the start), `bake_c2` (stones, saw halo, sky). `lib.py` is their common tool.
- `setup()` still loads some twenty pictures of figures that are never drawn (birds, moon, stretcher, hammer and others). They must exist, or the lines must go.
- **Others need these files:** s04, s06 and `t_arm` read functions straight out of the text of `bake_r1.py` and import `lib.py`; s05 imports `bake_top.py`. Do not rename or tidy them.
- Borrowed: landscape of s02, the cast, `scenes/t_villagers`.

## Learned the hard way
- A grin that closed for her and came back at the drop read as spite. One unmoved face for the whole scene is stronger.
- The reason must be seen before the deed: Compass flares, he turns to it, only then the hand.
- When the camera left as the hand opened, it looked like an accident. It has to stay for a second.
- The rise must not stop. Snail, basket, mortar on a hat, many carriers were charming and hid the story: out.
- His head turns like a card on a pin, in five upright poses, never while tilted.
- The resting mouth of the Fool is a smirk: it is straightened here.
- The open hand lies BEHIND the stick, or she seems pasted on it.
- Joints in the arms and felt-pen outlines looked cheap beside the painted face.
- Smooth blur in the fall read as a fault. It goes in steps, floors stay readable.
- Zigzag cuffs read as letters. No cross and no angels over a throne.

## Weak points
The order for version 3 allows only the nose, so these stand until a new order says otherwise. The first five are what a stranger did not understand or named.
- 17.1 to 17.9: that the Compass CALLS him is only half seen: gold glow on a gold disc, and his eyes do not clearly land on it.
- 18.62 to 19.12: the drop, the deed of the scene, lasts half a second, with the camera at its widest and her face small.
- 15.4 to 17.0: why he tilts his head is not clear; the tilt slants the straight mouth into a trace of a smirk.
- 14.0 to 15.1: her cheek does not touch his; a strip of gold and his blue tassel lie between them.
- 12.9 to 13.0: his open hand comes in at the lower right without an arm before it.
- 2.0 to 3.1: the flying stones throw hard square shadows on the sky. 3.0 to 3.4: no contact shadow under the tower.
- 12.25 to 12.5 and 17.375 to 17.5: the turning head gets as narrow as a card for two poses.
- 11.4 to 18.6: gold eyes in a quiet face; it reads as cold and absent, less as crazed.
- Painting: crown and horn are rich, face, hands, long arm and the plum-coloured hedge are flat beside them (worst at 19.6).
- 1.2 to 4.2: the three carriers are one man in different hats.
- 21.0: she covers the trumpeter on the right; each floor of the fall is seen for about half a second.
- 22.5 to 23.0: the stones in the earth are all one stone; the last picture is small and brown.
