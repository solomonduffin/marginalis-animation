# PEOPLE: unnamed figures for scenes 02, 05, 06, 07, 08

80 images, all `--use film`. Files are in `research/raw/people/`, sources and licences in `research/sources/people.jsonl`.
Boxes are `[x0,y0,x1,y1]` in pixels of the saved file. Every box was cropped and looked at. They have a small margin; neighbours often reach into the corner of a box, so mask by hand.
Grade A = cut from this first. B = use as a block, an extra, or reference.

## Read this first
- **Four families that already match each other.** Weltchronik (Regensburg, about 1400, strong black outline, flat blue and red grounds): workers and worshippers. Cleres femmes (France, painted about 1515-1520, gold hatching): painter, sower, courtiers. Codex Manesse (Zurich, about 1300-1340, bare vellum ground): poets, dancers, climbers; the easiest to cut out. Spinola Hours (about 1510-1520): field work for the scroll shot in 02.
- **Do not mix families inside one group of figures.** The head size and line weight differ. One family per plane or per place reads as intended.
- **Best jointed puppets:** `manesse_leaping_man`, `manesse_dancing_couple`, `weltchronik_two_walkers` (yellow coat), `barlaam_shirt` (young man), `barlaam_coronation` (squires), `cleres_ceres_fields` (sower), `cleres_irene_painter`, `weltchronik_slavery` (overseer, porter), `weltchronik_soldiers`.
- **Scale.** Weltchronik and Cleres figures are 1000 to 2300 px tall, Manesse 1100 to 1700, Barlaam 2800 to 4300, Spinola 550 to 1260. Keep Spinola people under about 60 percent of a 1080 frame height, or they go soft.

## The painter (02, 06; also 11, where a demon sits for its portrait)

### cleres_irene_painter (A) scenes 02, 06, 11
`research/raw/people/cleres_irene_painter.jpg` 2560x2460. THE painter. Standing in profile, brush arm fully away from the body, easel separate. Replace the picture on the panel with the river (02) or the Fool (06).  
Irene Painting the Portrait of a Girl; Leontion, the Philosopher, Orating (Ms. 129 (2024.156), fol. 46v). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- painter standing, brush arm out: `[480,180,1570,2300]` (1090x2120)
- easel with picture: `[1200,150,2280,2350]` (1080x2200)
- table with paint pots: `[100,1150,810,2310]` (710x1160)

### cleres_tamaris_painter (A) scenes 02, 06, 11
`research/raw/people/cleres_tamaris_painter.jpg` 2660x2786. Same workshop, seated version. Brush hand and cup hand both clear of the body.  
Tamaris Painting a Portrait of the Goddess Diana (Ms. 129 (2024.156), fol. 43v). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- painter seated, brush raised: `[1130,390,2010,2370]` (880x1980)
- easel with panel: `[480,360,1400,2490]` (920x2130)
- green paint cup and hand: `[1240,1330,1610,1560]` (370x230)
- table with grinding stone: `[220,1080,830,2060]` (610x980)

### cleres_marcia_studio (B) scenes 06
`research/raw/people/cleres_marcia_studio.jpg` 2560x2420. Frontal painter behind a desk. Half figure only; good carved desk.  
Marcia in Her Studio (Ms. 129 (2024.156), fol. 50v). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- painter at her desk: `[930,240,1720,1080]` (790x840)
- carved desk: `[400,780,2200,2130]` (1800x1350)

## The poet (02) and readers

### weltchronik_two_walkers (A) scenes 02, 06
`research/raw/people/weltchronik_two_walkers.jpg` 3080x1905. The poet drifting: walker in the yellow coat, whole body in profile, both arms forward, legs striding on plain blue. Second walker faces the other way. Two flocks of sheep.  
The Parting of Abraham and Lot (Ms. 33 (88.MP.70), fol. 26v). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- walker in yellow coat, arms forward: `[1480,265,2220,1670]` (740x1405)
- walker in pink robe: `[775,250,1440,1625]` (665x1375)
- flock left: `[60,850,900,1620]` (840x770)
- flock right: `[2010,800,2980,1620]` (970x820)

### manesse_poet_on_hill (A) scenes 02
`research/raw/people/manesse_poet_on_hill.jpg` 2376x3566. Walther von der Vogelweide on a hill of flowers. The most famous poet pose there is. Vellum ground, easy key.  
Codex Manesse (Cod. Pal. germ. 848), fol. 124r, Walther von der Vogelweide: poet on a flowering hill. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- poet, legs crossed: `[700,1065,1280,2330]` (580x1265)
- poet with flowering hill: `[400,1065,1800,2650]` (1400x1585)

### manesse_poet_among_birds_flowers (A) scenes 02
`research/raw/people/manesse_poet_among_birds_flowers.jpg` 2254x3591. Dreaming poet in a rain of flowers and birds.  
Codex Manesse (Cod. Pal. germ. 848), fol. 030r, Heinrich von Veldeke: poet seated among flowers and birds. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- poet seated, head on hand: `[330,1190,1230,2590]` (900x1400)

### manesse_poet_roses (B) scenes 02
`research/raw/people/manesse_poet_roses.jpg` 2337x3582. Poet under a rose arbour. The scrolling roses are good loose pieces.  
Codex Manesse (Cod. Pal. germ. 848), fol. 020r, Rudolf von Neuenburg: poet under roses. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- poet among roses: `[555,1070,1500,2640]` (945x1570)

### weltchronik_astronomer (A) scenes 02, 08, 09
`research/raw/people/weltchronik_astronomer.jpg` 1619x1739. Man with a book, hand to brow, looking up at the stars. Use for the one citizen who looks up (08).  
Jonicus, the First Astronomer (Ms. 33 (88.MP.70), fol. 12). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- sky-gazer with book: `[45,310,1060,1710]` (1015x1400)

### cleres_flora_garden (A) scenes 02
`research/raw/people/cleres_flora_garden.jpg` 2400x2460. Lady in a flower garden, arms open; lilies and trellis fence.  
Flora, the Courtesan and Goddess of Flowers, Sitting in a Garden (Ms. 129 (2024.156), fol. 49). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- seated lady, arms open, flowers: `[570,600,1610,2200]` (1040x1600)
- lilies: `[490,870,740,1190]` (250x320)
- trellis fence: `[170,560,2200,960]` (2030x400)

