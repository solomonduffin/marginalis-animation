# s10 The flood. 31.5 s, 756 frames

Everything that was outside the book comes in through the hole. He closes it once, for one breath, and it tears open twice as wide. Then hell comes, a band, angels, and a small friend who cannot reach him.

## What happens (scene seconds)
**The outburst (0 to 8), `act1.py`, `burst.py`**
- 0 to 0.4 the white runs back. He on his broken tower before the tear, blue starry sky. 1.375 he drops the Compass and throws himself down, arms over his head.
- Five beings push out through the hole and fly over us, one after the other, each about 1 s large: the tusked devil 0.5, the giant's stone hand 1.75, a golden angel 3.0, the many-armed Form 5.375, the Geometer's winged eye 6.625 (it opens at 6.75, looks at him, then at us).
- 4.375 to 5.375 his face, close, `shock`; the shadow of a wing passes.

**He shuts it (8 to 15.75)**
- 8.0 quiet, he looks up; 8.5 takes the Compass. 9.125 to 9.875 he draws the gold circle round the hole. 10.0 to 10.5 it pulls shut, a seam stays. 10.5 nearer: he believes it, `happy`.
- 12.0 the gold line snaps and curls up, `shock`. 12.46 the seam opens, violet. 12.75 it bursts, 13.125 open twice as wide. 13.5 he lets the Compass fall. 14.0 nearer; both hands on his head, `worry`, held.

**Hell (15.75 to 21.5), `hell.py`**
- He is small now, on his tower at the left edge. A great mouth pushes in from the right (15.75, 16.375), opens (16.75 to 17.25): fire. 17.25 a black devil with a hook runs out, he ducks, 18.5 it is over us.
- 18.75 a huge horned head rises, 19.125 looks at us, 19.625 at him, 20.125 grins. 20.75 off to the left; 20.875 to 21.375 the mouth goes out to the right with its smoke: both are on their way to s25.

**Band, angels, friend (21.5 to 31.5), `scene.py`**
- 21.5 beasts with instruments on a road of vellum; 22.375 the bull stops, breathes in, 23.04 blows until 23.98: the stars fall off the sky. There are none after that.
- 24.625 three golden angels rise out of the light, calm. 25.125 his hands come down, he stretches one arm after them. They fly on.
- 26.75 the Marotte, near, he far behind her. She gasps, hops towards him (28.25, 29.0) against the stream. 29.25 an elephant with a staff walks into her, she is thrown back.
- 29.4 a giant snail comes in from the right; its shell covers everything from 30.6.

## First and last frame
- **First:** flat #EDE3FF, as s09 ends.
- **Last: THE SHELL NEVER STOPS.** Its spiral is at x = 1400 (31.5 - t), y 0, no turn, w 3600: 1400 px/s to the left, no easing. s25 goes on with x = -1400 t and the same file, `assets/cut/s10/shell_big.png`. Grade at the cut: vig 0, bloom .42, paper .45, sat 1.05, contrast 1.02.

## Sound events
- 0 the white runs back. Five blows against the page, skin stretching, then rip (strikes / is through / over us): devil 0.625 / 0.75 / 1.75; stone hand 1.875 / 2.0 / 3.0; angel 3.125 / 3.25 / 4.25; Form 5.5 / 5.625 / 6.625; Geometer 6.75 (eye opens) / 6.875 / 7.875
- 1.375 the Compass leaves his hand, 1.75 lies on stone; 4.375 to 5.375 all muffled, his breath, one great wing at 4.9
- 8.0 sudden quiet; 8.5 hand on the Compass; 9.125 to 9.875 the gold line; 10.0 to 10.5 the tear pulled shut; 10.5 to 12.0 silence
- 12.0 the line snaps, a string; 12.46 the seam begins to tear; 12.75 the page rips, 13.125 fully open; 13.5 the Compass falls, 13.71 on the stone; 14.5 hands on his head
- 15.75 the snout pushes in, 16.375 again; 16.75 to 17.25 jaws open, fire; 17.25 to 18.0 running steps, 18.375 a big step, 18.5 over us
- 18.75 the great devil comes up, 19.125 stands (breath), 19.625 eyes to him, 20.125 grin, 20.75 to 21.125 one huge rush away; 20.875 to 21.375 the mouth slides out, growling
- 21.5 band, steps; 22.375 the bull stops, 22.425 to 22.875 breathes in, 23.04 to 23.975 THE HORN; 23.925 stars lie on the road
- 24.625 angels, quite calm, one wing beat every half second
- 26.75 feet of the stream; the Marotte lands 26.875; gasps 27.375, lands 27.5; hops 28.25 / 28.5 and 29.0; 29.25 THE KNOCK (staff on wood, bells); lands 29.5
- the snail heavy at 29.5 and 30.0; the shell from 30.6, on into s25

