# landscapes

Plates for scenes 02, 03, 05, 06 and 18. Boxes are `[x0, y0, x1, y1]` in the saved file. They were cropped and looked at (sheets/landscapes_check1.jpg, check2.jpg, check3.jpg, check4.jpg). Boxes are generous: they include neighbours that still need masking.

## How to build the wide valley (02)
1. Sky: `patinir_jerome_prado` clouds, or `bles_john_baptist_cleveland` sky (7400 px wide).
2. Far blue plane: `bles_john_baptist_cleveland` city and bay, then `bening_flight_egypt` and `patinir_baptism_vienna` mountains.
3. Hills and river: `patinir_jerome_prado` left valley, `lathem_george_castle` hill, `spinola_may_music` bridge.
4. Working ground: Spinola September, April, May, July, in that order. They share one workshop, one scale and one palette, so they join best.
5. Foreground: `bening_gathering_twigs` trees and fence, `patinir_jerome_prado` lone tree, `trh_may_google` bushes.

No true continuous panorama was found. The widest usable strips are the Cleveland Bles (9000x6445) and the Rijksmuseum workshop panel (5848x2831).

Colour: panels are darker and browner than book pages. Lift levels and push blue and green before mixing them with Spinola or Bening.

## 02 The good valley: the main set

### patinir_jerome_prado (3840x2144)
`research/raw/landscapes/patinir_jerome_prado.jpg` | Landscape with Saint Jerome, Joachim Patinir, 1516-1517 | Museo del Prado | Public domain | scenes 02, 04, 18

BEST SINGLE LANDSCAPE. Bright day, white clouds, winding river, farms, cathedral, blue mountains, one perfect lone tree, and a cave rock that also suits 04. The whole left third works as the far plane; hide the hermit's hut.
- tall ivy tree: `[561, 18, 1479, 2042]`
- great rocks with cave: `[1744, 18, 3183, 1327]`
- white clouds: `[45, 0, 1901, 775]`
- river valley, far left: `[0, 775, 1193, 1312]`
- farmhouses: `[161, 1178, 525, 1300]`
- cathedral and abbey: `[3063, 474, 3466, 745]`
- far blue mountains: `[2825, 63, 3840, 514]`
- house on a crag: `[1029, 623, 1729, 1476]`
- right wood: `[2773, 1096, 3840, 1766]`
- sheep on hill: `[604, 1215, 1002, 1342]`
- winding road: `[3071, 745, 3840, 1148]`
- rag-roofed hovel: `[1625, 1155, 2549, 1960]`
- broken stump: `[2531, 1468, 2817, 1953]`

### spinola_sep_plowing (4573x6530)
`research/raw/landscapes/spinola_sep_plowing.jpg` | September Calendar Page; Plowing and Sowing; Scorpio, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 5v | CC0 | scenes 02, 06

Ploughman, white and brown horses, wheel plough, sower, hedge with gate. The plough team is a complete side-on cut-out, 2700 px wide.
- whole scene: `[1315, 4081, 4124, 5481]`
- plough team: `[1327, 4547, 4052, 5465]`
- ploughman: `[1315, 4563, 1866, 5413]`
- horses: `[3003, 4547, 4052, 5465]`
- sower: `[1858, 4324, 2217, 4883]`
- hedge, gate and tree: `[1315, 3977, 4124, 4524]`

### spinola_apr_milking (4478x6512)
`research/raw/landscapes/spinola_apr_milking.jpg` | April Calendar Page; Milking and Butter Making; Taurus, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 3 | CC0 | scenes 02, 18

Farmyard with a whole flock, cows, milkmaid, shepherd with lamb. Sheep are crisp and separable.
- sheep flock: `[909, 4715, 2133, 5450]`
- farmhouse: `[1361, 4000, 2509, 4810]`
- shepherd with lamb: `[2144, 4459, 2517, 5212]`
- black cow and milkmaid: `[250, 4798, 1022, 5453]`
- cattle group: `[1048, 4369, 1816, 4810]`

### spinola_may_music (4588x6538)
`research/raw/landscapes/spinola_may_music.jpg` | May Calendar Page; Music Making; Gemini, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 3v | CC0 | scenes 02, 18