### cleres_proba_writing (B) scenes 02
`research/raw/people/cleres_proba_writing.jpg` 2410x2480. Poet at a lectern, with a little dog.  
Proba, the Poetess and Wife of Adelphus, Writing (Ms. 129 (2024.156), fol. 72). Master of François de Rohan; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- poet writing: `[1160,215,2200,2130]` (1040x1915)
- desk and lectern: `[420,180,1560,2110]` (1140x1930)

## Field work (02, 06)

### cleres_ceres_fields (A) scenes 02, 05, 06
`research/raw/people/cleres_ceres_fields.jpg` 2350x2400. The best sower: whole body, big hat, striding over furrows. Also a crowned lady with one arm held out, seed sack, farmhouses.  
Ceres Being Honored as the Goddess of the Harvest (Ms. 129 (2024.156), fol. 6). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- sower striding: `[160,500,900,1910]` (740x1410)
- crowned lady, open arm: `[1190,375,2050,2285]` (860x1910)
- sack of seed: `[890,1795,1425,2180]` (535x385)
- farmhouses: `[160,370,1330,1010]` (1170x640)

### spinola_plough_sow (A) scenes 02, 06
`research/raw/people/spinola_plough_sow.jpg` 2950x1620. Ploughman, wheeled plough and two horses in side view, plus a second sower. One ready-made row for the scroll shot.  
September Calendar Page; Plowing and Sowing; Scorpio (Ms. Ludwig IX 18 (83.ML.114), fol. 5v). Master of James IV of Scotland, about 1510–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- ploughman: `[100,630,530,1465]` (430x835)
- wheeled plough: `[390,840,1850,1430]` (1460x590)
- two horses: `[1750,600,2780,1535]` (1030x935)
- sower with apron: `[595,385,965,935]` (370x550)

### spinola_reaping (A) scenes 02, 06
`research/raw/people/spinola_reaping.jpg` 2960x1480. Red reaper, hook arm raised away from the body; second reaper from behind.  
August Calendar Page; Reaping; Virgo (Ms. Ludwig IX 18 (83.ML.114), fol. 5). Master of James IV of Scotland, about 1510–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- reaper in red, hook raised: `[1125,380,1945,1245]` (820x865)
- reaper, back view: `[2130,535,2860,1290]` (730x755)

### spinola_mowing (A) scenes 02, 06
`research/raw/people/spinola_mowing.jpg` 2980x1440. Red mower swinging a scythe; mower from behind; milk woman with a basket on her head.  
July Calendar Page; Mowing; Leo (Ms. Ludwig IX 18 (83.ML.114), fol. 4v). Master of James IV of Scotland, about 1510–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- mower in red with scythe: `[985,275,1775,1310]` (790x1035)
- mower, back view: `[2100,200,2880,1265]` (780x1065)
- woman, basket on head: `[955,50,1170,545]` (215x495)

### spinola_gardening (A) scenes 02, 06
`research/raw/people/spinola_gardening.jpg` 2940x1520. Man with spade, man hoeing, gentleman, seated lady.  
March Calendar Page; Gardening; Aries (Ms. Ludwig IX 18 (83.ML.114), fol. 2v). Master of James IV of Scotland, about 1510–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- digger with spade: `[330,265,800,1365]` (470x1100)
- man hoeing: `[1860,590,2375,1400]` (515x810)
- gentleman: `[1050,130,1430,905]` (380x775)
- seated lady: `[1390,270,1890,920]` (500x650)

### spinola_shearing (A) scenes 02, 05
`research/raw/people/spinola_shearing.jpg` 2960x1520. Two shearers with sheep and three very good houses.  
June Calendar Page; Sheepshearing; Cancer (Ms. Ludwig IX 18 (83.ML.114), fol. 4). Master of James IV of Scotland, about 1510–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- shearer in red with sheep: `[430,680,1030,1330]` (600x650)
- shearer in green with sheep: `[975,620,1500,1175]` (525x555)
- thatched cottage: `[50,50,1100,900]` (1050x850)
- timber farmhouse: `[2020,20,2860,920]` (840x900)

### sower_getty22 (B) scenes 02, 06
`research/raw/people/sower_getty22.jpg` 870x1700. Rohan Master sower against blue and stars. About 900 px tall; back heel is cut by the frame.  
A Man Sowing (Ms. 22 (86.ML.571), fol. 9v). Rohan Master, about 1415–1420. J. Paul Getty Museum. CC0 (Getty Open Content).

- sower striding: `[105,620,625,1525]` (520x905)

### manesse_reaper_wheat (A) scenes 02, 05, 06
`research/raw/people/manesse_reaper_wheat.jpg` 2401x3572. Reaper with sickle in a wheat stand, and a falconer with a tall green hat, pointing.  
Codex Manesse (Cod. Pal. germ. 848), fol. 394r, Kunz von Rosenheim: falconer and reaper with sickle in wheat. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- reaper with sickle: `[1195,1500,1750,2610]` (555x1110)
- man in green hat with bird: `[405,1190,1130,2310]` (725x1120)

### weltchronik_adam_working (B) scenes 05
`research/raw/people/weltchronik_adam_working.jpg` 3240x1800. Two kneelers holding up a lamb and a wheatsheaf. Offerings to the Fool.  
Adam and Eve Working; The Sacrifice of Cain and Abel (Ms. 33 (88.MP.70), fol. 6). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- kneeler offering a lamb: `[1715,410,2390,1520]` (675x1110)
- kneeler offering a wheatsheaf: `[2470,345,3115,1540]` (645x1195)

## Shepherds (02, 05)

### shepherds_trubert_two (A) scenes 02, 05
`research/raw/people/shepherds_trubert_two.jpg` 3959x5548. Two enormous shepherds, whole body, looking up, hands raised. 2350 to 2430 px tall. Good first witnesses of the miracle.  
The Annunciation to the Shepherds (Ms. 48 (93.ML.6), fol. 54v). Georges Trubert, about 1480–1490. J. Paul Getty Museum. CC0 (Getty Open Content).

- shepherd in cloak: `[630,1940,1820,4370]` (1190x2430)
- shepherd in red, hand raised: `[1540,2090,2840,4440]` (1300x2350)
- dog (cut by the frame): `[3100,3790,3510,4430]` (410x640)
- sheep: `[1700,3050,3200,4180]` (1500x1130)