## Sound now
Table: `audio/cues/s10.json` (109 cues). One place: the draught through the hole, the same in s25 and s11; gone when the hole is shut, back stronger. Three waves: (1) one pulse of 0.625 s, on every strong beat a being strikes the page, each with its own colour; (2) quiet, the pure circle sound for the gold line, true silence 10.95 to 12.0, then the string snaps on G; (3) hinge, fire, a devils' drone on B flat over F, which is the drone of s25. The horn is the loudest moment of the scene. Angels: one clear voice on F. The great tear sound of s09 is left out on purpose. The light of s09 runs 1.5 s in; no hit at the cut to s25. Nobody has listened to it; checked with meters.

## How it is built
- `scene.py`, `act1.py`, `burst.py`, `hell.py`, `far.py` (he, small, in every wide shot), `world.py` (light and shadow on paper figures), `actor10.py` (the king: a **copy** of `scenes/s09/actor.py`; changes there do not reach it). The hole: `kit/tear.py`.
- Pictures: `assets/cut/s10/`, `assets/plates/s10/`. Bakes, in order: `bake.py sky bar roads`, `bake2.py`, `bake3.py scroll tower drum last`, `bake_shell.py`, `bake_skin.py` (snail), `bake5.py heads sky3 notes`, `bake6.py` (clean limbs), `bake_hell.py`, `bake_sil.py`, `bake8.py`, `bake_eyes.py`, `bake_six.py`, `bake_six2.py palm form eye`. No script makes `mouth_grit.png` and `margin.jpg`: never delete.
- Used by others: s25 (mouth, smoke, shell, snail, sky3, tower), s11 (shell, snail; `bake3.py` for its tower), s18 (mouth), s09 (tower), t_tear. Borrowed: `king/` and cape of s09, the hands of s18, Form of s12, wing of the Geometer.
- `cpu.py 2.5 4.6`: layout stills without the graphics card (no light, no hole).

## Learned the hard way
- The outburst works with FIVE beings, one by one, lit, large. Seven dark shapes together were recognised by nobody. They must look as they do later: hand s14, Form s12, eye s16.
- He hauled a flap of sky over the hole: blue on blue, not understood, out. Also out: a grey pyramid, a devil peeling off the border, a tug of war with a scroll.
- Head and mouth must leave the picture before the cut at 21.5; they come back in s25.
- After the horn no star may be in the sky.
- When he crouches the closed robe hides his legs (`feet` in `actor10.py`); else it looks like red trousers.
- Clocks: `band()` runs on an old clock (`OLD`), `giant()` on one that ends at 18.0.
- Live snail to big shell: w = height x 1.022, not 2.03 as docs/cast/drolleries.md says.

## Weak points
- 1.6 to 4.3 and 5.4 to 8.0 his arms hide his face.
- 10.6 to 12.7 the stars beside the seam are smeared; the gold line looks different before and after 12.0. A cure was made and never used, because 8.0 to 15.7 was locked then: `git show 0a90188:scenes/s10/act1.py` (one gold line from the first stroke to the snap, no smeared stars, his feet inside the rim of the tower). It belongs to a longer version of the scene: take over the drawing, not the times.
- 15.75 he and the tower jump from the middle to the left edge.
- 20.875 to 21.375 head, smoke and mouth leave at once, a crowded half second; petals show through the open mouth.
- 21.5 the road of vellum is suddenly there.