Stone bridge, river, boat of musicians with green boughs, moated gatehouse, one perfect round tree. The river section of the scroll.
- whole scene: `[1467, 4126, 4233, 5492]`
- boat of musicians: `[1911, 4755, 4102, 5438]`
- stone bridge with riders: `[1479, 4327, 2806, 5245]`
- timber barn: `[2443, 4250, 3095, 4643]`
- gatehouse: `[3319, 4111, 3871, 4666]`
- big round tree: `[3747, 4134, 4233, 4921]`

### spinola_jul_mowing (4624x6531)
`research/raw/landscapes/spinola_jul_mowing.jpg` | July Calendar Page; Mowing; Leo, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 4v | CC0 | scenes 02, 06

Bright green flowering meadow with mowers, wattle fence and far hill. The mowers' repeated pose is useful for 06.
- whole scene: `[1385, 4114, 4194, 5460]`
- mower in red: `[2283, 4393, 3080, 5429]`
- mower in orange vest: `[3394, 4291, 4171, 5390]`
- fence, field and hay: `[2115, 4189, 3849, 4675]`

### spinola_aug_reaping (4544x6531)
`research/raw/landscapes/spinola_aug_reaping.jpg` | August Calendar Page; Reaping; Virgo, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 5 | CC0 | scenes 02, 05

Wall of standing wheat, hedge bank, loaded cart, two reapers.
- whole scene: `[404, 4131, 3197, 5483]`
- wheat wall: `[1984, 4215, 3197, 5172]`
- cart, horse and hedge: `[412, 4183, 1713, 4965]`
- reaper in red: `[1458, 4486, 2272, 5348]`

### bruegel_harvesters_met (3811x2809)
`research/raw/landscapes/bruegel_harvesters_met.jpg` | The Harvesters, Pieter Bruegel the Elder, 1565 | Metropolitan Museum of Art, 19.164 | CC0 | scenes 02, 06

Painted 1565, later than the books, but the best wheat, sheaves and big foreground tree. Keep it to layers and warm the grey sky.
- apple tree: `[1309, 14, 3010, 2270]`
- golden slope: `[1241, 1323, 2721, 2134]`
- wheat front left: `[26, 1667, 1216, 2721]`
- far bay and hills: `[31, 842, 1998, 1633]`
- cottages: `[1034, 1182, 1811, 1335]`
- sheaf: `[1777, 1896, 2092, 2347]`
- big sheaf: `[3177, 1760, 3546, 2185]`
- church in trees: `[2627, 748, 3010, 1131]`

### trh_may_google (3840x5968)
`research/raw/landscapes/trh_may_google.jpg` | Tres Riches Heures du duc de Berry, May, Limbourg brothers, c. 1411-1416 | Musee Conde, Chantilly, Ms. 65, fol. 5v | Public domain | scenes 02, 01, 06, 18

The one large Limbourg calendar scan. The forest wall with palace roofs is the benchmark for style; the zodiac half-circle and sun chariot serve 01.
- forest wall with palace: `[130, 1915, 3685, 3104]`
- palace roofs: `[1234, 1915, 3304, 2531]`
- forest tile: `[673, 2132, 1658, 3092]`
- bush left: `[180, 4950, 997, 5573]`
- flowering bush right: `[2631, 4351, 3685, 5398]`
- zodiac half-circle: `[120, 95, 3695, 1883]`
- sun chariot: `[1077, 1042, 2755, 1890]`
- two dogs: `[1815, 5099, 2593, 5585]`
- meadow: `[137, 5411, 3685, 5785]`

### patinir_flight_antwerp (3840x3145)
`research/raw/landscapes/patinir_flight_antwerp.jpg` | Landscape with the Flight into Egypt, Joachim Patinir, 1516-1517 | Royal Museum of Fine Arts Antwerp, 64 | Public domain | scenes 02, 15

Leaning rock spires, thatched village, swans, blue bay. Dark varnish: lift the levels.
- rock spires: `[226, 94, 1590, 1639]`
- village: `[2351, 1730, 3523, 2025]`
- thatched house and swans: `[3143, 2011, 3840, 2762]`
- blue mountains and bay: `[1440, 661, 3840, 1512]`
- round trees: `[969, 1712, 2395, 2581]`
- single tree: `[2599, 2020, 3179, 2980]`
- sky with clouds: `[1531, 0, 3840, 942]`
- road: `[2246, 2400, 3106, 3144]`