### shepherds_getty10 (A) scenes 02, 05
`research/raw/people/shepherds_getty10.jpg` 3857x6074. Shepherd with one arm up, kneeling shepherd, shepherdess holding a lamb, neat group of sheep.  
The Annunciation to the Shepherds (Ms. 10 (85.ML.80), fol. 67). Master of Guillaume Lambert, 1478. J. Paul Getty Museum. CC0 (Getty Open Content).

- shepherd standing, arm up: `[260,1810,1190,4220]` (930x2410)
- shepherd kneeling: `[380,2890,2070,4920]` (1690x2030)
- shepherdess with lamb: `[2040,2380,3070,4150]` (1030x1770)
- three sheep: `[1860,4170,3000,4910]` (1140x740)

### weltchronik_women_shepherds (B) scenes 02, 05
`research/raw/people/weltchronik_women_shepherds.jpg` 3462x2350. Seven women pointing (one crowd piece), two shepherds, many sheep. The people are cut at the waist by the sheep.  
Moses Driving Away the Shepherds at the Well in Midian (Ms. 33 (88.MP.70), fol. 68v). Unknown, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- seven women: `[50,400,1410,1560]` (1360x1160)
- shepherd in tall hat with pole: `[2300,100,3190,1180]` (890x1080)
- shepherd in yellow: `[1960,270,2640,1300]` (680x1030)
- sheep left: `[60,1380,1180,2150]` (1120x770)
- sheep right: `[2090,1090,3300,2230]` (1210x1140)

### shepherds_night_getty60 (B) scenes 05, 08, 09
`research/raw/people/shepherds_night_getty60.jpg` 3771x5359. Night: two men on their knees shielding their eyes, and a howling dog. Dark ground, hard key, wonderful mood reference.  
The Annunciation to the Shepherds (Ms. 60 (95.ML.53), recto). Master of the Houghton Miniatures, late 1470s–about 1480. J. Paul Getty Museum. CC0 (Getty Open Content).

- kneeler in yellow, arm up: `[120,2870,1350,5130]` (1230x2260)
- kneeler in blue, arm up: `[1430,2700,2410,5060]` (980x2360)
- howling dog: `[2110,4310,2820,5190]` (710x880)

## Miller, bread (05)

### weltchronik_miller (A) scenes 02, 05
`research/raw/people/weltchronik_miller.jpg` 2050x2069. Miller cranking the mill, helper with winnowing tray, mill, basket of grain. Rotate crank and forearm.  
Samson Working in the Corn Mill (Ms. 33 (88.MP.70), fol. 146v). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- miller turning the crank: `[530,150,1340,1990]` (810x1840)
- helper with winnowing tray: `[120,180,740,1150]` (620x970)
- mill with hopper: `[940,80,1950,1980]` (1010x1900)
- grain basket: `[90,1120,610,1780]` (520x660)

### weltchronik_manna (A) scenes 05
`research/raw/people/weltchronik_manna.jpg` 3198x3240. Bread rains from the sky: loose round loaves on blue, man pointing up, people gathering. The bread miracle, ready to use.  
The Israelites Collecting Manna from Heaven (Ms. 33 (88.MP.70), fol. 81v). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- man pointing up: `[1440,1380,2000,3020]` (560x1640)
- bending gatherer: `[1920,2160,2640,3040]` (720x880)
- woman with bowl: `[2060,1520,2450,2250]` (390x730)
- crouching boy: `[110,2240,640,3130]` (530x890)
- robed elder, seated: `[500,1150,1360,3050]` (860x1900)
- falling loaves: `[300,350,2950,1500]` (2650x1150)

### barlaam_manna (A) scenes 05
`research/raw/people/barlaam_manna.jpg` 4361x6477. Same subject, giant line-and-wash figures; man bending with a basket of round loaves.  
King Avenir, Josaphat, and Nachor Behold Hour Manna Fell in the Desert (Ms. Ludwig XV 9 (83.MR.179), fol. 254). Hans Schilling; Diebold Lauber, 1469. J. Paul Getty Museum. CC0 (Getty Open Content).

- gatherer with basket: `[1300,3990,3300,5990]` (2000x2000)
- man bending down: `[3240,4010,4080,5620]` (840x1610)
- falling bread: `[2080,2280,3560,3750]` (1480x1470)

## Builders and little houses (02, 05, 06, 07)

### weltchronik_babel (A) scenes 07
`research/raw/people/weltchronik_babel.jpg` 3249x3559. Benchmark for the tower. Seven separate workers with tools, crane, wheel, hoist rope, mortar vat, tower.  
The Construction of the Tower of Babel (Ms. 33 (88.MP.70), fol. 13). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- king directing: `[130,1470,920,3510]` (790x2040)
- mason with hod, pink hat: `[860,430,1370,1620]` (510x1190)
- mason bending, laying stone: `[1270,1120,2080,1840]` (810x720)
- mason on the hoist rope: `[2010,530,2760,1760]` (750x1230)
- mortar mixer: `[1780,2260,2830,3450]` (1050x1190)
- man sending up the load: `[2560,1590,3170,3060]` (610x1470)
- crane jib and wheel: `[1550,80,2760,1000]` (1210x920)
- mortar vat: `[1230,2650,1860,3430]` (630x780)
- whole tower: `[870,1060,2560,3250]` (1690x2190)

### weltchronik_ark_carpenters (A) scenes 02, 05, 07
`research/raw/people/weltchronik_ark_carpenters.jpg` 2049x1829. The two builders of the crooked house: kneeling carpenter with mallet and green carpenter. Third man hammers a roof.  
The Column of Sin; The Construction of the Ark (Ms. 33 (88.MP.70), fol. 8). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- kneeling carpenter with mallet: `[810,830,1680,1780]` (870x950)
- standing carpenter in green: `[40,505,620,1650]` (580x1145)
- hammering man in orange hat: `[1290,120,1960,1110]` (670x990)
- old master pointing: `[440,60,1050,880]` (610x820)

