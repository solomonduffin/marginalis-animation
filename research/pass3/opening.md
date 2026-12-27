# The opening, 0:08 to 1:17: why it goes still, and a living version

Critique and plan only. No scene was changed. Times inside a scene are seconds of that scene; film time stands at each heading. Measured with [life.py](life.py) and [life_cast.json](life_cast.json) on the finished clips of version 2.

## 1. In short

- **The note is right and can be measured.** In May, July and November nobody moves at the end: the people stop at 7.0, 5.4 and 7.0 of 8.5 seconds. In November six of ten figures and animals never move at all.
- **We did this ourselves.** The first finished versions of the same day were livelier. They were cut down under the rule "less". Kept clips in `history/`:

| cast alive, average | first version | version 2 |
|---|---|---|
| s21 May (4.0 to end) | 3.4 of 11 | 1.5 of 11 |
| s22 July | 2.8 of 9 (third version) | 2.2 of 9 |
| s23 November | 3.9 of 10 | 1.1 of 10 |

- **So much of the work exists.** `git show 9fb03b0:scenes/s23/scene.py` still drives the flax woman, the woman with the basket, the hogs and the man in the barn. Their cut layers are in `assets/cut/s23`. The falling grass is still in `scenes/s22/grass22.py` (`row`, `rows`), unused.
- **But do not simply go back.** Those versions also died at the end (s23: 7.0 to 8.4 dead in every version), and the note at the time was that five actions at once could not be read. What was missing was rank, not fewer people: one large movement leads, the others are small, steady and out of step.
- **The core of the fix: people work, they do not perform one move and wait.** The picture is cut away from while they are still working.

## 2. Why everything freezes: the rules

ACTING.md was written for the Fool and for story beats. There it works. These four pictures have no story beat, and there the same rules stop the world.

| rule | what it does here | loosened, for pictures without a story beat |
|---|---|---|
| 3 Move, arrive, hold | one forkful, then 7 seconds of statue | Work is a **cycle**. The hold lives inside it: 2 to 4 poses at the top or at the hit, never a final stop |
| 4 One thing at a time | when the woman walks the mowers stop; when the birds fly the yard stops | **One leads, the others go on small.** Others stop only for a named beat of at most 1 s, and only those near it |
| 9 Side figures: one feeling, held; crowds together | six of ten in the yard never move | A side figure keeps **one small job** all the time. Two workers never hit on the same pose |
| 10 No new business in new time | the added seconds became waiting | Added seconds hold more rounds of the same work, plus one or two crossing events |
| DIRECTOR.md: "rest at both ends", s23 "everybody else is still" | half a second dead at the start, 1.4 to 3 s dead at the end | Rest only at the start, at most 0.25 s (s21 needs it for the join). Cut out **while they work** |