### patinir_baptism_ghent (3840x2331)
`research/raw/landscapes/patinir_baptism_ghent.jpg` | The Baptism of Christ, Joachim Patinir (circle), c. 1515-1525 | Museum of Fine Arts Ghent, 1923-F | Public domain | scenes 02, 09

Wide river world with rock palace, bridge town, farmhouses, dark forest edge. Dim; lift the levels. The Commons original is 12804 px wide if more is ever needed.
- rock with palace: `[1114, 304, 2501, 1223]`
- big leaning tree: `[2310, 0, 3428, 1590]`
- river town and bridge: `[553, 873, 1613, 1161]`
- farmhouses: `[293, 1278, 1005, 1457]`
- forest edge: `[2735, 195, 3840, 1582]`
- storm sky: `[0, 0, 2338, 522]`
- boatyard: `[2138, 1150, 2641, 1332]`
- green fields: `[0, 506, 1301, 1200]`

### patinir_baptism_vienna (3840x2979)
`research/raw/landscapes/patinir_baptism_vienna.jpg` | The Baptism of Christ, Joachim Patinir, c. 1521-1524 | Kunsthistorisches Museum, Vienna | Public domain | scenes 02, 04

Deep blue distances on both sides, rock massif with a cave door, castle on a rock, long river.
- bare tree: `[110, 0, 924, 2820]`
- rock massif with cave: `[1800, 44, 2916, 1390]`
- castle on rock: `[2876, 804, 3364, 1550]`
- far blue left: `[600, 424, 2210, 1010]`
- far blue right: `[2880, 400, 3840, 970]`
- river, right: `[2960, 1180, 3840, 2420]`
- dark reeds and bushes: `[2830, 2110, 3840, 2978]`
- angler: `[3510, 1444, 3700, 1600]`

### patinir_catherine_vienna (1920x1169)
`research/raw/landscapes/patinir_catherine_vienna.jpg` | Martyrdom of Saint Catherine, Joachim Patinir, before 1515 | Kunsthistorisches Museum, Vienna | Public domain | scenes 02, 14

Harbour city, round castle, dry foreground rocks. Saved at 1920 px, so far plane only.
- sea city: `[0, 130, 1330, 560]`
- round castle: `[495, 490, 830, 690]`
- farmhouses: `[25, 600, 510, 770]`
- blue needles: `[240, 0, 520, 260]`
- foreground rocks: `[220, 780, 1640, 1169]`

### bening_august_wheat (1920x1291)
`research/raw/landscapes/bening_august_wheat.jpg` | August: Mowing Wheat, Binding Sheaves, Simon Bening, about 1515 | Da Costa Hours, Morgan Library, M.399 | Public domain | scenes 02

Da Costa Hours. Lovely spring-green trees and golden mound, but the miniature is only 665 px wide: benchmark and small layers.
- miniature inside frame: `[140, 110, 805, 1045]`
- round trees: `[578, 248, 805, 432]`
- left tree: `[142, 168, 332, 655]`
- wheat mound: `[405, 548, 805, 925]`
- far hills and fields: `[142, 300, 805, 562]`
- reaper in red: `[292, 632, 588, 968]`
- reaper from behind: `[602, 692, 800, 992]`

### trh_august_etampes (1280x2079)
`research/raw/landscapes/trh_august_etampes.jpg` | Tres Riches Heures du duc de Berry, August, Limbourg brothers, c. 1411-1416 | Musee Conde, Chantilly, Ms. 65, fol. 8v | Public domain | scenes 02, 06

Castle on a hill, harvest and swimmers. Small: benchmark and far plane.
- castle on hill: `[290, 560, 850, 990]`
- harvest hill: `[230, 800, 1260, 1180]`
- river with swimmers: `[230, 1060, 1260, 1360]`
- zodiac half-circle: `[30, 20, 1255, 645]`

### lathem_george_castle (4767x7000)
`research/raw/landscapes/lathem_george_castle.jpg` | Saint George and the Dragon, Lieven van Lathem, 1469 | J. Paul Getty Museum, Ms. 37, fol. 67v | CC0 | scenes 02, 18