### weltchronik_log_hut (A) scenes 02, 05, 06
`research/raw/people/weltchronik_log_hut.jpg` 3180x1900. The crooked little house itself: leaning log hut with shaggy thatch, a woman at the door. Loose guard with spear.  
Nebuchadnezzar Given Hospitality by a Family of Charcoal Burners (Ms. 33 (88.MP.70), fol. 216). Unknown; Jansen Enikel, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- crooked log hut, thatched: `[1330,140,2720,1680]` (1390x1540)
- woman in orange with child: `[1405,565,2035,1710]` (630x1145)
- guard or charcoal burner with spear: `[2570,20,3160,1770]` (590x1750)
- wild man: `[700,360,1430,1870]` (730x1510)
- wood edge: `[20,70,1100,1820]` (1080x1750)

### weltchronik_slavery (A) scenes 07
`research/raw/people/weltchronik_slavery.jpg` 2560x1560. Overseer pointing, porters with bricks. Clear walking legs: ideal looping tower line.  
The Slavery of the Israelites (Ms. 33 (88.MP.70), fol. 62v). Unknown, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- overseer pointing: `[40,295,590,1495]` (550x1200)
- brick carrier, load on shoulder: `[410,420,900,1490]` (490x1070)
- boy carrying brick: `[1400,445,1840,1500]` (440x1055)
- bricklayer at bench: `[960,390,1400,1000]` (440x610)
- thatched sheds: `[330,60,2420,440]` (2090x380)

### hedwig_builders (A) scenes 02, 07
`research/raw/people/hedwig_builders.jpg` 4364x6604. 1353 line drawing: mason working a rope hoist, finished toy-like chapel in colour.  
Saint Hedwig and the New Convent; Nuns from Bamberg Settling at the New Convent (Ms. Ludwig XI 7 (83.MN.126), fol. 56). Unknown, 1353. J. Paul Getty Museum. CC0 (Getty Open Content).

- mason guiding the hoist: `[2050,850,2600,1640]` (550x790)
- hoist arm: `[2480,430,3320,1560]` (840x1130)
- mason with trowel: `[2680,1240,3090,1600]` (410x360)
- lady pointing: `[1170,900,1960,3020]` (790x2120)
- finished chapel, lower scene: `[1850,2950,4100,5700]` (2250x2750)

### weltchronik_samson_gate (A) scenes 07
`research/raw/people/weltchronik_samson_gate.jpg` 3800x1922. Man bent double under a huge door: replace the door with a stone block.  
Samson Carrying Off the City Gate of Gaza; Delilah Tying Up Samson (Ms. 33 (88.MP.70), fol. 145v). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- man carrying a huge door: `[815,0,1810,1890]` (995x1890)
- guards in a doorway: `[240,380,1080,1560]` (840x1180)

### weltchronik_grapes_giant (A) scenes 07, 08
`research/raw/people/weltchronik_grapes_giant.jpg` 4160x2900. Two porters sharing a pole (hang anything from it), and a giant in armour as the city guard.  
The Anakitic Giant before the Israelites; The Spies with the Grapes (Ms. 33 (88.MP.70), fol. 98). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- giant in armour: `[35,140,1140,2740]` (1105x2600)
- porter in pink: `[2160,915,2840,2590]` (680x1675)
- porter in red: `[3340,1020,4000,2625]` (660x1605)
- giant grapes on a pole: `[2250,1110,4000,2240]` (1750x1130)
- frightened man, red hood: `[1290,1160,1950,2590]` (660x1430)

### weltchronik_cart (A) scenes 02, 07
`research/raw/people/weltchronik_cart.jpg` 3260x1972. Ox team, wagon with gold knobs, driver.  
The Ark of the Covenant Brought to Jerusalem (Ms. 33 (88.MP.70), fol. 187). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- wagon with gold knobs: `[710,345,1985,1465]` (1275x1120)
- ox team: `[1875,1070,3170,1715]` (1295x645)
- driver in straw hat: `[2230,420,2970,1080]` (740x660)
- followers: `[50,170,860,1880]` (810x1710)

### weltchronik_temple (B) scenes 06, 07
`research/raw/people/weltchronik_temple.jpg` 4257x2602. King seated, man with sword, small round chapel with red cone roof.  
The Judgment of Solomon; The Building of Solomon's Temple (Ms. 33 (88.MP.70), fol. 206v). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- man in green with sword: `[1580,890,2250,2520]` (670x1630)
- woman in red, child: `[1950,930,2870,2460]` (920x1530)
- round chapel, red cone roof: `[3190,800,4110,2450]` (920x1650)
- king seated: `[600,900,1560,2510]` (960x1610)

### alexandre_tomb_builders (B) scenes 07
`research/raw/people/alexandre_tomb_builders.jpg` 6648x3559. Men on a ladder and roof. Bold black outline, blue diaper ground.  
Alexander Having a Tomb Built for His Horse Bucephalus (Ms. 130 (2025.32), fol. 55). Unknown, about 1290–1300. J. Paul Getty Museum. CC0 (Getty Open Content).

- roofer at the top: `[2890,0,3720,900]` (830x900)
- builder on the ladder: `[4700,630,5560,1950]` (860x1320)
- ladder: `[4300,900,6450,3300]` (2150x2400)

### alexandre_alexandria (B) scenes 06, 07
`research/raw/people/alexandre_alexandria.jpg` 6750x2800. Whole walled city as a toy.  
Alexander Commanding Alexandria to Be Built (Ms. 130 (2025.32), fol. 7v). Unknown, about 1290–1300. J. Paul Getty Museum. CC0 (Getty Open Content).

- walled city: `[2300,200,6500,2660]` (4200x2460)
- mason on the wall: `[3930,50,4780,1180]` (850x1130)

### manesse_basket_hoist (A) scenes 07
`research/raw/people/manesse_basket_hoist.jpg` 2405x3562. Man winched up a tower in a striped basket, star wheel, pulley: a complete machine.  
Codex Manesse (Cod. Pal. germ. 848), fol. 071v, Kristan von Hamle: man hoisted up a tower in a basket by a winch. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- man in hoisted basket: `[1380,1380,1925,2430]` (545x1050)
- lady at the winch wheel: `[690,630,1400,1420]` (710x790)
- green brick tower: `[560,350,1240,2640]` (680x2290)

