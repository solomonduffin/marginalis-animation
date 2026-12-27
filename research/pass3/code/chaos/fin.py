from PIL import Image
for i,t in enumerate(('0.50','1.50','2.50'),1): Image.open(f'out/check/chaos/chaos_{t}.png').convert('RGB').resize((1280,720),Image.LANCZOS).save(f'research/pass3/img/chaos_{i}.jpg',quality=90)
p='research/pass3/chaos.md'; s=open(p,encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
R("Counted by eye on half-second frames: figures and events.","Counted by eye on frames one second apart, so figures and events are close, not exact.")
R("| 21 % | 12 % | 3 to 5 | |","| 21 % | 12 % | 1 to 6 | |")
R("| 0 % | 2 to 7 | 1.5 s |","| 0 % | 2 while the five guests come, up to 6 with the band | 1.5 s |")
R("| **25 %** | 1 to 8 | 2.5 to 3 s |","| **25 %** | 0 to 6 | 2.5 s |")
R("| 21 % | 6 to 9, nearly all standing | 2 to 3 s |","| 21 % | wide about 9, nearly all standing; near 2 to 4 | 2.5 s |")
R("| 22 % | 3 to 5, standing | 2 to 3 s |","| 22 % | 2 to 5, standing | 2 s |")
R("The largest shake of the picture in s09 and s10 is about 12 pixels (0.6 % of the width).","The largest shakes in the code are 16 pixels (the burst, s10) and 20 (hell's mouth lands, s25), about 1 % of the width, and they die within half a second.")
R("Four people lose their caps and one tree is pulled out.","People lose their caps, a tree is pulled out, a statue is eaten.")
R("| hits | up to 12 px |","| hits | up to 16 to 20 px |")
R("stays; hit and shake three times as strong","stays; hit and shake at least twice as strong, and held longer")
R("The plan is about three times as much as today.","The plan is about twice as much as today, and more often.")
R("The museum also has six close photographs of parts, 4000 x 3000 each (files DP-1207-003 and -005 to -009): two to four times finer than our file. These make the flight of B possible.","The museum also has six more photographs, about 4000 x 3000 each (files DP-1207-003 and -005 to -009). I read their sizes, not their contents; if they are close views of parts, as it seems, they are finer than our file and make the flight of B possible. Look at them first.")
R("Order of getting:** Met close views","Order of getting:** the further Met photographs")
R("- Not settled, the catalogue's search was overloaded: Bosch's St Anthony triptych in Lisbon, Bouts' Fall of the Damned in Lille, the","- Fall of the Damned, Dieric Bouts, Lille: 3132 x 4794 photograph, **CC BY 3.0** (the photographer must be named): [page](https://commons.wikimedia.org/wiki/File:Dirk_bouts,_caduta_dei_dannati_(inferno),_1450_ca._01.jpg), and four more of the same series. Naked bodies; the devils are good.\n- Not settled, the catalogue's search was overloaded: Bosch's St Anthony triptych in Lisbon, the")
R("burning hail, dragon-devil, seven frightened people in colour","burning hail, dragon-devil, frightened people in colour")
R("(about 45 more devils and beasts)","(roughly 45 more devils and beasts, counted by eye)")
R('See the section at the end, "What the stills show".','''Rough: put together from numbers, with quick cuts, in `out/check/chaos/scene.py`. They show density and light, not acting.

**`img/chaos_1.jpg`, C, hell swallows the valley.** The Bosch panorama from the Met (lifted) as the land, the valley of s02 torn in two and burning, about 150 small devils out of the hole in a river to the right and down, the Fool against the cold light, people running.
- Works: the lights. One finds him at once although he is only a quarter of the height; cold hole against warm hell is the rule that carries everything. The hollow giant is a landmark. The river of devils gives a direction.
- Does not work yet: the valley lies ON hell like two torn postcards; it does not crease, sink or break, and that is the whole idea of the scene. It needs the mesh. The devils in the river are too small to frighten and only six different ones. The runners stand in a row, evenly spaced, and look worried rather than hunted. The devil who carries off the woman thinks, he does not grab. His tower has a cut-off lower edge. Smoke covers the lower right corner badly.
- The small naked figures near the giant's house and on the bell are painted out roughly; a few specks remain in the giant's mouth and must go too.

**`img/chaos_2.jpg`, A, the burst.** Five rings of bodies out of the white middle, near ones cut by the frame.
- Works best of the three. The depth from tiny black shapes to giant heads gives WOAH even as a still, and it is almost all old material.
- Does not work yet: it is NOT the Bosch look, it is our old cast in front of our old hole; it needs new hybrids and fire coming through. The rings are too regular, like a clock face. The near ones do not fly, they are standing puppets that were turned (the brown one sleeps with closed eyes). He stretches his arms and does not clearly say stop: no hand with a palm exists for the crowned Fool in this view.

**`img/chaos_3.jpg`, D, threshing day.** The yard of s23 under fire, the painted head of Bles through the floor, the two threshers at their work.
- Works: the picture is funny and terrible at once, and one understands it without the film. The two men who simply go on threshing are the joke.
- Does not work yet: the head sits in FRONT of the floor, not in it; the ring of earth is too small. The scan of the head is only 626 pixels wide and is soft at this size: a finer scan or a repainting is needed. Buildings are hardly to be recognised, because the brown lies too evenly over everything; the yard should stay in its own colours for the first seconds. The men need frightened faces. The devils at the sides stand about.

**What all three say together:** density is easy, the engine does it. Missing are (1) hybrids in the manner of Bosch, 30 to 40 cuts; (2) devils that grab, carry, fly and run instead of standing; (3) land that breaks.''')
R("\nSHOWN\n","\n")
open(p,'w',encoding='utf-8').write(s)