Fairy-tale castle on a bright green hill, blue town beyond. Very saturated, pure book colour.
- castle: `[1795, 668, 3023, 1604]`
- green hill with rock: `[1686, 1336, 3405, 2705]`
- blue town and river: `[3277, 1114, 4137, 2832]`
- three trees: `[2927, 732, 3373, 1387]`

### lathem_christopher_river (4772x7000)
`research/raw/landscapes/lathem_christopher_river.jpg` | Saint Christopher, Lieven van Lathem, 1469 | J. Paul Getty Museum, Ms. 37, fol. 26 | CC0 | scenes 02, 15

Blue river valley between two cliffs, castle left, trees and chapel right: a ready-made proscenium.
- blue river distance: `[1152, 1133, 2425, 2215]`
- left cliff castle: `[675, 636, 1394, 1986]`
- right cliff with trees and house: `[2075, 496, 3169, 3678]`
- town wall: `[675, 1846, 2361, 2418]`
- water: `[643, 3742, 3150, 4213]`

### lathem_martin_castle (4774x7000)
`research/raw/landscapes/lathem_martin_castle.jpg` | Saint Martin Dividing his Cloak, Lieven van Lathem, 1469 | J. Paul Getty Museum, Ms. 37, fol. 34v | CC0 | scenes 02, 05

Castle gate with portcullis, river bend, blue towers. The page border also holds grapes, a ram and a bagpiper.
- castle gate and towers: `[1578, 286, 3023, 2514]`
- blue distance with castles: `[2864, 942, 4009, 2227]`
- river bend: `[2991, 1814, 4009, 3023]`

### lathem_patmos (4770x7000)
`research/raw/landscapes/lathem_patmos.jpg` | Saint John on Patmos, Lieven van Lathem, 1469 | J. Paul Getty Museum, Ms. 37, fol. 18 | CC0 | scenes 02, 17

Round grassy island in water, rock stacks, far city, clump of trees. There is a snail at the top left of the page border.
- island: `[776, 3042, 3195, 4149]`
- rock stacks: `[1718, 1133, 2660, 2705]`
- right rock: `[2686, 891, 3195, 2940]`
- trees: `[700, 1814, 1222, 2622]`
- far city: `[700, 904, 1731, 1769]`
- cloud: `[1158, 573, 2196, 942]`

### bourdichon_shepherds (3959x5548)
`research/raw/landscapes/bourdichon_shepherds.jpg` | The Annunciation to the Shepherds, Jean Bourdichon, about 1480-1485 | J. Paul Getty Museum, Ms. 48, fol. 54v | CC0 | scenes 02

Layered blue-green hills with gold dots; use as the soft mid-distance band.
- blue hills band: `[636, 1538, 3506, 2381]`
- sheep flock: `[1614, 2900, 3238, 4161]`
- dotted bush: `[2724, 2497, 3455, 3279]`

### bening_flight_egypt (4557x7000)
`research/raw/landscapes/bening_flight_egypt.jpg` | The Flight into Egypt, Simon Bening, about 1525-1530 | J. Paul Getty Museum, Ms. Ludwig IX 19, fol. 47v | CC0 | scenes 02

White cliff and pale blue mountains, town in trees, tiny wheat field. The best manuscript blue mountains.
- blue mountains: `[2183, 1387, 3551, 2800]`
- white cliff: `[528, 1133, 2259, 2622]`
- town in trees: `[783, 2323, 1833, 3023]`
- tall thin tree: `[509, 585, 2151, 3831]`
- wheat field with reaper: `[846, 3277, 1578, 3895]`
- sky: `[2119, 605, 3837, 1400]`

### bening_baptism (4418x7000)
`research/raw/landscapes/bening_baptism.jpg` | The Baptism of Christ, Simon Bening, about 1525-1530 | J. Paul Getty Museum, Ms. Ludwig IX 19, fol. 58v | CC0 | scenes 02

Blue mountains, rock with a big leafy tree, slender tree, bright green flower mound.
- blue mountains: `[1858, 1896, 3322, 2991]`
- leafy tree and rock: `[713, 1222, 2049, 3131]`
- slender tree: `[3048, 1731, 4041, 4811]`
- green mound: `[439, 5460, 3545, 6288]`
- right-hand grove: `[2940, 2533, 4041, 3978]`
- sky with clouds: `[745, 796, 3672, 1368]`