### manesse_ladder_climber (A) scenes 07
`research/raw/people/manesse_ladder_climber.jpg` 2351x3593. Man climbing a ladder, both hands up. Clean vellum ground.  
Codex Manesse (Cod. Pal. germ. 848), fol. 022v, Kraft von Toggenburg: man climbing a ladder to a tower. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- man climbing: `[1055,1140,1710,2420]` (655x1280)
- ladder: `[940,1400,1700,2640]` (760x1240)
- lady at the window: `[700,750,1250,1310]` (550x560)

### manesse_stone_putters (A) scenes 07
`research/raw/people/manesse_stone_putters.jpg` 2424x3579. Two men lifting stones, one on the shoulder, one from the ground.  
Codex Manesse (Cod. Pal. germ. 848), fol. 115r, Burggraf von Lienz: men lifting and throwing stones. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- man with stone on shoulder: `[340,1120,1070,2410]` (730x1290)
- man bending with stone: `[1095,1780,1800,2640]` (705x860)

### manesse_smith (A) scenes 02, 07
`research/raw/people/manesse_smith.jpg` 2420x3598. Smith with hammer raised over the anvil; woman with a dish.  
Codex Manesse (Cod. Pal. germ. 848), fol. 256v, Hartmann von Starkenberg: man hammering at an anvil, woman with food. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- smith with hammer: `[1195,1300,1950,2640]` (755x1340)
- woman bringing food: `[600,1330,1100,2650]` (500x1320)

## Kneeling, praying, offering (05, 08)

### manesse_crown_offered_kneeling (A) scenes 05
`research/raw/people/manesse_crown_offered_kneeling.jpg` 2366x3575. Lady holds out a wreath crown; man kneels with hands up. The crown moment.  
Codex Manesse (Cod. Pal. germ. 848), fol. 151r, Von Singenberg: lady offers a wreath to kneeling man. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- lady offering a wreath: `[390,1110,1200,2680]` (810x1570)
- man kneeling: `[830,1360,1630,2620]` (800x1260)

### barlaam_coronation (A) scenes 05, 07
`research/raw/people/barlaam_coronation.jpg` 4337x6402. Two squires crown a king. Squires are about 2800 to 3500 px tall with long loose limbs: superb puppets.  
The Coronation of a King (Ms. Ludwig XV 9 (83.MR.179), fol. 124v). Hans Schilling; Diebold Lauber, 1469. J. Paul Getty Museum. CC0 (Getty Open Content).

- squire placing the crown: `[755,2870,1700,5670]` (945x2800)
- new king seated: `[1480,2800,2680,6400]` (1200x3600)
- squire with spear: `[2430,2530,3620,6070]` (1190x3540)
- crown: `[1640,2790,2200,3130]` (560x340)

### weltchronik_kneeling_brothers (A) scenes 05, 08
`research/raw/people/weltchronik_kneeling_brothers.jpg` 3130x1939. Row going from walking to fully kneeling: a ready-made kneel animation, plus a lord with one hand out.  
Joseph's Brothers Kneeling before Him (Ms. 33 (88.MP.70), fol. 50v). Unknown, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- walking pilgrim in green: `[150,235,890,1740]` (740x1505)
- man in red tunic: `[680,300,1230,1750]` (550x1450)
- kneeler in blue: `[1000,480,1680,1800]` (680x1320)
- kneeler in pink, hands up: `[1360,555,2180,1905]` (820x1350)
- ruler in blue, hand out: `[2120,270,3040,1800]` (920x1530)

### weltchronik_fire_worship (A) scenes 05, 08
`research/raw/people/weltchronik_fire_worship.jpg` 3160x1640. Four kneelers in a clean row on plain blue. Easiest crowd to repeat and vary.  
Nimrod and his Companions Venerating Fire (Ms. 33 (88.MP.70), fol. 11v). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- woman in red kneeling: `[65,360,590,1545]` (525x1185)
- woman in blue kneeling: `[300,325,920,1545]` (620x1220)
- man kneeling, dark cloak: `[670,360,1290,1575]` (620x1215)
- man in green kneeling: `[990,395,1690,1560]` (700x1165)
- fire: `[2130,350,2880,1370]` (750x1020)

### weltchronik_golden_calf (A) scenes 05, 08
`research/raw/people/weltchronik_golden_calf.jpg` 3220x1774. Kneelers from behind and in profile, golden calf on a pillar.  
The Casting of the Golden Calf; The Dance around the Golden Calf (Ms. 33 (88.MP.70), fol. 87v). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- worshipper kneeling, from behind: `[2080,640,2680,1630]` (600x990)
- worshipper in blue, profile: `[2610,470,3120,1510]` (510x1040)
- worshipper in pink, bowing: `[1600,640,2250,1610]` (650x970)
- young man in pink: `[60,250,600,1600]` (540x1350)
- calf on pillar: `[2150,120,2620,640]` (470x520)

### weltchronik_golden_image (A) scenes 07, 08
`research/raw/people/weltchronik_golden_image.jpg` 4211x2539. Crowd round a golden idol on a tall gold column (real gold leaf): the giant effigy.  
The Adoration of a Golden Image (Ms. 33 (88.MP.70), fol. 212). Unknown; Jansen Enikel, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- golden pillar and idol: `[980,60,1810,2400]` (830x2340)
- kneeling worshipper in blue: `[430,1355,1060,2365]` (630x1010)
- boy praying: `[850,1100,1230,2100]` (380x1000)
- king seated, pointing: `[60,700,660,2340]` (600x1640)
- carrier in green: `[2270,1200,2830,2390]` (560x1190)
- carrier in yellow, striding: `[3220,1080,4100,2470]` (880x1390)
- crowd: `[1540,840,2320,2380]` (780x1540)

### cleres_juno_worship (A) scenes 05, 08
`research/raw/people/cleres_juno_worship.jpg` 2530x2640. Two large kneelers facing in from left and right, idol in a gold niche. A ready symmetrical frame.  
Juno Being Worshipped by the Romans as the Goddess of Kingdoms (Ms. 129 (2024.156), fol. 5v). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- old man kneeling, hands out: `[140,1190,880,2560]` (740x1370)
- lord kneeling, back three-quarter: `[1530,950,2420,2540]` (890x1590)
- idol in niche: `[960,110,1790,1500]` (830x1390)

