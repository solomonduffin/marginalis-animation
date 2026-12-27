import json,glob,os,re; from PIL import Image
# name | kind c creature, m machine or building, p prop | what | pose | could | facing l r f | ground d dark, l light, a any | plan ; Q = the queue
T='''official_funnel|c|the snout man of the Amsterdam St Anthony with the tin funnel of the same picture put on as a hat|walks, one arm out|keeps the queue at hell's mouth in order, points everybody to the end of it|r|d|A5 V9 Y15 R19 K5
official_snout|c|man with a snout, a bulging gown, a lute at the hip, one arm free|walks, one arm out|the same official without his hat, looking for it|r|d|A5 V9 Y15 R19 K5
beak_official|c|bird in a cape and cap with a crook, very sure of itself|stands|second official, or the one who checks the first|r|a|V9 Y15 R19
hood_grin|c|cat-faced devil in a red hood and a coat with eyes, belt pouch, one arm out (its second leg is a copy of the first)|stands, one arm out|asks for the entrance fee|r|d|V9 Y15 R19 K5
mason_red|c|devil in a red cap with trowel and brick|bends and builds|walls up a door, looks through the last hole, takes the brick out again|r|d|V8 V17
mason_hat|c|black devil under a straw hat, seen from above, white apron|bends down|stirs the mortar; the hat never lifts, nobody ever sees the face|f|l|P6
mason_blue|c|blue devil with a full tray on his head, one hand up|climbs|carries mortar up a ladder that leads nowhere|r|d|P2 V8 A14
mortar_tub|p|wooden tub of mortar with the trowel in it|-|somebody's bath|f|d|R5
adze_black|c|black hairy devil with an axe|bends and hews|cuts off the beam he stands on|l|l|V15 R11
hat_bird|c|fat red bird, belly down|lies|looks down over the edge, very long|r|d|Y11
deer_man|c|deer above, green legs below, walks upright|walks|in the queue, holds the arm of someone who is not there|r|d|V9 Y15 R19
mouse_moth|c|mouse in a hood with blue butterfly wings, arms to the ground|dives|lands badly, folds the wings, pretends it was meant so|l|d|A3 K3
star_pilgrim|c|hooded pilgrim with a red horn nose, a deep-sea bird and a thorn bush in one bundle|crouches|a group that shares one cloak and does not agree on the way|r|d|V9 R19
imp_fork|c|blue imp under a red hat, seen from behind, long tail|sits|sits on a wall and watches the end of the world, tail swinging|l|d|K9 H6
horn_hunter|c|hunter with a green mask face, horn at the mouth, pole on the shoulder|walks|blows the signal for the change of scene; the washing can hang on his pole|r|d|A2 R20 K6
fish_boots|c|fish in red stockings and black shoes swallows somebody, legs still out|lies|cannot go on and cannot go back|l|d|R5 R17
red_hound|c|red dog on its hind legs, dead branch for a tail|leaps|jumps at the goose and lands behind it|r|a|V3
long_bird|c|small blue bird with a long tail|hangs|on any beam|l|d|Y11
round_bird|c|red bird with a pin beak|pecks|pecks the stars from the floor|l|d|P2
puffer|c|pink fish with a little face, falls head first|falls|hums while falling|l|a|A10
black_faller|c|black devil curled up, seeds flying|falls|falls asleep in the fall|r|l|A8 R11
egg_fly|c|egg on two beetle wings|flies|a fly that lays itself|l|l|A3
fish_yellow|c|yellow fish turned into a bird|falls|small filler of the stream|l|a|A10
bird_goose|c|red bird with a goose head and one long wing|falls|looks back at what it lost|l|a|V3 A15
magpie_fall|c|black and white bird with red limbs|falls|small filler of the stream|l|a|A3
red_climber|c|red lizard, head down|climbs down|comes down the frame of the page|f|d|A14
artichoke|c|artichoke with wings, tail and an onion below|flies|a vegetable that has got the date wrong|f|a|A3
fish_mouths|c|two grey fish with open mouths, one inside the other|lies|sing; one swallows the last note of the other|r|d|H1
moth_lady|c|butterfly wings, a woman's hair, a berry for a body|flies away|seen only from behind; when it turns there is no face|f|d|K10
hood_knife|c|red head under a very long red hood, knife in the ear|falls, head up|the hood is caught in the frame and holds him|f|a|A14 R20
frog_belly|c|frog on its back, legs out|falls|float in the river like a bather|f|d|R17 R5
egg_frog|c|frog bursting with eggs, holds itself shut|falls|tries to close itself like a coat|r|d|Y4
trumpet_knight|c|man in black armour with a red scaly tail and green wings|flies, arm up|carries something hanging for the man in blue|l|d|A15 R25
helmet_red|c|red face behind a slipped visor|falls, arms up|pushes the visor up, it falls down again|l|d|A3
cup_red|c|red body folded up with a moth wing|falls|a knot in the stream|l|a|A3
lobster_shell|c|green shrimp|floats|wipes across the frame very near|l|l|A7
lizard_fall|c|scaled lizard, belly up|falls|small filler of the stream|f|d|A3
griet|c|giant housewife in armour with sword, pans and a treasure box|runs|has robbed hell and is on her way home|l|a|R10 K6
boat_giant|c|giant in pink bent under a black boat|carries|looks for water|l|d|V8 R16 P10
hat_devil|c|orange frog under a big tin hat, arms up|runs, seen from behind|runs into things|f|d|A14 A5
fish_leg|c|fish head with a bone leg in its mouth|lies|walks with the leg it is eating|r|d|A10 R5
egg_nest|c|egg full of small red ones in a thorn nest|lies|they all look out at the same moment|f|d|K2 Y11
pot_man|c|a belly with a face, a bucket with a knife on top|sits|offended|f|d|K5 R17
lizard_helm|c|black lizard under a shield, red limbs|creeps|carries its roof along|l|l|V9
red_fishhen|c|red hen-fish with a key at the belly|sits|has the key to hell and does not say so|r|d|Y15
dish_face|c|bald one with a spoon in the head who holds up a dish|sits|begs for soup from the giant's mouth|r|d|R1 K1
lantern|p|glass ball with bodies inside|hangs|swings in the wind of the horn|f|d|A7
army_cauldron|m|cauldron full of soldiers with lances|stands|walks if you put legs under it|f|d|V9
hat_flying|c|yellow head under a red hat|flies|small filler of the stream|r|a|A3
barrel_crab|c|armour, crab legs and a flag without a body|creeps|a suit of armour that went without its knight|l|d|Y9 A3
claw_black|c|black devil with a beak and a helmet in tow|runs|runs with somebody else's helmet, comes back for the head|r|l|R11 A3
porter_block|c|red man bent under a great stone|walks, carries|carries the door, the statue or the moon|r|a|V8 R16 P10 K6
beak_hood|c|black hooded devil with a long thin beak, both arms out|bends forward|reaches for the last scrap of paper; as a runner on the ice|l|l|R11 A5 P1
gallows|p|crooked gallows|stands|one end of the washing line|r|l|R20 P9
house_woman|m|thatched house with the face of an old woman, tower for a hat|stands|the house looks who is at the door|l|a|V8 R16 R21
fish_fly|c|small black man on a flying fish with dragonfly wings|flies|crosses every sky at the same speed|r|a|A15 R25
patched_sail|m|boat with a patched sail and one white-haired rower|sails|the small rower, against the stream|r|l|R2 A11
giant_mouth|m|brown head with a wide open mouth and jug ears|stands|threshing floor head; is fed|f|a|Y6 Y15
tower_toes|m|white tower on toes with a broken egg on top|stands|stands on tiptoe to see better|f|d|R16 V17
egg_white|m|white egg pushed by three small devils|rolls|they roll it past, later they roll it back|r|d|K2
umbrella_fish|c|fish on twig legs with an open shell on its back and a branch for a lance|walks|meets the umbrella spirit, both bow|l|d|A6 R14
bagpipe_player|c|a creature whose head is a bagpipe, on a round red pot of a body|stands, plays itself|plays for the queue|l|d|V9
nun_lute|c|bird-faced figure in a white kerchief with a lute|sits, plays|plays while everything burns|l|d|R17 H5
crab_pestle|c|a face on two hands, the body curled over it, a small column on its head|walks on its hands|balances the column, later the moon|l|d|R1 A14
croc_archer|c|legs and a behind without a body, a knife hand, a green bird below|kicks|small filler of the stream|l|d|A3
frog_moth|c|fat frog with red wings, mouth to the sky|flies, sings|sings the note that the horn cuts off|l|d|A3 H1
giant_head_smoking|m|giant head that lies on its back like a hill|lies|part of the land; opens the eye when we are near|r|d|R15 V17
whale_burning|m|great dark fish with small arms|swims|ship without a crew|r|d|A11 R17
ear_arrow|p|ear with an arrow through it|-|hears the horn first|r|d|K4 R27
snout_bell|c|two snouts wrapped in cloth, a bell on a cord|flies|calls the next one|r|d|V9
helmet_acrobat|c|two pairs of limbs with a pot between them, no head|tumbles|loses its balance only when somebody looks|f|d|A14
bird_lady_platter|c|lady with a bird's head carries a head on a dish|walks, carries|serves; the dish looks at the guests|l|d|Y6 K1
pegleg_dancer|c|bald one on a wooden leg with a lute at the belt|dances, arm out|dances with his own shadow|r|d|V9
red_ape|c|small red fox-ape with a string of pearls|sits|sits on every roof once|r|d|R21
beak_flute|c|hooded one whose beak is a flute|plays|plays himself|r|d|V9
gryllos_cup|c|long-haired head on two bent legs with a red cup on the knee|sits|drinks to the horn|l|d|R17
monk_pig_book|c|pig in a cowl with a book|reads|looks for the page we are on|l|d|K12 P1
armour_hounds|c|dog with two heads in riveted plates|walks|the heads want to go different ways|r|d|V3
hell_hound|c|pale dog with ragged wings and a very long tongue|walks, barks|runs through three scenes with something new in its mouth each time|r|d|V3 R24
jug_head_devil|c|fox face under a very tall fur hat, red coat (bust only)|looks|looks out of windows and over walls|r|d|R21 V9
grasshopper_church|m|fish in a red cloth on a wheel, a church tower on its back, a scorpion's tail|rolls|the sermon comes to you|r|d|R16 V8
owl_small|c|small owl|sits|the witness, somewhere in every picture|f|d|Y3 R18
funnel|p|tin funnel|-|hat of the official|f|l|A5
fish_walker|c|great fish on two legs with one boot|walks|first of the fish on legs|l|d|A10 R5
fish_ladder|c|man bent under a fish as big as himself|climbs, carries|second of the fish on legs; one cannot say who carries whom|r|d|A10 R5 P10
fish_flying|c|fish with fly wings and a scream|flies|screams without a sound, everybody looks round|l|d|A3 A10
knife_knight|c|small man in a pot helmet charges with a knife longer than himself|runs|runs through the picture; much later he runs back, faster|r|d|V15 K6
shell_fish|c|fish with a mussel on its back, one hand out of the mouth|lies|the hand tries the ground first|r|d|R17 R5
plank_porter|c|man bent under a plank with pot and mug|walks, carries|porter; looks for the table to his plank|l|d|V8 R16 P10
crank_crawler|c|kneeling head with a bowl and spoon on its hat|crawls|feeds himself from his own hat, later from the giant's dish|l|d|Y6 R1
windmill_head|m|giant head as a windmill, men climb to the mouth with sacks|stands|the mill grinds sleep|f|d|V16 Y6
hood_drinker|c|hooded figure drinks from a jug, one goat leg|stands|drinks until the horn stops|l|d|V9 R19
split_belly_fish|c|fat one with a stitched belly, fish in the hand, tail|sits|waits for the tailor|l|d|R17
belly_barrow|c|man pushes his own belly in a barrow|walks, pushes|in the queue; pays for two|l|d|V9 Y15 R19
giantess_barrel|c|giant woman in a hat, arm in a sling, bowl held out|bends, arm out|collects for the dead; also good as a second official|r|d|V9 Y15 K5
frog_cross|c|frog bites on a bone and lifts a leg|dances|small filler|f|d|A3
mace_howler|c|armed one with a club, mouth wide open|strikes|strikes and stops above a very small thing|r|d|V15 S2
egg_galley|m|boat on barrels with an egg for a cabin|floats|a ferry for the late ones|f|d|A11 V9
cauldron_pair|c|two bathers in a cauldron, a rat on the rim|sit|find the water too cold|f|d|R17
egg_giant|m|rider in a hat on an egg shell with legs|crawls|the house that is also a creature|l|d|R16 V8
sword_fish|c|fish with a sabre|flies|duels with the frame|l|d|A3 V15
rat_nurse|c|rat in a shawl, one arm up|sits|holds a place for somebody|r|d|V9 R19
shield_knight|c|knight on all fours under a basket shield|crawls|somebody uses him as a table|r|d|R1 R17
ball_tumbler|c|ball with legs and a head below|stands on its head|rolls into the queue from behind|f|d|V9
galley_fish|m|galley made of a long fish with a tent|floats|goes down the river of fire on time|l|d|A11 R2
dog_crawler|c|long-eared one on all fours|crawls|begs at the queue|r|d|V9
fish_house|m|fish with a room under a painter's board, someone inside looks out|lies|the lid opens when we are near|r|d|R16 R21
moon_bird|c|bird in a cape with a moon and a harp wing|stands|goes round with the harp, nobody listens|l|d|V9 H1
knife_hat_crawler|c|lizard man in a peaked cap with a knife in it|crawls|the only one who hurries slowly|r|d|V9 R19
bed_puller|c|bent back in a coat without a head|walks, pulls|pulls the horizon or a rope|l|d|P10 R28
snail|c|snail|crawls|crosses the whole film once|l|d|R19
egg_cart|m|ape pushes an egg on wheels, a face looks out|walks, pushes|passes the queue on the left|r|d|K2 V9
crab_riders|c|two riders on a crab, one backwards|ride|the riders who look the other way|l|d|R4 K7
mirror_kisser|c|fat face with a ring in the mouth before a mirror with another face|creeps|the mirror is late by one second|l|d|P5 P7
egg_bird|c|bird hatches from an egg on legs|crawls|is not yet sure whether to come out|r|d|K2 Y11
face_gate|m|face of webbed skin, big enough for a gate|hangs|curtain of a stage in hell|f|d|Y15
jar_tower|m|tower of jars, baskets and mussels|stands|opens in its joints when the ground moves|f|d|V17
moon_shell|m|sickle-shaped boat with a house and a hatch|floats|the hatch shuts at the horn|r|d|A11 R27
tadpole_skull|c|bird-tadpole drinks from an apple|crawls|a small one for the corner|l|d|R17
face_handstand|c|a belly with a face stands on its hands|stands on its hands|looks sad only because he is upside down|f|d|A14
flute_crawler|c|bird head, arms, and a foot at the wrong end|crawls|goes in two directions|l|d|V9
bone_strider|c|horse skull on striding legs with a wooden shoe|walks|as runner on the ice, or on stilts over us|l|d|R11 V9
witch_goat|c|rider on a shaggy goat, arms out|rides|forward, backwards, forward|l|d|R4 K7
back_walker|c|four legs up and a face between|walks on its back|meets the ball with legs|f|d|V9
tortoise_walker|c|tortoise shell with boots at both ends|crawls|one pair of boots wants to go home|l|d|V9
moth_miser|c|moth-winged one hugs a basket of coins and a sack|sits|counts the falling stars|l|d|R26 P1
coin_pourer|c|bird face in a hood bends forward, hand out|walks|one of the queue, tells the one in front something|r|d|V9 Y15 R19
bowl_beggar|c|squatting one in a cap holds out a bowl|squats, arm out|a star falls into the bowl|l|d|R1 P2
purse_bum|c|a long sack on legs|walks, bent|walks backwards|f|d|V9
toad|c|toad, paws up|sits|surrenders before it is asked|f|d|S2
book_furnace|m|stove made of books with a saw in its hat|stands|burns only what nobody has read|f|d|K12
barrel_devils|c|two devils and somebody in a barrel|push|they put him in, he comes out behind|l|d|R17
bell_funnel|c|bell with a face like a funnel and a funnel for a hat|stands|rings when he shakes his head; is official enough for a small gate|r|d|A5 V9 Y15
fish_bat|c|fish head with bat wings and arms, an arrow through the nose|crawls|lands on the page and holds on to the edge|r|d|A9 A14
fish_grin|c|grinning fish, head down|falls|the one face in the stream that enjoys it|f|d|A3
rump_face|c|legs and a behind|bends|the view from the back row|f|d|K9
ladder_porter|c|one carries another on his shoulder|walks, carries|a child on the arm in the queue|l|d|V9 R19
dogs_bone|c|two dogs and one bone|pull|pull so long that the bone gets longer|f|d|V3 R24
egg_cutter|m|rider in a visor opens a giant egg with his hands|opens|looks in, shuts it again|r|d|K2
hair_head|c|giant head with arms, a wine glass in one hand|floats|drinks to us; looks the other way when we are near|l|d|Y6 K1
armour_car|m|cart built of armour, hands and a helmet full of smaller ones|rolls|the parade float|f|d|Y9 V9
jug_bird|c|jug that is a bird with fins|lies|a tool come alive|r|d|Y9
helm_beak|c|pair of beaked helmets with a face below|creeps|two of them, and only one knows it|l|d|Y9
knife_belly|c|one sticks a knife in his own hollow body, no blood|lies|locks himself with the knife|l|d|R17
frog_dance|c|fox-frog dances|dances|leads a round dance|l|d|V9
basket_fish|c|fish swims under a basket|swims|a fish with luggage|r|d|A10 R5
moth_dragon|c|two winged ones hold on to each other|wrestle|turn over and over through the air|r|d|A3
tub_head|c|bird's head from a shell like a leek|creeps|looks out, goes in|l|d|R17
nest_owl|c|fat owl-bird with an owl on its back|stands|the horned one on the eggs|f|d|Y3 Y11 R18 K2
knife_whale|m|big fish with a door, somebody's legs in the mouth and an arm out of the top (its knife is missing)|lies|somebody knocks at the door from inside|l|d|R17 A11
duck_pusher|c|one in a duck hood stretches out his arm|pushes|pushes the queue forward from behind|r|d|V9 Y15 R19 V8
hat_pusher|c|short one in a hat with a bundle, back to us|walks, pushes|in the queue with luggage|r|d|V9 Y15 R19 A9
rope_beast|c|bristly one on all fours reaches far forward|creeps|pulls the thread through the picture|r|d|K12 P10
nose_plank|c|long-nosed scream with two tails|leans|sees the horn|l|d|P7
giant_fish_head|m|giant head with a fish for a cap and a house in the mouth|lies|the inn of hell; smoke from the ear when it is full|r|d|R21 V17
barrel_rider|c|hatted man rides a barrel with a lance, somebody inside|rides|a tournament on the river|r|d|R2 A12
jug_man|c|man as a jug bent over, a knife in the belt, runs out|walks, bent|waters the burnt field|l|d|R5 Y9
globe_woman|c|woman under a burning globe, a fish in the hands|kneels, carries|carries the sun-cork home|f|d|S3 P10
moth_grinner|c|bristly grinner with moth wings|sits|sits beside us and looks where we look|f|d|K9
fish_dancer|c|small dancing fish with arms|dances|small filler for the round dance|l|d|A10
pumpkin_fort|m|pumpkin fortress with a lamp on top|stands|on the horizon|f|d|V17
donkey_page|c|ape on a donkey, one arm out|rides|shows the way, the donkey knows better|r|d|R4 K7
tent_boat|m|boat with a tent, an ape on deck|floats|a queen's boat without the queen|r|d|R2 A11
walking_tower|m|tower with sails, men and boats on the back of a water beast|swims|the largest machine: crosses the whole horizon|r|d|A11 R28
scythe_knight|c|man with a basket on his back leans on a great pole (the blade is not in the cut)|pushes a pole|ferryman of the river; with a broom head as sweeper|r|d|R24 P6 A2 R8
armour_fish|c|fish with armour and a sleeve|creeps|third of the fish on legs, nearly|r|d|A10 R5
flask_crane|c|crane, flask-bird and a dead frog in one knot|fight|unties itself when nobody looks|f|d|A3
spoon_bird|c|round bird on its back with a spoon beak|lies|plays dead until the horn is over|l|d|R1 K5
barrel_house|m|barrel house with a hand on the roof, two faces inside|stands|the hand waves|f|d|V8 K5
club_monk|c|tall one from behind, arms over the head|strikes|beats a carpet; beats the smoke out of the sun|r|d|P9 Y1
hump_reader|c|crouched one in a cloak|crouches|waits under his own cloak|r|d|R17
wing_ship|m|ship of the dead with black wing sails, full of people|sails|sails through the air upside down in the stream|l|l|A11 R2
mussel_choir|m|mussel boat full of singers with book, lute and grill|floats|the choir of the river of fire; stops at the horn with open mouths|r|d|R2 H5 R28'''
T+=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'idx_more.txt'),encoding='utf8').read() if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'idx_more.txt')) else ''
J={json.loads(l)['file']:json.loads(l) for l in open('research/sources/hell3.jsonl',encoding='utf8') if l.strip()}
for f in glob.glob('research/sources/*.jsonl'):
    for l in open(f,encoding='utf8'):
        if l.strip():
            try: d=json.loads(l); J.setdefault(d.get('file'),d)
            except Exception: pass
