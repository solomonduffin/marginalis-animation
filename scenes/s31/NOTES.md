# s31 The Paper Devils (18.5 s)

All times are film time. In `scene.py` everything from 7.25 on has its own inner clock: film time = inner + 0.5.

## What happens
| from | what |
|---|---|
| 0.0 | the small light of the last picture of s30, at the same place and as large; no flicker any more, it only grows. 0.25 it cracks, 0.375 he stands beside it, 0.5 it is wide open |
| 0.625 | he throws his **back** against its edge, both heels dug in, face to us, his cape close along the gown: one red robe; it gives in jerks (0.75, 1.0, 1.25). Far right, faint, one on a ladder hangs up a star (falls in s32) |
| 1.5 | still with his back against the hole: **one toe on the Compass**, 1.75 and 1.875 he draws it near, 2.0 his foot under it, 2.125 kicked up, turns in the air, 2.25 in his fist, held up |
| 2.5 | one point in the middle of the hole, the other runs round: the golden circle, clockwise from the top, **his fist on the knob the whole way round**. Whole at 3.5. From 3.125, dark behind the hole, the two halves of a torn leaf |
| 3.5 | he squeezes the legs together with his whole weight, and with them **the two halves of a torn PAGE** (ruled lines, gold frame, ivy border, light torn edges) slide over the hole, five poses. **4.125 SHUT**: the leaf stands whole, its seam a crooked zigzag that leans from the upper right to the lower left, the golden circle on it; the painted wall behind |
| 4.75 | near: he believes it, laughing, **until 6.5**. The knitter pulls a **thick red thread out of his sleeve**, the scarf grows. 5.0 to 5.625 flat hands behind the page, nine in the end; **5.625 to 6.25 all nine press and he goes on smiling**. 6.25 the gold line glows and breaks, sparks |
| 6.5 | HIT, the two halves of the leaf are thrown apart (6.5, 6.625, 6.75), the painted wall stays and is torn, scraps fly, the Compass too; the knitter is blown away, knitting. His shocked face near until 6.875, then back, hands on his head |
| 7.25 | the enormous hole; behind its torn lip one devil climbs up, not very big, busy; 7.625 he hops over the lip, 7.75 lands on the floor and walks on. 7.5 the king bends for the Compass, 8.5 open like shears |
| 9.0 | SNIP. The two halves stand apart, each with half a grin, until 9.625; 9.75 they tip over, 10.0 lie, faces up |
| 10.0 | **nearly proud**: he straightens up, chest out, laughing, the Compass planted like a staff. 10.125 to 10.5 nothing moves, camera neither: the rest that tools/chaos.py asks for |
| 10.5 | left half kicks, 10.625 right, 10.75 both; "stay there" with the palm. 11.0 to 11.5 they get up. 11.625 to 12.0 each gets its other half back: it swings out, painted. **Two.** 12.125 to 12.375 **four**, 12.625 to 13.0 **eight**: every new one unfolds; the row grows away from him, he stands free at its right end |
| 13.25 | near. **13.5 SNIP** to the left, one more devil with every pose to 14.375. 14.0 he turns. **14.5 SNIP** to the right, the same. 14.875 STOP, a large palm towards us, dark heads along the lower edge, one place empty. **15.125 its owner comes up late, alone, bright, the largest: his smile hangs down** |
| from 13.0 | **every fourth or fifth in every chain does something of his own**: has turned round (bare paper), waves, scratches his cheek, dances against the beat, stands with his hook and has lost the hand of his neighbour. At 18.375 all of them are suddenly in line |
| 15.5 to 15.67 | one pull back that began at 14.35: the floor of the tower turns into the tower on the page; he keeps his place, pose and size |
| 15.75 | five climb up behind him, 16.25 on their knees under his feet, **16.5 they throw him** |
| 16.625 | **one jumps up between the open blades over his head. 17.0 SNIP, HIT: two, 17.125 they leap apart, the left one onto the frame, the right one onto the border; from there both garlands run round the page in one go** (17.25 to 18.125) |
| 17.625 | caught; they run with him to the left and to the right, he snips at the air. 18.375 all stand still in one pose |

## First and last frame
First picture = last of s30 (small light), not changed. Last picture: `LP.last(S,t)` in `lastpage.py` = first picture of s32, **not changed**, the flames included: their clock stands at 21.0 there. s32/stop.py reads this number (F0) from the line `DUR=21.0` in a comment block of scene.py; the length itself is the line `DUR = 18.5` above it. Leave both.

## Sound events
**Temporary, made without hearing it, only measured; the table `audio/cues/s31.json` is the truth.** Compared with the finished picture on 29 December. One place (the draught through the hole), one music bed (the march), then the hits.
- After the black silence of s30: **0.25** the hole cracks, **0.5** it roars, hum in B flat. 0.625 his back against it, 0.75, 1.0, 1.25 the edge gives; 2.25 the Compass in his fist; 2.5 to 3.5 his circle (G and D, `syn:circle`); 3.5 to 4.0 five sheets slide, leather creaks; **4.125 SHUT**, the flat clap of s15.
- **4.38 to 4.72 true silence.** Then he believes it: the closed ring hums on G, the knitter's needles tick (from 4.75). 5.0 to 5.625 soft dabs, 5.625 the vellum strains. **6.25 the line snaps** (the string of s10), a tiny hole, **6.5 the leaf bursts**. 7.0 the Compass falls.
- 7.25 to 8.25 small paper steps, 8.5 the shears open, **silence 8.75, 9.0 SNIP** (dry metal and one bite into paper, always the same), **silence 9.25 to 9.72**, 10.0 two halves on the floor, almost nothing to 10.5. 10.5, 10.625, 10.75 a kick each; 11.0 rustling.
- 11.65 two; 12.125 to 12.375 four; 12.625 to 13.0 eight: folds, each smaller and higher.
- **The march** from 12.0: a drum, four strokes a second, last stroke 18.0. From 13.5 on it the clipped village dance of s06, a third higher, in the B flat of the devils: his own order runs away from him. From 13.75 feet, from 15.5 the devils' drone.
- **13.5 SNIP, 14.5 SNIP** with a fan of seven after each; **15.125 the late one**, one wrong little note while the music steps back; the pull back is strongest at 15.55; **16.5 thrown; 17.0 SNIP in the air** after a tiny hole, about as loud as the burst at 6.5; 17.25 to 18.1 the garlands run round the page once from left to right; **18.375 the stamp**. The draught goes over the cut and burns down in s32.