### cleres_minerva_worship (A) scenes 05, 08
`research/raw/people/cleres_minerva_worship.jpg` 2190x2360. King on his knees in side view, crown set down on the ground beside him.  
Minerva Being Worshipped by the Athenians as the Goddess of Wisdom and Military Strategy (Ms. 129 (2024.156), fol. 7). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- king kneeling in prayer: `[1100,900,1960,2185]` (860x1285)
- praying men behind: `[1520,800,2080,1900]` (560x1100)
- armed idol: `[140,200,920,1580]` (780x1380)

### cleres_sulpicia_crowd (A) scenes 08
`research/raw/people/cleres_sulpicia_crowd.jpg` 2380x2640. Golden statue of a whole person on a pedestal: model for the gilded citizen. Huddle of ladies.  
Sulpicia Being Chosen to Dedicate the Statue of Venus Verticordia (Ms. 129 (2024.156), fol. 51). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- gilded statue on pedestal: `[1470,280,2200,2400]` (730x2120)
- statue only: `[1660,280,2110,1060]` (450x780)
- huddled ladies: `[190,870,1200,2220]` (1010x1350)

### crowd_aimo_vermondo (A) scenes 05, 08
`research/raw/people/crowd_aimo_vermondo.jpg` 4000x1600. Long pale frieze of kneeling men, women and a child from behind.  
Leone Otasso and His Wife Presenting Their Sick Son to Saints Aimo and Vermondo; A Crowd of Lay Worshippers Giving Thanks (Ms. 26 (87.MN.33), fol. 9). Anovelo da Imbonate, about 1400. J. Paul Getty Museum. CC0 (Getty Open Content).

- whole kneeling frieze: `[110,40,3625,1360]` (3515x1320)
- child from behind: `[1400,530,2010,1235]` (610x705)
- woman in striped gown: `[2480,60,2900,1320]` (420x1260)
- woman in patterned gown: `[2880,60,3430,1320]` (550x1260)

### spinola_procession (A) scenes 05, 08
`research/raw/people/spinola_procession.jpg` 3800x5130. Bottom strip: large kneelers seen from behind, trumpeters marching right.  
Procession for Corpus Christi (Ms. Ludwig IX 18 (83.ML.114), fol. 48v). Master of James IV of Scotland, about 1510–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- white hooded kneeler: `[560,3950,1220,4980]` (660x1030)
- kneeler from behind: `[1110,4010,1700,5020]` (590x1010)
- trumpeter resting: `[1750,3710,2280,4970]` (530x1260)
- two trumpeters marching: `[2270,3690,3240,4980]` (970x1290)

### manesse_crowd_poor (B) scenes 05
`research/raw/people/manesse_crowd_poor.jpg` 2464x3586. Lord facing a packed crowd of poor people. Use as one block.  
Codex Manesse (Cod. Pal. germ. 848), fol. 113v, Hesso von Reinach: crowd of poor begging and praying. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- crowd as one block: `[960,1540,2030,2660]` (1070x1120)
- lord: `[590,1140,1060,2560]` (470x1420)

## Guards, soldiers, courtiers, processions (06, 07, 08)

### weltchronik_soldiers (A) scenes 06, 08
`research/raw/people/weltchronik_soldiers.jpg` 4640x6829. Six different knights in a row, whole body, each about 1600 px tall. The marching citizens.  
The Twelve Tribes of Israel (Ms. 33 (88.MP.70), fol. 94). Unknown; Rudolf von Ems, about 1400–1410. J. Paul Getty Museum. CC0 (Getty Open Content).

- soldier, red skirt: `[230,4310,985,6010]` (755x1700)
- soldier with spear: `[870,4310,1490,6010]` (620x1700)
- soldier, pink skirt: `[1480,4460,2210,6010]` (730x1550)
- soldier, green skirt: `[2060,4330,2700,6010]` (640x1680)
- soldier, white skirt: `[2570,4330,3290,6010]` (720x1680)
- captain in pink cape: `[3260,4180,4130,6010]` (870x1830)

### manesse_monks_twins (A) scenes 06, 08
`research/raw/people/manesse_monks_twins.jpg` 2405x3592. Two nearly identical black monks: made for the identical-poses gag. Flat black silhouettes.  
Codex Manesse (Cod. Pal. germ. 848), fol. 075v, Heinrich von der Mure: two nearly identical monks. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- monk A: `[565,1130,1200,2640]` (635x1510)
- monk B: `[1410,1100,2060,2640]` (650x1540)

### manesse_fencers (A) scenes 06, 08
`research/raw/people/manesse_fencers.jpg` 2394x3613. Two swordsmen, wide stances, arms fully extended.  
Codex Manesse (Cod. Pal. germ. 848), fol. 204r, Von Scharpfenberg: two fencers with bucklers. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- fencer in pink: `[330,1530,1110,2630]` (780x1100)
- fencer in blue, sword high: `[1280,920,1930,2630]` (650x1710)

### manesse_mounted_guards (B) scenes 08
`research/raw/people/manesse_mounted_guards.jpg` 2381x3591. Riders in mail; overlapping, use as a block.  
Codex Manesse (Cod. Pal. germ. 848), fol. 361r, Heinrich von Tettingen: riders and soldiers. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- riders in mail: `[280,820,1830,2640]` (1550x1820)

### alexandre_lecture (A) scenes 07, 08
`research/raw/people/alexandre_lecture.jpg` 2860x2720. Crowned figure on a scaffold over a wall of identical helmeted heads. Strong composition model for the city.  
Alexander Lecturing His Army before the Battle against Darius (Ms. 130 (2025.32), fol. 15v). Unknown, about 1290–1300. J. Paul Getty Museum. CC0 (Getty Open Content).

- crowned speaker on scaffold: `[690,190,1480,1930]` (790x1740)
- ranks of listeners in mail: `[980,420,2780,2600]` (1800x2180)

### cleres_zenobia_triumph (A) scenes 08
`research/raw/people/cleres_zenobia_triumph.jpg` 2290x2310. Triumph cart, horse and riders for the procession.  
Zenobia Being Paraded in a Roman Triumph (Ms. 129 (2024.156), fol. 74v). Master of François de Rohan; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- triumph cart and queen: `[1170,320,2230,2090]` (1060x1770)
- white horse and riders: `[130,210,1300,2210]` (1170x2000)

