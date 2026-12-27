# Hell from Europe: what is here, what was cut, what is missing

Collected on 26 December 2026 for the scenes after the tear (chaos.md, chaos_plan.md). The other cultures are in world_demons.md.

- Scans: `research/raw/hell3/` (not in the repository), every one with page, holder and licence in `research/sources/hell3.jsonl`. Only public domain and CC0.
- Cuts: `assets/cut/hell3/` with `index.json` (what it is, pose, what it could be doing, which way it faces, ground it needs, event numbers of chaos_plan.md in `plan`). A name in this text is a name there.
- Land: `assets/plates/hell3/` with `layers.json`.
- Pictures to look at: `img/hell_cast_1.jpg` to `_4.jpg` (1 and 2 from paintings, 3 and 4 from engravings; the number is the longer side in pixels), `img/hell_land.jpg`, `img/hell_tint.jpg`.

## 1. The scans

| scan | size | good for |
|---|---|---|
| Bosch, Haywain, hell wing (Prado) | 3840 x 11234 | the best single find: devils who **build a tower**. Three masons, one with an axe, a mortar tub, a hunter with horn and pole; above them a burning sky with black ruins |
| Follower of Bosch, Christ's Descent into Hell (Met), whole and six close views | 4000 px each | the land of the scene; the porter and the black hooded beak in very large |
| Bosch school, St Anthony with many devils (Rijksmuseum SK-A-1795) | 5480 x 4210 | the snouted man with one free arm, the dancer on a wooden leg, dogs in armour |
| Huys, St Anthony (Met) | 4000 x 3000 | soft dark hybrids, bird lady with a dish |
| St Anthony with the house that is an old woman (Rijksmuseum SK-A-3240) | 3522 x 2714 | the house, the man on the flying fish, a patched sail |
| Bruegel, Fall of the Rebel Angels (Brussels) | 3840 x 2772 | everything that falls and flies, in daylight colours |
| Bruegel, Dulle Griet (Antwerp) | 3840 x 2774 | Griet herself, the giant with the boat, small round ones |
| Bosch, St Anthony (Lisbon) | 3840 x 1990 for all three wings | the skating messenger with funnel hat and letter; figures only 150 to 450 px |
| Bosch, Garden of Earthly Delights (Prado) | 3840 x 2186 for all three wings, so the hell wing is only about 850 px wide | ears with knife, tree man, hurdy-gurdy, bird on the high chair: known to everybody, but small here |
| Follower of Bruegel, St Anthony (Washington) | 3840 x 2619 | a hill with eyes under a hood, a fish that is its own funeral, a white pilgrim; a green, bright landscape, good as a contrast |
| Swanenburg, Aeneas in the Underworld (Leiden) | 3840 x 2726, photograph with frame | the ship of the dead, a second mouth of hell, burning city |
| Swanenburg, Last Judgment (Rijksmuseum) | 5649 x 1720 | a wide burning distance |
| Bruegel's engravings: seven sins (six of them), Last Judgment, Limbo, Big Fish, St Anthony, and others; Bosch's Mussel | Rijksmuseum scans of about 6400 px, Met about 3700 px | the largest and cleanest figures of all; line only |

The "not settled" list of chaos.md, section 10:

- **Lisbon St Anthony:** here as a reduced copy. The original (7800 px) exists on Wikimedia Commons; the server refused it all evening.
- **Swanenburg:** settled. The Leiden painting is CC0 at 4946 px, with two close views of 5472 px.
- **Mandijn:** found in the public domain (4090 x 2308, and a close view of the fire, 5472 x 3648), not yet downloaded.
- **Limbourg Hell:** the leaf with Lucifer on the grill was not found in good quality. The Fall of the Rebel Angels from the same book is there at 4097 x 5197, not yet downloaded.
- **Garden of Earthly Delights:** here as a reduced copy. The original is 39137 x 22279 (hell wing about 8500 px wide); the server refused it. A sharp version of the wing alone has a share-alike licence and stays out.

`out/check/hell3/` holds the download lists with exact titles, so the rest needs one command when the server is calm again.

## 2. The cuts

194 pieces: 148 creatures, 40 machines and buildings, 6 props. 26 are under 300 px and only good for the distance. Edges were looked at enlarged on a dark and on a light ground, colours at the edge come from inside the figure. Things to know:

- **Official.** Four to choose from: `official_funnel` (our own pairing: man with a snout from the Amsterdam picture, wearing the tin funnel of the same picture), `beak_official`, `hood_grin`, and for wide shots `skate_letter`.
- **Carrying, running, sitting** instead of standing: `porter_block`, `plank_porter`, `boat_giant`, `fish_ladder`, `griet`, `horn_hunter`, `knife_knight`, `bowl_beggar`, `imp_fork`, `duck_pusher`, `hat_pusher`.
- **Dark figures need a light ground:** `beak_hood`, `claw_black`, `black_faller`, `adze_black`, `wing_ship`. They vanish in the dark, which can also be a joke.
- **Line only:** the field `line_only` marks the engravings. On light ground some have no outline of their own at the paper-white places.
- Repaired by hand or by the fill tool: `egg_giant`, `coin_pourer`, `flute_crawler`, `fish_mouths`, `bird_lady_platter`, `hood_grin` (second leg is a copy of the first).
- Not perfect: `barrel_rider` carries some water lines, `knife_whale` and `scythe_knight` have lost their blades, `star_pilgrim` is several devils in one piece, `monk_pig_book` ends at the picture's edge.
- From reduced copies and therefore small: everything out of the Garden and the Lisbon picture (`tree_man` 552 px, `prince_chair` 434 px without its far legs, `ears_knife` 273 px, `skate_letter` 315 px). Cut them again when the large scans come.
- Left out on purpose: devils and tormentors with turbans, everything with a wound at the centre, all holy persons.

**Colour for the engravings** (`img/hell_tint.jpg`, rows from above): line; colours of an old hand-coloured book; ember; cold. 22 figures are done in the second way, in `assets/cut/hell3/tint/`. Recommendation: the second row, because it stands beside the painted figures without looking like a drawing. The pigments spill over the lines a little, as in the old books.

## 3. The land

Christ's Descent into Hell, put together from the whole and the close views: 7394 x 3344 px, brightened a little. Seven parts, back to front:

1. `sky.jpg` burning sky, without land
2. `far.png` ruins, fires, river, the owl, the bell; filled where something stood in front
3. `mid_rock.png` the giant like a rock, lying
4. `mid_house.png` the giant's head with the house
5. `near_left.png` bank with the skeleton
6. `near_wall.png` round wall with stairs
7. `near_right.png` cliff, beast, gallows

Each part can fall into the valley alone. In the look test they are pushed apart by up to 900 px, the holes do not show. The fills are soft: good behind other things, not for a close shot. A man and a devil with turbans in the lower right corner were painted out.

A second land, if one is wanted: the upper half of the Haywain wing, black tower before an orange sky, much brighter and simpler.

## 4. The best twenty

**For a joke**
1. `official_funnel` shows everybody to the end of the queue.
2. `skate_letter` skates past with a letter. It is for us.
3. `mason_red`, `mason_blue`, `mason_hat`, `adze_black`: a building site in hell, in the corner of every scene. The tower grows, and the axe takes away the beam they stand on.
4. `griet` has robbed hell and runs home with the pans.
5. `belly_barrow` pushes his own belly.
6. `crank_crawler` eats from the bowl on his own hat.
7. `knife_knight` charges through the picture; much later he comes back, faster.
8. `mussel_choir` floats down the river of fire and sings.
9. `mouse_moth` lands on its hands and pretends that it was meant so.
10. `fish_fly` crosses every sky at the same speed.
11. `pot_man` is offended.
12. `tower_toes` stands on tiptoe to see better.
13. `imp_fork` sits on a wall, back to us, and watches the end of the world.

**For a fright**

14. `beak_hood` reaches out of the dark with both arms.
15. `hood_grin` looks at us while all the others work.
16. `giant_mouth` opens.
17. `horn_hunter`: the green face under the hood does not move.
18. `moth_lady` is seen only from behind.
19. `wing_ship` with its load of people, silent.
20. `hill_eye`: a hill, until it blinks.

## 5. Still missing

- The Garden, the Lisbon St Anthony, the Rebel Angels and Dulle Griet at full size. The first is the most important: harp and lute, ears with knife, tree man, bird on the chair and the drum would then be large enough for the foreground.
- Bosch's Last Judgment in Vienna and in Munich (fragment), Saftleven's and Jan Brueghel's hells: found and listed, not downloaded.
- Someone with a real broom or rake (`club_monk` and `scythe_knight` are makeshifts), a two-handed saw, a rope-dancer with a pole.
- Runners on the ice in black: only `beak_hood`, `claw_black` and `adze_black` so far. Five poses are wanted.
- A large claw, leg or wing for wiping cuts.
- Black windmills with loose sails. `windmill_head` is a mill, but a pale one.