### bles_john_baptist_cleveland (9000x6445)
`research/raw/landscapes/bles_john_baptist_cleveland.jpg` | Landscape with Saint John the Baptist, Herri met de Bles, c. 1540 | Cleveland Museum of Art, 1967.20 | CC0 | scenes 02, 08

9000 px wide. Blue-green harbour city, crags, ships, water mill, streaked sky. The best very wide far plane.
- sky: `[1627, 0, 8999, 1063]`
- blue city, bay and mountains: `[1984, 1052, 8999, 3412]`
- crags: `[0, 0, 2222, 1905]`
- dark wood: `[0, 1647, 4127, 4325]`
- white tower: `[1198, 1936, 1976, 2758]`
- island fort: `[5178, 2440, 6567, 3313]`
- galleon: `[7460, 1976, 8460, 3393]`
- rowing boat: `[4452, 3690, 5337, 3988]`
- water mill: `[7797, 3849, 8999, 4484]`

### patinir_penitence_jerome_met (3811x2818)
`research/raw/landscapes/patinir_penitence_jerome_met.jpg` | The Penitence of Saint Jerome (triptych), Joachim Patinir, ca. 1515 | Metropolitan Museum of Art, 36.14a-c | CC0 | scenes 02, 07

Triptych. Right wing gives a calm bay, left wing a rocky river, centre gives church and fields, plus a red sunset sky for 07.
- crag mountains: `[1075, 520, 1928, 1041]`
- far fields and lake: `[1894, 657, 2750, 1160]`
- church: `[1527, 938, 1970, 1194]`
- tall tree: `[1075, 768, 1425, 2525]`
- river and rocks (left wing): `[154, 623, 891, 1177]`
- bay and city (right wing): `[2926, 674, 3671, 1203]`
- sunset sky: `[1228, 102, 2559, 717]`
- round trees: `[145, 1092, 589, 1501]`

### patinir_circle_wide_rijks (5848x2831)
`research/raw/landscapes/patinir_circle_wide_rijks.jpg` | Landscape with the Temptation of Saint Anthony Abbot, Workshop of Joachim Patinir, 16th century | Rijksmuseum, SK-A-3336 | CC0 | scenes 02, 03

Wide 2:1 landscape almost without figures: sky, chapel, crags, pool. Dusky; bridges 02 into 03.
- sky: `[0, 0, 4261, 870]`
- far blue hills: `[0, 636, 2700, 1455]`
- chapel: `[2550, 1320, 3556, 1935]`
- crags: `[3181, 144, 5848, 1530]`
- big round tree: `[1644, 804, 2454, 1950]`
- gate and meadow: `[870, 1710, 1695, 2205]`
- foreground rock: `[2175, 1935, 3427, 2831]`
- pool: `[3391, 2004, 4636, 2805]`

## 03 The dark wood

### david_forest_left (2104x6217)
`research/raw/landscapes/david_forest_left.jpg` | View in a Forest, outer left wing of a triptych, Gerard David, c. 1505 - c. 1515 | Rijksmuseum, SK-A-3134 | CC0 | scenes 03, 04

BEST FOR 03. Six-thousand-pixel-tall wood with ivy trunks and a lonely house. Use as the left curtain.
- light leaf bough: `[736, 1339, 2095, 3922]`
- ivy trunks: `[29, 2172, 808, 4972]`
- house in wood: `[229, 3427, 1895, 5092]`
- canopy: `[29, 0, 1931, 2438]`

### david_forest_right (2027x6187)
`research/raw/landscapes/david_forest_right.jpg` | View in a Forest, outer right wing of a triptych, Gerard David, c. 1505 - c. 1515 | Rijksmuseum, SK-A-3135 | CC0 | scenes 03

The matching right curtain: whole beech, colonnade of trunks, black pool. Nothing needs inventing.
- whole beech: `[300, 0, 2027, 4708]`
- trunk colonnade: `[36, 3867, 1898, 5380]`
- dark pool: `[360, 5392, 1585, 6149]`
- roots and grass: `[1153, 4972, 2027, 6005]`