### cleres_procession_women (B) scenes 08
`research/raw/people/cleres_procession_women.jpg` 2400x2230. Women walking right, big and bright; overlapping.  
Justice Leading the Virgin and Child and Chosen Women to the City of Ladies (Ms. 129 (2024.156), fol. 139v). Etienne Colaud; Christine de Pizan, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- walking lady with sword: `[1090,215,2070,2110]` (980x1895)
- queen with child: `[500,390,1440,2110]` (940x1720)

### cleres_hortensia_speech (A) scenes 05, 07
`research/raw/people/cleres_hortensia_speech.jpg` 2380x2620. Courtiers in hats, lady in gold.  
Hortensia Delivering a Speech; Sulpicia Following Her Husband into Exile (Ms. 129 (2024.156), fol. 62). Master of François de Rohan; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- lady in gold speaking: `[890,700,1890,2460]` (1000x1760)
- courtier in red hat and blue cloak: `[560,665,1070,2265]` (510x1600)
- courtier in black hat: `[340,605,680,2165]` (340x1560)
- three ladies: `[1660,820,2290,1860]` (630x1040)

### cleres_joanna (B) scenes 05, 07
`research/raw/people/cleres_joanna.jpg` 2360x2500. Courtier in blue, one arm free, and queen.  
Joanna I Being Named the Queen of Naples, Jerusalem, and Sicily by Robert of Anjou (Ms. 129 (2024.156), fol. 81). Master of François de Rohan; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- courtier in blue: `[495,450,1290,2095]` (795x1645)
- queen in gold: `[1000,430,2230,2220]` (1230x1790)

### cleres_sibyl_books (A) scenes 05, 07
`research/raw/people/cleres_sibyl_books.jpg` 2660x2610. Merchant with plumed hat and purse; lady in blue.  
Amalthea, the Sibyl of Cumae, Burning Three of Her Prophetic Books (Ms. 129 (2024.156), fol. 18v). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- lady at the book table: `[1115,260,2250,2370]` (1135x2110)
- merchant with purse, plumed hat: `[80,310,930,2560]` (850x2250)

### cleres_leontion (A) scenes 05, 07
`research/raw/people/cleres_leontion.jpg` 2380x2520. Woman standing, pointing, both arms clear of the body.  
Irene Painting the Portrait of a Girl; Leontion, the Philosopher, Orating (Ms. 129 (2024.156), fol. 46v). Etienne Colaud; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- standing woman, pointing: `[650,225,1890,2355]` (1240x2130)
- revolving bookstand: `[80,430,940,2160]` (860x1730)

### cleres_claudia_crowd (B) scenes 05
`research/raw/people/cleres_claudia_crowd.jpg` 2440x2560. Lady hauling a rope; three women pleading.  
Claudia Quinta Bringing the Goddess Cybele to Rome (Ms. 129 (2024.156), fol. 57). Master of François de Rohan; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- lady hauling a rope: `[1340,445,2280,2040]` (940x1595)
- three ladies kneeling and pleading: `[170,930,1180,2380]` (1010x1450)

### cleres_sulpicia_travellers (B) scenes 05, 07
`research/raw/people/cleres_sulpicia_travellers.jpg` 2470x2620. Lady with open arm; castle.  
Hortensia Delivering a Speech; Sulpicia Following Her Husband into Exile (Ms. 129 (2024.156), fol. 62). Master of François de Rohan; Giovanni Boccaccio, about 1450–1475, illumination added about 1515–1520. J. Paul Getty Museum. CC0 (Getty Open Content).

- lady in blue, arm out: `[1005,1140,1770,2430]` (765x1290)
- castle: `[1480,60,2270,2400]` (790x2340)

### barlaam_courtiers (A) scenes 07
`research/raw/people/barlaam_courtiers.jpg` 4406x6417. Courtiers round a king with crossed legs. Very large, very loose limbs.  
Barochias is Enthroned as King and Receives the Royal Ring (Ms. Ludwig XV 9 (83.MR.179), fol. 347). Hans Schilling; Diebold Lauber, 1469. J. Paul Getty Museum. CC0 (Getty Open Content).

- courtier left, green turban: `[60,1550,1180,5850]` (1120x4300)
- bearded courtier right: `[3230,1690,4380,5650]` (1150x3960)

### barlaam_shirt (A) scenes 02, 05
`research/raw/people/barlaam_shirt.jpg` 4271x6367. Young man in tunic and hose, 3400 px tall, long clear legs: the best base for a jointed walking puppet.  
An Old Man Giving a Shirt to a Young Man (Ms. Ludwig XV 9 (83.MR.179), fol. 119). Hans Schilling; Diebold Lauber, 1469. J. Paul Getty Museum. CC0 (Getty Open Content).

- young man in tunic and hose: `[1940,1920,3090,5380]` (1150x3460)
- old man in robe: `[280,1750,1650,5470]` (1370x3720)

### barlaam_idols (A) scenes 08
`research/raw/people/barlaam_idols.jpg` 4322x6355. Youth swinging a sword, horned idol on a column.  
Josaphat Destroying Pagan Idols (Ms. Ludwig XV 9 (83.MR.179), fol. 101). Hans Schilling; Diebold Lauber, 1469. J. Paul Getty Museum. CC0 (Getty Open Content).

- youth swinging a sword: `[390,1760,1920,5030]` (1530x3270)
- horned idol on column: `[2780,860,3700,4830]` (920x3970)
- small idol with axe: `[1670,1310,2520,2360]` (850x1050)

### barlaam_procession (B) scenes 08
`research/raw/people/barlaam_procession.jpg` 4527x6469. King and guard with banners.  
The Translation of Josaphat's Relics to a Church By a King and Procession (Ms. Ludwig XV 9 (83.MR.179), fol. 375). Hans Schilling; Diebold Lauber, 1469. J. Paul Getty Museum. CC0 (Getty Open Content).

- king with chest: `[880,1820,2060,5750]` (1180x3930)
- guard left: `[150,2050,1250,5700]` (1100x3650)

### manesse_court_musicians (A) scenes 07
`research/raw/people/manesse_court_musicians.jpg` 2395x3577. Ruler up high, crowd below, rod pointing down: the hierarchy joke in one picture.  
Codex Manesse (Cod. Pal. germ. 848), fol. 399r, Frauenlob: enthroned master above a crowd of musicians. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- enthroned master with rod: `[390,420,1300,1370]` (910x950)
- band of musicians: `[390,1400,1930,2620]` (1540x1220)