Not laid, for whoever makes the real sound: 1.75 the Compass scrapes nearer, 2.125 the kick; the red thread jerks every 0.5 s (4.75 to 6.5); 6.5 to 7.2 the knitter flies off to the right; broom; 14.875 the heads come up; 15.75 to 16.25 five climb up; 17.625 caught; 17.875, 18.125 empty snips; a second garland for the border.

## How it is built
`scene.py` inner clock 0 to 15 (top of the tower: H 650, ground 330, hole (0,-70) r 300, the great wheel of s09 as a floor in perspective). `lastpage.py` from inner 15 = film 15.5 on (whole page in the units of s26: 3300 x 2320, hole (0,80) r 370, tower of s10). `tune31.py` = tune.py of s26. Light of the hole on him: CF.lit_by / TR.lit.
- `BACKS`: back against the edge, drawn with flip. His x hangs on the edge of the hole (`edges`), so the edge moves with him.
- `leg3()`: the Compass while it turns: it stands off the page towards us, each leg foreshortened by itself; so the knob makes a small circle that his fist can follow. `two()`: equal legs, only for the closing.
- `leaf31.py` (last order, 29 December): the torn leaf, painted once in setup from vellum.png and the ivy border of the page of s09. `halves(S,gap,bright,rot,lift)`, `ring()` the golden circle on top of it; it keeps the shape it has at 3.5 (`wide(S)`), it is not pulled narrow any more. The tear of the kit goes on under the leaf; from 3.5 without flaps. `TEETH` and `seam()` = the zigzag.
- `skin(S,p,k)`: the painted wall; it stays for five poses after the hit. A dark veil hides the streaks at its left and right edge.
- `climbs()` in `snip_` is given to the tear as `between=`: he is behind the torn lip.
- `halves()` one table of poses to 11.0; `opens()` the missing half swings out from behind, painted; then PD.chain with fractions of `open`, its right end fixed.
- `camC` (floor) and `camP` (page): until inner 15.5 camP is camC in the other units. `draw()` lays the two pictures over each other for four frames.
- `CUT`: bodies, crowd and flames on the page run by inner clock + 3; so the end is pose for pose what it was before the cut, and the tables `SQ TOSS SWAY GROWF GROWB` keep the old numbers (19.0 thrown, 19.5 SNIP, 20.875 still).
- `leaper()`: the one between the blades, the two, their leap to `LP.crease` of devil MF (frame) and MB (border), where the garlands start.
- `LP.odd(p,seed,rev)`: while it is open, PD.chain draws numbers 2 and 6 of every nine with a drawing, a lean or a back of their own. `scene(...,odds=True)` switches it on for the four garlands of the page, never in the last picture. Default off: s32 is as before. `joke=` clock of the three running gags.
- New in `lastpage.py`, defaults draw the old picture: `calm keep_r big garland` (see its head).
- `solid()` draws every chain three times over: shadow, dark line, paper. Nobody passes in front of him.

## Tried and thrown out
The skin of the tear pulled together to an upright seam (3.5 to 6.5, until 29 December: a tall slit between skin-coloured flaps, could be misread);
PD.ring close to us; both arms up with the shears in front (hid his face); his arms straight out (a cross); a garland wound round his body, rings through the hole (haze: thrown out by the director); a pulse of light at the hit (four light-dark changes in a second, the limit is two); the shut hole alone in the black (a tree trunk); the halves on their faces as blank paper (two bones), turning over in the air (a flat yellow shape for one pose); the bare back while a half unfolds (looked like a missing texture); hands and one foot against the hole (nobody read his back); the Compass running round by itself (nobody knew whether he commands it); a hard cut to the page at 15.0 (a swapped background); the one to be cut hanging small from the frame (the chains seemed to grow by themselves); lying on their hands for a second (a held pose at the loudest place); very large animals near the lens on the page (soft, out of scale).

Cut by order of the director (27 December): the first throw with its own snip and the tumble head over heels. In the backup out/versions/s31_v3fin_finish.

## Weak points
- He is not literally wrapped, as the first order for the picture said: he rides on them and the garlands close round tower, frame and page. The later order of the director counts.
- All sixty are still the same drawing. In the small garlands of frame and border one sees the turned ones (pale) and the dancers; waving and scratching are read only in the large rows.
- In the last picture the faces along the frame are small, and the two rows at the top and the upper right corner are dense. s32 draws the same picture, so it was left.
- The throw: he is about a third of the height of the frame.
- The four frames of the change to the page (15.5 to 15.67) show both crowds at once.
- Left out: P4 his shadow, P9 washerman, P13 the handshake, P14 the look along the chain, P15 the flower.