### spinola_woods_baptist (4325x6514)
`research/raw/landscapes/spinola_woods_baptist.jpg` | Saint John the Baptist Preaching and Christ with the Apostles, Master of James IV of Scotland (workshop circle), about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 276v | CC0 | scenes 03, 02

Tall green wood and an avenue with a pale sky. The first, lighter trees at the edge of the wood.
- tree crown mass: `[1007, 462, 3245, 1777]`
- left trunk: `[610, 426, 1214, 3553]`
- far avenue: `[3287, 1451, 3991, 2872]`
- sky: `[3227, 486, 3980, 1480]`

### phebus_thicket (4482x6502)
`research/raw/landscapes/phebus_thicket.jpg` | A Hunter and a Dog Tracking in a Copse (Livre de la chasse), Unknown, French (Brittany), about 1430-1440 | J. Paul Getty Museum, Ms. 27, fol. 57 | CC0 | scenes 03

Flat dark undergrowth pattern: tile it as ground cover.
- panel: `[668, 993, 3694, 3535]`
- thicket tile: `[2169, 1892, 3694, 3499]`

### bourdichon_night_shepherds (4299x5977)
`research/raw/landscapes/bourdichon_night_shepherds.jpg` | The Annunciation to the Shepherds, Jean Bourdichon, about 1480-1485 | J. Paul Getty Museum, Ms. 6, fol. 55 | CC0 | scenes 03, 09

Night blue hill with castle; colour key for the drained palette.
- night castle hill: `[1712, 897, 2592, 1820]`
- night distance: `[804, 1168, 1848, 1820]`

### antwerp_rest_flight_met (4000x3313)
`research/raw/landscapes/antwerp_rest_flight_met.jpg` | The Rest on the Flight into Egypt, Netherlandish (Antwerp) Painter, ca. 1530 | Metropolitan Museum of Art, 29.100.599 | CC0 | scenes 03, 04

Dark tree curtain, mill castle in water, castle hill, small bridge. Dusk mood.
- castle hill: `[1300, 168, 3140, 1020]`
- blue bay: `[3112, 632, 3920, 1340]`
- mill castle in water: `[952, 712, 2128, 2180]`
- little bridge: `[2580, 1740, 3060, 2140]`
- dark tree curtain: `[80, 56, 1568, 2100]`
- farm: `[2168, 1392, 2620, 1680]`
- fountain: `[80, 1512, 768, 2900]`

## 05 Miracles: the village

### bening_gathering_twigs (4872x2872)
`research/raw/landscapes/bening_gathering_twigs.jpg` | Gathering Twigs, Simon Bening, about 1550 | J. Paul Getty Museum, Ms. 50, verso | CC0 | scenes 02, 05, 06, 18

THE CROOKED HOUSE: thatched, half-timbered, leaning, with a woman at the door. Also bare tree, autumn tree, wattle fence, two workers.
- full scene inside frame: `[290, 275, 4573, 2668]`
- bare tree: `[290, 271, 1979, 1946]`
- autumn tree: `[1986, 275, 3392, 2617]`
- crooked cottage: `[3301, 862, 4573, 1979]`
- far farm: `[1907, 1413, 2759, 1766]`
- far hills and bay: `[290, 852, 3020, 1491]`
- woodcutter: `[1437, 1481, 1959, 2604]`
- binder: `[2594, 1680, 3156, 2497]`
- tree stump: `[474, 2033, 712, 2308]`
- wattle fence: `[1646, 2401, 3194, 2656]`

### bening_villagers_church (6184x3630)
`research/raw/landscapes/bening_villagers_church.jpg` | Villagers on Their Way to Church, Simon Bening, about 1550 | J. Paul Getty Museum, Ms. 50, recto | CC0 | scenes 05, 02, 18

Village church, cottage, bare trees and about sixteen foreground villagers, up to 900 px tall.
- full scene inside frame: `[442, 429, 5804, 3342]`
- left tree: `[442, 331, 1595, 3043]`
- central bare tree: `[2459, 344, 4417, 2748]`
- church: `[3509, 314, 5551, 2540]`
- cottage: `[1747, 1804, 2675, 2164]`
- copse: `[1374, 1399, 2270, 1988]`
- far blue hills and wood: `[442, 1178, 2945, 2037]`
- procession of five: `[1296, 2277, 2866, 3283]`
- right-hand group: `[3485, 2601, 4736, 3288]`