O=[]; seen=set(); F=dict(l='left',r='right',f='front'); G=dict(d='dark',l='light',a='any'); K=dict(c='creature',m='machine or building',p='prop')
for l in T.splitlines():
    if not l.strip(): continue
    n,k,what,pose,could,fc,gr,pl=l.split('|'); p=f'assets/cut/hell3/{n}.png'
    if not os.path.exists(p): print('MISSING',n); continue
    m=f'out/check/hell3_tmp/{n}.meta'; m=f'out/check/hell3_tmp/official_snout.meta' if n=='official_funnel' else m; M=json.load(open(m)); s=M['src']; d=J.get(s,{}); w,h=Image.open(p).size; seen.add(n)
    e=dict(file=p,name=n,source=s,page=d.get('page',''),title=d.get('title',''),creator=d.get('creator',''),holder=d.get('holder',''),license=d.get('license',''),tradition='Europe',kind=K[k],what=what,w=w,h=h,pose=pose,could=could,facing=F[fc],ground=G[gr],line_only=('print' in s),lifted=M.get('col',1.0),plan=pl.split())
    t=f'assets/cut/hell3/tint/{n}.png'
    if os.path.exists(t): e['tinted']=t
    if not d: print('NO SOURCE',n,s)
    O.append(e)
for f in glob.glob('assets/cut/hell3/*.png'):
    if os.path.basename(f)[:-4] not in seen: print('NOT IN TABLE',f)
json.dump(O,open('assets/cut/hell3/index.json','w',encoding='utf8',newline='\n'),indent=1,ensure_ascii=False); print(len(O),'pieces',sum(e['kind'][0]=='c' for e in O),'creatures',sum(e['kind'][0]=='m' for e in O),'machines',{e['license'] for e in O},sum(max(e['w'],e['h'])<300 for e in O),'under 300 px')
