# ARCHITECTURE: catalogue for scenes 04, 06, 07, 08 (also useful in 01, 02, 05, 11, 19)

Files are in `research/raw/architecture/`, sources and licences in `research/sources/architecture.jsonl`. All `--use film`.
Boxes are `[x0,y0,x1,y1]` in pixels of the saved file, with a small margin. **(v)** = box cropped and looked at. The rest were read off a coordinate grid, so allow about 20 px.

## Read this first
- **Three families that match each other.** Do not mix them inside one building.
  1. *Regensburg Weltchronik, Getty Ms. 33*: black outline, flat blue and red grounds, gold. Scene 07 hero shots.
  2. *Coloured Nuremberg Chronicle 1493 (Munich copy)*: black woodcut line, red, blue and yellow roofs on near-white paper. Easiest to key and stack. Scenes 06 and 08.
  3. *Josaphat manuscript, Getty Ludwig XV 9*: red and green wash on bare paper, huge scale. Scenes 05 to 08.
- **The tower is a kit.** Repeat the middle storeys of `babel_schedel` for any height, use `babel_getty_ms33` for close-ups of masons and crane, and `babel_bruegel_vienna` for the vast version at the end of the rise.
- **A joke the book already tells.** The Nuremberg printers reused one woodblock for several cities: `city_schedel_116` (Damascus) = `city_schedel_153` (Naples), and `city_schedel_109` (Nineveh) = `city_schedel_137` (Corinth). Scene 06 can cut between the "different" identical towns.
- Watch for lettering inside buildings (Jerusalem's gates and temple, the Ezekiel elevation). It is small, but paint it out in close-up.

## A. The tower (scene 07)
| File | What | Boxes |
|---|---|---|
| `babel_getty_ms33.jpg` 4409x6492 | **Hero.** Tower, crane, treadwheel, king, six masons, solid blue sky | tower, crane, masons [850,410,3440,3900] (v); king [290,1860,1110,3880] (v); mortar man and stone basket [1960,2630,3480,3830] (v); crane head and wheel [1700,420,2990,1500] (v); mason in pink hat [1040,800,1570,1990] (v); bricklayer [1430,1500,2320,2230] (v); green mason on rope [2230,920,2930,2090] (v) |
| `babel_schedel.jpg` 4839x7000 | **Stackable.** Thin tower, yellow crane, two people falling off | whole [1100,680,2330,5810] (v); repeatable storeys [1130,1790,2060,3560] (v); crane with stone [1315,680,2095,1760] |
| `babel_weltchronik_tall.jpg` 1280x1948 | **Stackable, on flat blue.** Tall white tower with identical storeys, twin cranes, masons' lodge. Smaller scan: fine up to about 900 px tall on screen | tower and cranes [80,130,610,1800] (v); repeatable storeys [185,745,495,1265] (v); lodge [510,1400,1180,1900] (v) |
| `babel_nypl_spire.jpg` 1920x2397 | Thin stepped spire on blank paper, clean silhouette. White balance is cold | tower [990,440,1500,1880] (v) |
| `babel_bedford.jpg` 960x1342 | The treatment's named look. **Benchmark only**, too small to cut | tower [220,80,660,1080] (v) |
| `babel_ystoires_flemish.jpg` 3155x4425 | Flemish miniature, very fine: round tower with crane, ark, burning castle | tower and crane [2030,0,2560,1500] (v); stonecutters [1800,1270,2640,1800]; ark [650,190,1370,1180] (v); castle and blue-spired chapel [1620,1150,3060,2950] (v) |
| `babel_bruegel_vienna.jpg` 10000x7317 | Structure, scale and light reference, and distant view | tower [2000,0,9300,5900] (v); king and masons [1000,5400,2750,6950] (v); huts and arches [4900,3050,6300,4000] (v); harbour [7500,3400,10000,6700]; city [0,2600,2700,5300] |
| `babel_getty_linedrawing.jpg` 4760x6294 | Spiral tower in pen only. Good for the tower drawing itself, or scene 17 | tower [1500,40,2700,3750] (v) |
| `babel_facial_chronicle.jpg` 2002x3536 | Russian tiered tower, green wash | whole [160,600,1900,3380]; masons in the top gallery [410,620,1680,1340] (v); king on throne [1320,2230,1900,3150] (v) |
| `babel_wenceslas.jpg` 1231x1712 | Best treadwheels, with a man inside. **Small scan**: keep under about 500 px on screen | right treadwheel [760,340,1090,850] (v) |
| `babel_rijks_nimrod_print.jpg` 6058x4476 | Engraved round tower on spiral ramps | tower [2380,520,3560,2720] (v) |
| `babel_rijks_fall_anthonisz.jpg` 5440x4556 | The tower breaking up, 1547. For scenes 09 and 10 | tower [900,200,4300,3300] (v) |
| `babel_rijks_painting.jpg` 5950x6725 | Building site. **Very dark**, needs lifting | crane [1450,230,2200,1800] (v); gatehouse [500,1300,4250,4850] (v); camel [2130,5150,3220,6180] (v) |

## B. Cities and rings (scenes 06, 08)
| File | What | Boxes |
|---|---|---|
| `city_schedel_jerusalem_ring.jpg` 4825x7000 | **Hero of 08.** Complete ring city around a domed temple, hundreds of windows for the gold eyes | city [480,3180,3780,5880] (v); temple [1690,3170,2520,4480] (v); gate tower [800,4860,1250,5760] (v) |
| `map_jerusalem_round.jpg` 1919x2850 | Perfect-circle city c. 1200: what the compass would draw. Line of library lettering in the bottom margin: crop it off | circle [430,460,1640,1660] (v) |
| `city_getty_ms51_walled.jpg` 4633x7000 | **Look of 08.** Star-flecked dusk sky, gold domes, moat with swans | gatehouse, soldiers in front [580,1000,2130,3350] (v); round tower [3240,640,3650,1620] (v); sky [620,560,3200,900]; wall and moat [2000,2150,3600,2950] |
| `city_schedel_147.jpg` 4821x7000 | Paris, with a **giant gold warrior on a column**: effigy for 08 | effigy on column [3020,2920,3450,4100] (v); church tower [900,2820,1420,4770] (v); ship [940,4150,2800,5640] (v); whole [460,2830,3750,5650] |
| `city_schedel_109.jpg` 4825x7000 | Nineveh, crowned king standing on the gatehouse | gate and king [1950,3570,2650,5000] (v); domed church [3130,3580,3790,4620] (v); hill castle [720,3590,1680,4450] (v); **timber house** [2420,4640,2730,5230] (v); whole [500,3550,3790,5635] |
| `city_schedel_116.jpg` 4839x7000 | Damascus | gate [2010,4350,2720,5760] (v); church tower [3200,3080,3990,4650] (v); **row of half-timbered houses** [2650,5030,3620,5420] (v); whole [1180,3030,4460,5790] |
| `city_schedel_115.jpg` 4825x7000 | Rooftops crammed under a blue dome | domed church [2450,3080,3520,4330] (v); drawbridge gate [1350,4300,2350,5880]; whole [465,3065,3765,5900] |
| `city_schedel_141.jpg` 4821x7000 | Troy | castle with spire [2420,3230,3500,4490] (v); whole [430,3170,3670,6095] |
| `city_schedel_186_harbour.jpg` 4815x7000 | Genoa, houses curving round a harbour | lighthouse [1820,4560,2110,5560] (v); whole [900,3150,4400,5990] |
| `city_schedel_nuremberg_left.jpg` 4747x7000 and `city_schedel_nuremberg_right.jpg` 4784x7000 | Largest city view in the book. Butt the halves together for a panorama | left [1060,1600,4747,4700] (v); right [0,700,3780,5800] |
| `city_schedel_148.jpg` 4840x7000 | Mainz with river | whole [1200,2730,4470,5640]; rowing boat [3350,5060,3940,5480] |
| `city_schedel_200_jerusalem.jpg`, `city_schedel_137.jpg`, `city_schedel_153.jpg` | Hill city; Corinth and Naples (the repeated blocks) | hill city [0,2200,3950,5950] |
| `city_getty_josaphat_rooftops.jpg` 4353x6348 | **Whole city as one cut-out** on bare paper. Two men stand in front of its lower half | city [350,0,4250,6000] (v); onion tower [640,180,1490,3100] (v); triple-dome tower [3010,210,4030,3150] (v); tiled halls [1390,2060,3290,3400] (v); gate [1870,4015,3310,5825] |
| `city_getty_josaphat_hill.jpg` 4412x6463 | Green-roofed town between two towers, figures in front | town [0,200,4400,3400] (v) |
| `city_getty_jerusalem_walls.jpg` 4149x6498 | Grey walls, golden riders in the sky | left tower [1040,1330,1440,2780] (v); right tower [2630,1340,3010,2750] (v); rooftops [1400,1580,2640,2050]; plain wall to tile [1450,2050,1900,2620] |
| `city_getty_sudracae.jpg` 4801x6716 | City being stormed | blue-roofed tower [950,650,1600,3400] (v); tower with balcony [2040,540,2670,2550] (v) |
| `city_getty_tyre.jpg` 4775x6634 | Harbour battle | great ship with crew [740,460,3060,3090] (v) |

## C. Castles, churches, village (scenes 02, 05, 06)
| File | What | Boxes |
|---|---|---|
| `village_getty_bening_church.jpg` 6184x3630 | Bening workshop: village church, thatched cottage, winter trees, villagers | church [3480,280,5420,2620] (v); cottage [1800,1780,2650,2250] (v) |
| `churches_getty_seven.jpg` 3105x4500 | **Seven toy churches in a row**, already identical in size: ideal for the grid gag | row [620,880,2690,1780] (v); singles by x at y 860 to 1710: 649-950, 940-1250 (v), 1246-1569, 1569-1853, 1853-2129, 2129-2420, 2398-2707 |
| `church_getty_ringwall.jpg` 4511x6191 | Church inside a crenellated ring wall | wall and church [1330,1080,3440,2760] (v); church [2280,1090,2870,1760]; tree [490,1070,1460,2690] (v); tree [3255,1040,4110,2680] |
| `castle_getty_rose_f27.jpg` 3054x4578 | Small hexagonal castle, almost unobstructed | castle [2230,390,2740,1310] (v) |
| `castle_getty_rose_building.jpg` 3054x4578 | Walled rose garden still being built | castle [1420,400,2320,1080] (v) |
| `castle_getty_rose_door.jpg` 3054x4578 | Castle with gatekeepers holding keys | castle [780,600,1660,1350] |
| `castle_getty_roussillon.jpg` 4547x5737 | Brick castle on a hill in soft landscape | castle [3050,600,4400,1760] (v); crag [1080,850,2130,1760] |
| `tower_getty_barbara.jpg` 4027x6038 | Slim pale tower, starry sky | tower [2060,540,2600,3080] (v); castle corner [840,560,1280,3120] |
| `temple_getty_measuring.jpg` 3105x4500 | Small temple; John holds the measuring rod (echo of the compass) | temple [1900,190,2460,1130] (v) |
| `temple_schedel_elevation.jpg` 4746x7000 | Ruled elevations: the Fool's idea of a good house. Lettering on walls | tall front [1600,2700,2980,5640] (v); small block [3140,3950,4030,5650] (v) |
| `temple_schedel_plan.jpg` 4746x7000 | Ruled plan with green grid: overlay for the land being ruled | plan [1210,750,4240,5550] |
| `gate_getty_samson.jpg` 4362x6422 | Man carrying off a city gate | man and gate [1240,4480,2160,6420] (v) |

## D. Thrones, idols, effigies (scenes 07, 08)
| File | What | Boxes |
|---|---|---|
| `idol_getty_serapis.jpg` 4252x6347 | Gold-leaf idol on a marble column, two people kneeling | idol and column [3350,150,4060,1880] (v); worshippers [2770,650,3480,1880] (v) |
| `statue_getty_nebuchadnezzar.jpg` 4205x6576 | Gold-leaf colossus snapping in two | statue [2240,4380,2980,6400] (v) |
| `throne_getty_josaphat_canopy.jpg` 4214x6288 | Wooden Gothic canopy with stepped throne, huge | canopy [230,850,3870,6200] (v); throne [700,4300,2650,5900] |
| `throne_getty_josaphat_canopy2.jpg` 4286x6443 | Canopy bursting into leaves | canopy [0,250,4080,6300] |
| `throne_getty_anne.jpg` 4728x6679 | Queen on throne under starry blue canopy, gold hatching | scene [500,150,4400,4500] (v) |
| `throne_getty_josaphat_avenir.jpg` 4305x6359 | Seated king with court | whole page |
| `idols_getty_josaphat.jpg` 4322x6355 | Smashed pillars, demon idols | demon on pillar [2750,230,3750,4900] (v); bull [1700,3900,2540,5450] (v) |
| `idols_getty_josaphat_two.jpg` 4175x6292, `idols_getty_josaphat_four.jpg` 4201x6270 | Crowd praying to idols on red columns | horned idol [2250,480,3200,5000] (v); grey devil [3060,570,3860,5200] (v); worshippers [0,1560,2720,5800] |
| `palace_getty_samson.jpg` 4303x6647 | Red marble columns, balcony of faces | column [420,5080,700,6600] (v) |

## E. The ruined temple and the stone hand (scene 04)
| File | What | Boxes |
|---|---|---|
| `hand_constantine_thumb.jpg` 1920x2880 | **The colossal hand**, plain wall behind, easy mask | hand [270,150,1690,2700] (v) |
| `hand_constantine_fingers.jpg` 1920x2880 | Same hand, other side | hand [330,270,1680,2640] |
| `ruin_piranesi_maecenas_vault.jpg` 3000x2196 | **The set.** Buried vault, roots hanging, shaft of light, arch at right for depth | view [170,160,2810,2000] (v); caption stone to cover [1840,1840,2620,2000] |
| `ruin_piranesi_apollo.jpg` 3000x2372 | Curved roofless temple | view [70,70,2960,2230] |
| `arch_piranesi_drusus.jpg` 2820x1420 | Overgrown arch, foreground flat | arch [780,10,2070,1400] (v) |
| `temple_piranesi_cori.jpg` 3000x2289 | Small temple on a rock with a cave mouth | temple [1140,500,2050,1900] (v) |
| `cave_getty_oxydraces.jpg` 5097x7000 | People peering from cave holes. **Page is patched**, so only the top strip works | faces [2050,1040,4830,1700] (v) |

The hand is a photograph and the ruins are etchings: tint both to one stone colour, and lay an engraved hatch over the hand so it belongs to the page. The real hand points up; it does not grip. Hang the compass from the raised finger or wedge it between thumb and finger.

## Spare, not recommended first
`arch_piranesi_titus`, `prison_piranesi_roundtower`, `column_piranesi_severus`, `church_getty_wandrille` (tiny grisaille mason), `church_getty_churchyard`, `city_getty_jerusalem_destruction`, `temple_getty_ms33`.

## Gaps
- Bedford Hours Babel (the treatment's named look) was found only at 1176x1644 (a 960 px copy is saved): a benchmark for composition, not for cutting.
- No single clean crooked cottage. Build it from the Nineveh timber house or the Damascus row.
- No true night miniature with lit windows.
- No open high-resolution Braun and Hogenberg or Froissart found: Commons was rate-limiting, and Gallica and the Library of Congress refused automated access. The Nuremberg Chronicle covers the need.