### spinola_nov_threshing (4607x6496)
`research/raw/landscapes/spinola_nov_threshing.jpg` | November Calendar Page; Threshing and Pig Feeding; Sagittarius, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 6v | CC0 | scenes 05, 02, 18

Village yard with cottage, barns, dovecote with doves, brick oven or boiler and pigs.
- village yard: `[1355, 4059, 4138, 5517]`
- left cottage: `[1355, 4059, 2180, 5082]`
- long barns: `[2465, 4003, 3543, 4804]`
- dovecote and oven: `[3329, 4019, 4035, 5430]`
- pigs: `[3036, 5034, 3607, 5478]`

### spinola_jun_sheep (4574x6491)
`research/raw/landscapes/spinola_jun_sheep.jpg` | June Calendar Page; Sheepshearing; Cancer, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 4 | CC0 | scenes 05, 06

Three clean separate houses in a row, a well and a duck pond: ideal for snapping into a grid in 06.
- thatched barn: `[349, 4087, 1439, 5038]`
- open barn: `[1304, 4135, 2192, 4920]`
- brick house and well: `[2287, 4040, 3135, 4864]`
- duck pond corner: `[1962, 4852, 3143, 5435]`

### spinola_mar_gardening (4575x6531)
`research/raw/landscapes/spinola_mar_gardening.jpg` | March Calendar Page; Gardening; Aries, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 2v | CC0 | scenes 05, 06

Rose arbour, picket fence, castle in water. Garden beds already ruled in squares.
- arbour: `[1304, 4104, 2454, 5141]`
- castle on water: `[2825, 4096, 4137, 4654]`

### spinola_feb_vineyard (4504x6379)
`research/raw/landscapes/spinola_feb_vineyard.jpg` | February Calendar Page; Working in a Vineyard; Pisces, Workshop of the Master of the First Prayer Book of Maximilian, about 1510-1520 | J. Paul Getty Museum, Ms. Ludwig IX 18, fol. 2 | CC0 | scenes 02, 05

Dovecote on a post with ladder, big grey rock.
- dovecote on post: `[1917, 3638, 2363, 4880]`
- rock: `[2457, 3663, 3199, 4555]`

## 06 Order

### phebus_forest_rows (3072x4551)
`research/raw/landscapes/phebus_forest_rows.jpg` | A Hunter and a Dog Tracking in a Forest (Livre de la chasse), Unknown, French (Brittany), about 1430-1440 | J. Paul Getty Museum, Ms. 27, fol. 58 | CC0 | scenes 06, 03

Trees standing in flat rows, already absurdly tidy. The answer to 'trees jump into rows'.
- panel: `[405, 381, 2557, 2044]`
- tree row top: `[405, 422, 1262, 1084]`
- tree row right: `[1539, 703, 2532, 1332]`
- tree row left: `[414, 1067, 1274, 1580]`
- shrubs: `[439, 1754, 1200, 2044]`

### phebus_field_forest (3072x4551)
`research/raw/landscapes/phebus_field_forest.jpg` | A Hunter and a Dog Tracking between a Field and a Forest (Livre de la chasse), Unknown, French (Brittany), about 1430-1440 | J. Paul Getty Museum, Ms. 27, fol. 56v | CC0 | scenes 06

A straight rank of identical trees over two rectangular wheat blocks. Repeat across the frame.
- panel: `[629, 1675, 2755, 3094]`
- tree row: `[633, 1688, 2747, 2226]`
- wheat block left: `[645, 2300, 1638, 2929]`
- wheat block right: `[2093, 2466, 2759, 3078]`

### trh_march_lusignan (1280x1824)
`research/raw/landscapes/trh_march_lusignan.jpg` | Tres Riches Heures du duc de Berry, March, Limbourg brothers and later hand, c. 1411-1440s | Musee Conde, Chantilly, Ms. 65, fol. 3v | Public domain | scenes 06, 02