### manesse_three_courtiers (B) scenes 07
`research/raw/people/manesse_three_courtiers.jpg` 2351x3564. Slender courtier and two ladies.  
Codex Manesse (Cod. Pal. germ. 848), fol. 194r, Otto vom Turne: man between two ladies. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- young man, pointed shoes: `[830,1060,1300,2640]` (470x1580)
- lady left: `[390,1080,850,2640]` (460x1560)
- lady right: `[1270,1180,1770,2640]` (500x1460)

### manesse_row_of_courtiers (B) scenes 07
`research/raw/people/manesse_row_of_courtiers.jpg` 2351x3543. Row of four, overlapping.  
Codex Manesse (Cod. Pal. germ. 848), fol. 418r, Boppe: row of standing people. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- row of four: `[320,960,1870,2640]` (1550x1680)
- man in gold: `[590,1060,1190,2640]` (600x1580)

### manesse_courtiers_wengen (B) scenes 07
`research/raw/people/manesse_courtiers_wengen.jpg` 2439x3568. Man in ochre and lady in green are free-standing.  
Codex Manesse (Cod. Pal. germ. 848), fol. 300r, Von Wengen: standing group. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- man in ochre, hand raised: `[390,1110,910,2610]` (520x1500)
- lady in green: `[1540,1120,1930,2600]` (390x1480)

## Villagers, children, play (02, 05)

### manesse_leaping_man (A) scenes 02, 05
`research/raw/people/manesse_leaping_man.jpg` 2385x3585. Man leaping, arms and legs spread on bare vellum. The clearest puppet in the set.  
Codex Manesse (Cod. Pal. germ. 848), fol. 059v, Heinrich von Sax: young man leaping, arms and legs spread. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- man leaping, arms spread: `[865,555,1690,1715]` (825x1160)

### manesse_dancing_couple (A) scenes 05
`research/raw/people/manesse_dancing_couple.jpg` 2410x3568. Dancing man and woman, hands up, whole bodies, bare vellum. Feast day.  
Codex Manesse (Cod. Pal. germ. 848), fol. 070v, Heinrich von Stretlingen: dancing man and woman, arms away. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- dancing man: `[610,1230,1220,2580]` (610x1350)
- dancing woman: `[1420,1240,2040,2600]` (620x1360)

### manesse_peasant_group (A) scenes 05
`research/raw/people/manesse_peasant_group.jpg` 2401x3591. Man in red with arm flung up among friends.  
Codex Manesse (Cod. Pal. germ. 848), fol. 273r, Neidhart: man among dancing peasants, arms raised. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- man in red, arm raised: `[780,850,1310,2530]` (530x1680)
- companions left: `[390,1180,850,2600]` (460x1420)
- companions right: `[1230,1130,1870,2600]` (640x1470)

### bening_villagers_church (A) scenes 02, 05, 06
`research/raw/people/bening_villagers_church.jpg` 6184x3630. Simon Bening. Whole families walking to church, children, dog, church. Figures 670 to 1140 px.  
Villagers on Their Way to Church (Ms. 50 (93.MS.19), recto). Simon Bening, about 1550. J. Paul Getty Museum. CC0 (Getty Open Content).

- man with stick: `[420,2120,870,3040]` (450x920)
- woman in white apron: `[1310,2370,1620,3040]` (310x670)
- woman in blue veil: `[1690,2270,2010,3020]` (320x750)
- father in red with staff: `[2000,2060,2420,3200]` (420x1140)
- two children: `[2440,2660,2820,3240]` (380x580)
- mother and children: `[3480,2580,4180,3260]` (700x680)
- white dog: `[3090,2990,3400,3300]` (310x310)
- church: `[3480,250,5300,2720]` (1820x2470)

### manesse_schoolmaster (B) scenes 06
`research/raw/people/manesse_schoolmaster.jpg` 2376x3589. Huge master with a rod over tiny pupils: everybody does the same thing.  
Codex Manesse (Cod. Pal. germ. 848), fol. 292v, Schulmeister von Esslingen: master, pupils, children. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- giant master: `[570,1010,1150,2240]` (580x1230)
- small teacher with rod: `[1600,1660,2060,2420]` (460x760)

### manesse_spearman_bear (B) scenes 05
`research/raw/people/manesse_spearman_bear.jpg` 2445x3600. Man in side view, bent knees; a bear.  
Codex Manesse (Cod. Pal. germ. 848), fol. 313r, Hawart: man with spear and bear. Grundstockmaler and Nachtragsmaler, Zurich, c. 1300-1340. Universitaetsbibliothek Heidelberg. Public domain (Public Domain Mark 1.0).

- man with spear, side view: `[365,1200,1050,2590]` (685x1390)
- bear: `[1030,1100,1860,2530]` (830x1430)

## Benchmarks
- 02: `cleres_ceres_fields`, `spinola_plough_sow`, `bening_villagers_church`
- 05: `weltchronik_manna`, `barlaam_coronation`
- 06: `spinola_mowing` (natural poses to be broken), `manesse_monks_twins` (the rigid result)
- 07: `weltchronik_babel`, `manesse_court_musicians`
- 08: `alexandre_lecture`, `weltchronik_golden_image`, `cleres_sulpicia_crowd`

## Gaps
- No single very large ploughman: the Spinola one is 835 px tall. One Luttrell Psalter search on Commons worked and showed no ploughing or sowing page at a usable size.
- Wikimedia Commons answered 429 (too many requests) through most of this session, so Tres Riches Heures, Tacuinum Sanitatis and the Behem Codex are still unsearched. The Cleveland API failed on most searches, so its shepherd, procession and building leaves are unexplored too. Gallica and the Munich library search pages block automated access and were left alone.
- The Mendel Hausbuch craftsmen on Commons are only about 700x1000 px: too small.
- Children are few: the pair and family in `bening_villagers_church`, the child from behind in `crowd_aimo_vermondo`, the crouching boy in `weltchronik_manna`.
- No night crowd in colour except `shepherds_night_getty60`; scene 08 should regrade daylight figures.