Keep: the painted heads (tilt at most 10°), 8 poses a second, the slow camera, and every rule for the Fool and for story beats (s24's flake, the snub in s02).

## 3. Why the birds work

The pigeons in s23 are the best stretch of the four pictures: 12 to 31 of 144 fields live, against 0 or 1 afterwards.

1. **A cause.** The hard blow comes at 3.75, the first birds at 3.875.
2. **They start one after another.** Three, then the flock, over about 0.9 s.
3. **23 bodies, one thing for the eye.** One group on one path.
4. **They cross the picture, and its depth.** About 1,900 px at roughly 850 px a second, in front of the dovecote and then behind it. The boat makes 175 px in all, at 50 px a second.
5. **No two alike.** Each has its own wing beat, height and speed.
6. **The world answers.** Two men look up and follow.
7. **It ends.** They come home, and one late white bird is the full stop.

The recipe: *cause, staggered start, one long path through the depth, an answer, a full stop.* Every event below follows it.

## 4. The five scenes

Difficulty: small = layers exist, timing only; middle = one or two new cuts or a new cycle; large = new plate or new drawing of a big figure.

### s21 May, the river (film 0:08.5, 8.5 s)

**Census**

| who | moves now | still |
|---|---|---|
| boat | glides 0.5–3.9 | sits for 4.6 s |
| ferryman | leans on his pole 0.6–2.5 | then a statue |
| lady with lute | plays 0.5–4.75, looks and waves 5.0–5.75, hand down 6.4–6.9 | end |
| flute player | sways 0.75–3.75 | rest |
| drinker | lifts the jug 1.0–2.9 | jug at the lips for 5.6 s |
| third man in the boat | only carried by the boat | always |
| falconer | rides in 1.5–3.75, greets 4.25–4.9, hand down 6.5–6.9 | rest |
| second rider, man on foot | come in 1.5–3.75 | then never |
| horses | walk in 1.5–3.75, small nods after | mostly |
| falcon | wings 4.4–5.0 | rest |
| swan | 7.0–8.0 | hidden before |
| stork, far walker | | always (painted into the land) |
| water, leaves | faint shimmer throughout | below what the eye counts |

**Dead: 5.4 to 6.75, and 6.9 to the end.** 42 % of the scene.

**Living version**

| time | leads (what the eye follows) | goes on small |
|---|---|---|
| 0–0.25 | nothing; frame 0 is the painting | |
| 0.25–2.0 | the boat: first push of the pole at 0.375 | lute, flute, oar |
| 2.0–4.0 | the riders cross the bridge without stopping | second push at 2.0, drinker tips the jug |
| 4.0–5.0 | the greeting: the lady's hand up, the falconer's hand up. The white horse stops for 1 s | lute silent for this second, flute goes on |
| 5.0–7.0 | **event:** the falcon leaves the glove at 5.0, flies out over the river, passes behind the boughs of the boat, and is back on the glove at 6.75 | riders walk on at 5.0; pushes at 3.625, 5.25; ferryman's painted head tips up at 5.75 |
| 7.0–8.5 | the swan crosses the front with a wake; the boat is still gliding at the cut | last push 6.875, lute again, riders leaving at the left |

- *Work cycles:* pole push every 1.625 s (5 poses push, 8 poses recover). Each push moves the boat about 40 px, which then eases but never reaches zero. That is about 200 px instead of 175, spread over the whole scene. The boat rocks 1° with each push. Lute hand every 3 poses, flute sway every 8, never together.
- *Ambient:* cloud shadow over the meadow, water marks that travel, leaves on the boat's boughs trailing the push.
- *Layers:* boat, pole, ferryman, lute, flute, jug, horses, hoofs, falcon and swan are all cut. **New:** falcon in flight, drawn like the pigeons (8 wing poses, `birds.py` as model); optional stork cut out of the land plate, to dip its bill.
- *Difficulty:* boat, music and swan small; falcon middle; riders walking for the whole scene **middle**, because the road at the left edge and the hidden part of the brown horse need checking first.
- *Limit:* a boat that travels much further runs onto the green bank at the lower right. Check the end position on one still.
- *Join:* s01 falls into frame 0 of s21. `scene.py` draws the painting for the first frame; nothing may move, appear or be recut in it. Otherwise s01 must be rendered again.
- *Already tried and bad:* the jug going down to the lap, turned heads, flags, a bending swan. Not proposed again.

### s22 July, the hay (film 0:17, 8.5 s)

**Census**

| who | moves now | longest still |
|---|---|---|
| man on the cart | 0.25–1.4 | 7.0 s |
| boy with fork | one forkful 0.25–2.5 | 5.9 s |
| brown horse | never | 8.4 s |
| grey horse | nods until 5.4 | 3.0 s |
| woman with flask | walks 1.4–2.6, lifts it 3.1–3.6 | 4.6 s |
| red mower | swings at 1.0 and 2.25, stands up 4.1–4.75 | 3.6 s |
| second mower | the same swings on the same poses, looks 5.0–5.4 | 3.0 s |
| raker | four tiny pulls 0.9–4.0 | 4.4 s |
| butterflies | 5.9 to about 8 | |
| grass | gusts at 5.4 and 7.0 | below what the eye counts |

**Dead: 5.4 to the end, 3.0 s.** The worst of the four. The grass is never cut: the scythes go through it and nothing falls.

**Living version**

| time | leads | goes on small |
|---|---|---|
| 0–2.75 | the mowers, **in turn**: red hits at 0.5, 2.0, 3.5 …, the second at 1.25, 2.75, 4.25 … Each stroke lays a row of grass down | boy's fork, raker |
| 2.75–4.5 | the woman comes along the fence and lifts the flask at 3.875 | mowing goes on |
| 4.5–5.5 | red alone stops, straightens, wipes his brow | the second mower does **not** stop |
| 5.5–7.25 | **event:** a hare breaks out of the uncut grass in front of the second scythe at 5.5, runs left across the meadow in three bounds, under the horses' noses, and is gone at 7.0 | grey horse throws up its head at 6.5; red's painted head tips after it |
| 7.25–8.5 | red bends and mows again, 7.5; cut in the middle of the next stroke | everybody works |

- *Work cycles:* mowing 1.5 s each, half a cycle apart, a small step forward each time. Boy and cart one shared forkful every 2.5 s. Raker one long pull every 1.25 s. The woman walks for longer and more slowly.
- *Ambient:* one cloud shadow over the meadow from 1 to 7; butterflies rise where the grass falls; the brown horse gets an ear and a lowered head.
- *Layers:* all figures are cut. Grass rows exist as code. **New:** the hare (`w90_f153r_hares` or `florilegium_f7_snail_dog_hare`, both CC0; the better-looking one in Douce 5 is CC BY-NC, so rather not), four running poses, painted over in the colours of this page; the head of the brown horse.
- *Difficulty:* cycles small; grass small to middle; brown horse small; hare middle. If the hare looks pasted on, use larks drawn like the pigeons, rising from the same spot: small.
- *Known limits:* red's stroke must stay low; the far hand of the second mower stays on the pole. The falling grass was once taken out as "too much", but then it came together with bread, a sitting man and a turning boy. Bring back only the grass.
- *Join:* hard cuts at both ends. Free.

### s23 November, the yard (film 0:25.5, 8.5 s)

**What the painting shows.** This is mostly flax work. The two men beat flax with ribbed mallets on bent handles. The woman at the left holds a scutching blade raised over a board. The real thresher stands in the barn with his flail up. The woman at the right empties a basket into a trough for two hogs. **Every one of them is painted at the top of a stroke.** The page asks to be moved.

**Census**

| who | moves now | longest still |
|---|---|---|
| man in blue | hits at 0.75, 2.25, 3.75; looks up 4.0–5.0; head 6.6–7.0 | 1.6 s |
| man in red | hits at 1.5, 3.0; looks up 4.1–5.0; head 6.4–6.75 | 1.6 s |
| 23 pigeons | 3.9–7.5 | |
| flax woman, woman with basket | never | 8.4 s |
| thresher in the barn, man in the small window | never (birds pass in front) | 8.4 s |
| two hogs at the trough | never | 8.4 s |
| four pigs | breathe by 1°, too little to see | 8.4 s |

**Dead: 7.0 to the end.** Before that the picture is carried by two men and the birds.

**Living version**

| time | leads | goes on small |
|---|---|---|
| 0–3.75 | the two men in turn, as now | flax woman strikes at 0.375, 1.875, 3.375; thresher at 1.0, 2.75; basket pours 1.25–2.5; hogs eat |
| 3.75–4.4 | the hard blow, birds up | the woman's blade stays in the air for 1 s |
| 4.4–6.0 | the birds; the men look up | **women, thresher, hogs work on.** Only the men stop |
| 6.0–7.25 | birds land; blue hits again at 6.0, red at 6.75 | one pig trots 150 px to the straw 6.25–7.5 |
| 7.25–8.5 | the late white pigeon pushes in at 7.375 | blue hits at 7.5, red at 8.25: cut on the work. **No bird flies up this time**: they are used to it |

- *Rank keeps it readable:* the two men are large and in the middle. All others stay in place and move only an arm or a head. Nobody at the side hits on the same pose as the men.
- *Layers:* all exist (`wL_body/fore/hand`, `wR`, `basket`, `hog1/2`, `man_low/up`, pigs with tails, birds). The old code is in commit `9fb03b0`. **New:** legs for one trotting pig, or let it only root in the straw.
- *Difficulty:* small. The best return for the least work of all five. Pig trot middle.
- *Known limits:* the red man's mallet must not go higher than today. In the old version the thresher only rocked at the hips; at that size it is enough if the flail turns too.
- *Join:* hard cuts. Free. New hits need new sounds (sound comes last).

### s24 Winter (film 0:34, 11 s): keep it quiet

**Census**

| who | moves now |
|---|---|
| older man | cuts 0.4–0.6, ties 0.9–1.75, looks at the flake to 3.5, pole down 3.6–3.9, walks 4.1–5.0 and 5.75–8.4 |
| younger man | walks 4.4–7.75 |
| neighbour woman | walks 0.75 to about 5 |
| man at the far hut | goes in at 4.75 |
| woman at the door | goes in 5.25–5.75; lamp 6.25–6.75; door 7.4–8.7 |
| last leaf, one flake | leaf 0.5–2.0; flake 1.5–2.25 |
| snow, smoke, windows | snow and smoke soft; lights at 6.75, 8.6, 8.9 |
| ship, second boat, rooks' nest | never |

**Still at 1.75–3.4.** That is the flake, the silence of the scene, and it stays. The other gaps are 0.4 s, near the end (9.1 and 10.4).

**Living version: birds, and one thing more**

| time | leads |
|---|---|
| 0–3.5 | exactly as now |
| 3.5–8.5 | **a line of nine geese**, far and small, high in the pale sky, from left to right behind the bare branches. They come when the flake has melted: the year is going, and the men go home too. They are the second thing the eye finds, never the first |
| 9.0–10.0 | **one crow** comes in low from the right and lands on the top of the bare tree by the rooks' nest. A little snow falls from the twig. It folds its wings |
| 10.0–11 | nothing. Snow falls |

- *Why it fits:* the same painter put birds like these, single thin strokes, into the sky of the companion page (`bening_villagers_church`). Draw them after those: about 20 to 30 px wide, one grey-brown, 4 wing poses, slow.
- *Layers:* bird code from s23; sky and trees are layers. **New:** two small stroke birds.
- *Difficulty:* small. *Join:* hard cuts. Free.
- *Not:* no dog, no more people, no moving ship. If only one is allowed, take the geese.

### s02 The builders (film 0:54; scene 32 s, builders at 9.0–12.9)

**Census**

| who | moves now |
|---|---|
| lad with plank | in with the dog 9.0, blow 10.0, sees his cap on the pig 11.5; alive 86 % |
| man in red | moves a spade on the spot; alive 93 % at 10–11.75 |
| pig | alive 64 % |
| house | an open roof frame with a ladder, **and nobody on it** |
| path after them | empty 12.75–13.6 |
| village shot 20.5–23.9 | red man stops working from 21.4 to 28; pig stands from 21.5; snail creeps |

**Here the measure and Solomon do not agree, and Solomon is right.** The tool finds the builders alive. What it cannot see: they fidget on the spot, and **nobody builds**. The one gag is over, the house has not changed, and the camera leaves over an empty path. The village shot then really does freeze.

**Living version**

| time | leads | goes on small |
|---|---|---|
| 9.0–10.0 | lad and dog, as now | on the roof a man in the frame hammers, 2 hits, rest, 2 hits; a boy climbs the ladder with a bundle of straw |
| 10.0–11.5 | the cap gag, as now | the roof hammers softly once; the boy climbs on |
| 11.5–12.75 | the lad laughs, **goes on** with his plank; the roof man reaches down for the bundle at 12.0 and lays it: **the first patch of thatch is on the house** | red digs, earth flies off the spade |
| 12.75–13.6 | six sparrows leave the hedge ahead of the camera and lead the eye along the empty path to the next picture | |
| 20.5–23.9 | the Fool, alone | roof, spade and pig work on, small. **That they do not stop is the snub.** Nobody turns round |

- *Layers for the roof:* the carpenter in orange with raised hatchet, already cut as `s07/hammer` (from `weltchronik_ark_carpenters`, CC0), kneels: right for a roof ridge. The man on the ladder, already cut as `s07/blueman` (from `alexandre_tomb_builders`, CC0), carries a load on his shoulder. Both also work on the tower in s07, so repaint their coats here. If they do not match the valley, use the man on the haycart and the straw bundle of s22. **New:** an arm joint for the hatchet, thatch patch from the `house_done` plate.
- *Difficulty:* hammering man and sparrows small; ladder boy middle; thatch that grows middle.
- *Trap:* s18 loads `zonec.py` and parts of `scene.py`, and s06, s07 and s18 load `valley.py`. **Put the roof into `act2.py`**, or s18 changes too. The roof must agree with the later state of the house in s18.
- *Join:* the last frame of s02 meets s03. Nothing here touches it.
- *Watch:* in 20.5–23.9 the background must stay under the Fool: no movement larger than a forearm.

## 5. A rule that catches a dying picture

`python research/pass3/life.py s23` takes about 10 s, needs no graphics card, and reads the finished clip. The camera's own movement is taken out. "Moved" means travelled at least 3 px (of 1920) in a quarter second, so tremble, grain and a breath of grass do not count.

1. **Picture.** Of 144 fields (16 × 9), at least 6 live. Never fewer for longer than **0.5 s**.
2. **Cast.** Of the named people and animals, at least 2 are alive. Never fewer for longer than **1 s**.
3. **Statues.** No one in the cast is still for longer than **2 s**, unless the brief names that figure as resting.

Silence wanted by the story is written into the brief with its seconds, like the flake in s24.

| scene | dead | longest dead stretch (rule 1) | fewer than 2 alive, longest (rule 2) | statues (rule 3) | verdict |
|---|---|---|---|---|---|
| s21 | 42 % | 1.50 s, and 1.38 s | 1.38 s | 8 of 11 | FAIL |
| s22 | 43 % | 3.00 s | 3.00 s | 9 of 9 | FAIL |
| s23 | 22 % | 1.38 s | 1.62 s, twice | 8 of 10 | FAIL |
| s24 | 30 % | 1.62 s (the flake, wanted), else 0.38 s | 1.62 s (the flake) | 4 of 6 | passes 1 and 2 once the flake is named |
| s02 | 2 % | 0.62 s (empty path) | none | 0 of 5 | FAIL by a little |

For comparison, rule 1 only: s01 longest 0.38 s, s03 0.62 s, s13 none, s25 1.00 s.

**Limits, honestly**
- Rule 3 is read from the "longest still" column; the tool prints PASS or FAIL only for rules 1 and 2.
- Boxes were set by hand and hold only while the camera is calm: s21 from 4.0, s24 up to 4.0, s02 at 10.0–11.75. A bird that crosses a box counts as life in it (the thresher in s23).
- It measures movement, not sense. s02 shows that: alive, but nobody builds. So one question stays for the eye: **what is different in this picture at the end?** May: the riders have gone by. July: grass lies cut. November: the birds are back. Winter: the light is on. Builders: there is thatch.
- It has no upper limit. My guess for "not crazy busy" is about 60 of 144 fields; s13, which is meant to be full, has mostly 75 to 144. The first living version should set the number.

## 6. One more painting, if wanted

**June, the sheep shearing** from the same book as May, July and November (`landscapes/spinola_jun_sheep.jpg`, close view `people/spinola_shearing.jpg`, Getty, CC0). Seated people whose hands work, so cycles without walking; sheep, geese, a pond with ducks and ducklings, a well sweep. Its events come by themselves: a shorn sheep jumps up and runs off; ducklings follow across the pond. It would stand between May and July and cost about 8.5 s. One goose, one duck and one sheep from it are already used in s02. The upper left is partly covered by the calendar frame, as in November. Difficulty large (a whole new scene).

My advice: **not needed.** The length is liked. First make the four pictures live.

## 7. Order of work

1. s23: bring the side figures back, small, and resume work after the birds. Small.
2. s22: endless mowing in turn, grass falls, then the hare. Small to middle.
3. s21: boat never stops, falcon flies, riders cross. Middle.
4. s02: the roof is worked on, sparrows over the empty path, the village works on behind the Fool. Middle.
5. s24: geese and one crow. Small.

Run `life.py` on each draft; then watch it once without the tool and ask what the eye followed.