White paths divide the fields into quarters below a castle; ploughman. Small scan: benchmark and far plane only.
- castle: `[300, 505, 1100, 775]`
- fields cut by white paths: `[262, 690, 1118, 1160]`
- ox plough and ploughman: `[375, 1130, 1045, 1402]`
- zodiac half-circle: `[262, 68, 1125, 506]`

### trh_june_paris (1280x1824)
`research/raw/landscapes/trh_june_paris.jpg` | Tres Riches Heures du duc de Berry, June, Limbourg brothers and later hand, c. 1411-1440s | Musee Conde, Chantilly, Ms. 65, fol. 6v | Public domain | scenes 02, 06

Row of willows, mown strips, palace wall. Small scan.
- palace and chapel: `[226, 480, 1088, 930]`
- raker, left: `[228, 1075, 410, 1458]`
- raker in blue: `[455, 1048, 805, 1446]`
- three mowers: `[738, 905, 1065, 1135]`
- willow row and haycocks: `[228, 880, 1000, 1250]`

### trh_july_poitiers (1280x1824)
`research/raw/landscapes/trh_july_poitiers.jpg` | Tres Riches Heures du duc de Berry, July, Limbourg brothers and later hand, c. 1411-1440s | Musee Conde, Chantilly, Ms. 65, fol. 7v | Public domain | scenes 02

White castle in water, golden hill, wheat field with reapers, shearers and sheep. Small scan.
- triangular castle: `[262, 505, 1055, 985]`
- golden hill: `[770, 480, 1085, 770]`
- wheat field and reapers: `[240, 900, 880, 1250]`
- shearers and flock: `[480, 1060, 1082, 1450]`

### trh_december_vincennes (1280x1824)
`research/raw/landscapes/trh_december_vincennes.jpg` | Tres Riches Heures du duc de Berry, December, Limbourg brothers and later hand, c. 1411-1440s | Musee Conde, Chantilly, Ms. 65, fol. 12v | Public domain | scenes 03

Brown forest wall under white towers. Small scan.
- forest wall: `[290, 705, 1130, 1200]`
- white towers: `[318, 535, 1126, 726]`

## 18 Making room, and circle motifs

### bles_paradise_round (5743x5667)
`research/raw/landscapes/bles_paradise_round.jpg` | Paradise (round world landscape), Herri met de Bles, c. 1541 - c. 1550 | Rijksmuseum, SK-A-780 | CC0 | scenes 18, 09, 04

The whole world inside a circle, ringed by sky, stars and sea. A gift for the circle motif: match cut to sun, eye or rift.
- round world: `[1552, 1457, 4287, 4275]`
- mountains: `[1665, 1501, 4192, 2691]`
- fountain tower: `[2839, 2572, 3166, 3374]`
- whole painted disc: `[936, 922, 4822, 4792]`

### bles_temptation_anthony_met (3911x2530)
`research/raw/landscapes/bles_temptation_anthony_met.jpg` | The Temptation of Saint Anthony, Herri met de Bles, ca. 1550-60 | Metropolitan Museum of Art | CC0 | scenes 10, 08

Bonus, outside this subject: burning city, a mouth-cave and organic towers.

## Rejected or not reached
- Hennessy Hours on Commons (GD001224): a black-and-white glass slide. The colour scans there are three pages at about 2000x3000 (March, June, December), not fetched.
- Tres Riches Heures April, September and October: on Commons at 1684x2400 in the same series as March, June, July and December, not fetched (download limits).
- Exhibition photos of the Tres Riches Heures (June 2025): shot at an angle behind glass.
- Flemish Calendar, Munich Clm 23638: no usable open scan found; one aggregator marks it in copyright.
- Gallica refused automated access, so the Rustican (Arsenal Ms. 5064) was only seen on Commons at about 2400x3300 (category "Rustican de Crescenzi - Bibliotheque de l'Arsenal Ms5064"), not fetched.
- `claesz_book_skull` sits in this folder and log but was filed here by someone else; it belongs with the book props.
- Livre du coeur d'amour epris: thirteen folios on Commons at about 2100x2800 (category "Livre du coeur d'amour epris - ONB - Cod.Vid.2597"), not fetched. Worth a second pass for 03 and dawn light.
- Wikimedia limited downloads, so Commons images came at its standard sizes (3840, 1920 or 1280 px wide). The source log gives each original size.
