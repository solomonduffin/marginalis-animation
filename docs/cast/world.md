# The world family: beings from outside Europe (s12, s17, s18)

Look at them: `out/frames/cast_world.jpg` (labelled sheet). `python render.py t_world --at 0.5,1.5,...,10.5` shows two puppets a page as rest, two acts and the lowered pose; 14 to 21 s is a small parade that stops and kneels; 21 to 26 s opens the screenfold.
Rebuild one: `.venv/Scripts/python.exe scenes/t_world/build.py oni` (needs the cut server). All coordinates in `build.py` are pixels of the source scan.
Each keeps its own art and its own page rim. Do not recolour one to match another.

    import sys; sys.path.insert(0,'scenes/t_world'); from moves import stride, flap, bow, look, tailwave, sunrays, Screenfold
    S.oni = Puppet(S,'assets/cut/cast/oni')
    S.oni.draw(x, groundY, 520, t=t, pose=stride('oni',step(t)), face=look(step(t)), seed=1, shadow=.4, rim=.4)

## The one thing they all do together (s12)
`q,f = bow(name,u)` with u from 0 to 1: they stop, sink, and at u > .35 the eyes are lowered. It works for all 22.

    q,f = bow('oni', smooth(prog(step(t),3.6,4.8))); S.oni.draw(x,y,520,t=t,pose=q,face=f,flip=True,seed=1)

**Turning away is a flip, then the bow.** There are no back views: these paintings do not have them. Turn each one with a flip on one step (squash .9 on that step) toward the Universal Form, then bow. Stagger the starts by 1 to 3 steps.
Walkers sink by joints. Those with no legs (angels, winged head, lantern, sun mask, simurgh) fold their wings, rays or hair and close their eyes.

## Motion helpers (`scenes/t_world/moves.py`)
- `stride(name,p,rate=1,amp=1)`: walk on the spot. Move x yourself. rake_dog hops, he has one free leg.
- `flap(name,p,rate=1,amp=1)`: persian_wings, both Ethiopian angels, simurgh, both elephants, tengu_toy. Add `y -= 18*sin(2*pi*p*rate)`.
- `tailwave(p)`: simurgh plumes, tips later than roots. Use `add(flap('simurgh',p,.7), tailwave(p))`.
- `sunrays(p)`: ripple of the gold mask's rays.
- `bow(name,u)`, `look(p)` (a slow glance about: left, right, up).
- `Screenfold(S).draw(x,y,h,u)`: see below.
- `ACT[name]` holds three ready poses with a face each; `SIZE[name]` is the factor that makes them look the same size as the others.

## The puppets
Angles are degrees, positive is clockwise on screen. "Faces" are for `face=`; `calm` is the untouched original. Height is the useful range in stage pixels; the upper end is where the scan runs out of detail.

### Japan, the night parade
| name | what | looks to | joints and useful range | faces | height |
|---|---|---|---|---|---|
| `oni` | red demon dressed as a praying monk, gong on his chest | front, feet to screen left | robe +-6, head +-10, jaw 0..6 or (6,0,26) to open, sleeve +-16, hand -25..30, legL legR +-15 | left right up shock down blink happy | 300-1100 |
| `red_one` | huge red round beast | left | body +-6, head +-10, legF legB +-22, tail +-24 | left right up shock down happy | 300-900 |
| `cloak_one` | someone or something under a green cloth, only claws show | left | body +-5, hood -24..12, clawL foot +-16, clawR -22..30, train +-14 | peek left right shock down | 300-1000 |
| `rake_dog` | bony crested creature with a rake, on one leg | right | body +-8 (carries arm, rake and raised knee), head -12..22, legR -38..12 | left right up shock down happy | 300-950 |
| `mask_lady` | Kyosai goblin with a white mask face and a drum | left | body +-5, head +-12, sleeve +-16, hand +-18, drum +-7, footL footR +-12 | left right up shock down happy | 300-950 |
| `tengu_toy` | tengu with a fan and a small toy | right | body +-6, head -8..40, toy +-12 (child of head), wing +-16, fan +-18, armR +-18, legR +-10, footL +-14 | left right up shock down happy | 300-950 |
| `nurikabe` | **the cheerful big one**: a soft white three-eyed wall of a beast | right | body +-3, head +-6, legL legR +-14, hind +-12 | left right up shock down blink happy | 300-800, very wide (3.5 : 2.2) |
| `lantern` | Hokusai's torn paper lantern ghost, floats, no legs | right | body +-12, hair +-14 (the loose lock on the right) | left right up shock down happy | 300-950 |

### Iran, Central Asia, Ottoman Turkey
| name | what | looks to | joints and useful range | faces | height |
|---|---|---|---|---|---|
| `div` | demon in the manner of Siyah Qalam; his chains are taken off, the collar stays | three-quarter left | torso +-4, head +-10, skirt +-6, legL legR +-14 | calm2 left right up shock down happy | 300-1100 |
| `simurgh` | the great bird with long waving plumes; (x,y) is the middle of the body | left, flying level (24 to 44 degrees flatter than on the page) | body +-10, head -11..10, wingL wingR +-28, legs +-6, tailA tailC +-10, tailB +-12, tailA2 tailC2 +-20 | left shock down | 250-900 body box; wingspan and tail about 1.5 x that |
| `persian_wings` | crowned head with a collar and two long wings | front | head +-6, wingL -22..18, wingR -18..22, tipL tipR +-24 | left right up shock down | 150-550, three times as wide |
| `elephant_blue`, `elephant_pink` | two winged elephant-headed men | blue right, pink left | torso +-5 (kneel 20), head +-12, trunk +-30, armA armB +-26, wingA wingB +-18 (blue: always both the same way), legL legR +-20 | shock up down happy, blue also right, pink also left | 300-950 |

### Mesoamerica
| name | what | looks to | joints and useful range | faces | height |
|---|---|---|---|---|---|
| `lord_plain`, `lord_jaguar`, `lord_feather` | three Mixtec lords with shield, darts and great headdress | left | torso +-4 (kneel -10), head +-10, shield +-12, armR +-15, apron +-8, legL legR +-16 | left up right shock down | 300-950 |
| `borgia_earth` | frontal god in a jaguar skin with raised hands and a belt of day signs | front | torso +-4, head +-7, armL -46..14, armR -14..46, legL legR +-10 | left right up shock down | **200-600 only** (small scan) |
| `screenfold` | five pages of a folded book, see below | | | | panel height 200-900 |

### Ethiopia
| name | what | looks to | joints and useful range | faces | height |
|---|---|---|---|---|---|
| `ethiopian_green` | angel, only head and green-gold wings | front | head +-6, wingL -30..16, wingR -16..30, tipL tipR +-26 | fwd left right up wide shock down blink | 200-900 |
| `ethiopian_halo` | angel with a yellow halo and red and green wings | front | same | same | 200-850 |

(x,y) is the bottom of the neck. One wing of each is a mirror of the other, because the page showed only one whole wing.

### The Andes
| name | what | looks to | joints and useful range | faces | height |
|---|---|---|---|---|---|
| `nasca_dancer` | Nasca masked being from a painted procession cloth | right | torso +-5, head +-12, armL armR +-20, legL legR +-14, tail +-10, tailtip +-18 | left right up shock down | 300-1000 |
| `paracas_flyer` | embroidered Paracas being with a staff and a fish | front | torso +-4, head +-8, armR armL +-12, fish +-14, legL legR +-14 (kneel 46) | left right up shock down | 300-1000 |
| `nasca_sun` | hammered gold mask with 18 snake rays `ray00`..`ray17` | front | rays +-22 | left right up down (no shock) | 200-1000 |

## The screenfold
    S.fold = Screenfold(S)                      # in setup
    S.fold.draw(-840,-165,330, prog(step(t),t0,t0+4))   # top left corner, panel height, 0 shut .. 1 open flat
Panels open one after another to the right with alternating folds, and stay slightly zigzag when open. Single panels: `assets/cut/cast/screenfold/p0.png` .. `p4.png` (1000 x 960, Borgia pages 71, 56, 53, 10, 30: not in page order).

## Sources and licences (credit these)
| puppet | file in research/raw | work | licence |
|---|---|---|---|
| oni | asia/otsue_oni_a.jpg | Demon Reciting Buddhist Prayers, Minneapolis Institute of Art | Public domain |
| red_one, cloak_one, rake_dog | asia/night_parade_mia.jpg | Night Parade of One Hundred Demons, Minneapolis | Public domain |
| mask_lady | asia/kyosai_goblins_aic.jpg | Kawanabe Kyosai, Art Institute of Chicago | CC0 |
| tengu_toy | asia/tengu_mia.jpg | Tengu, Minneapolis | Public domain |
| nurikabe | asia/bakemono_nurikabe.jpg | Bakemono no e, this one page | Public domain |
| lantern | asia/hokusai_lantern_oiwa.jpg | Hokusai, One Hundred Ghost Stories | CC0 |
| div | asia/siyah_demon_chains.jpg | Demon in chains, Cleveland 1982.63 | CC0 |
| simurgh | asia/simurgh_rustam_birth.jpg | The simurgh arrives at the birth of Rustam | Public domain |
| persian_wings, both elephants | asia/w659_winged_head_bull.jpg, w659_elephant_men.jpg | Ottoman Turkish copy of Qazwini's Wonders of Creation, Walters W.659 | **CC BY-NC-SA 3.0: name the Walters Art Museum in the credits** |
| three lords | africa_americas/nuttall_75.png | Codex Zouche-Nuttall p. 75, the 1902 facsimile | Public domain |
| borgia_earth, screenfold | africa_americas/borgia_*.jpg | Codex Borgia, facsimile pages | Public domain |
| both angels | africa_americas/w835_michael_*.jpg | Homiliary on the Archangel Michael, Walters W.835 | CC0 |
| nasca_dancer | africa_americas/nasca_procession_cloth.jpg | Cleveland 1940.530 | CC0 |
| nasca_sun | africa_americas/nasca_sun_mask.jpg | Cleveland 1957.26 | CC0 |
| paracas_flyer | africa_americas/paracas_figure_blue.jpg | Metropolitan Museum 308077 | CC0 |

**Do not use for pixels:** the `vindob_*` codex files and the other Bakemono no e pages. They are CC BY-SA, which does not fit this film's licence; `fetch.py` marks them reference only.

## For the s12 builder: Universal Form paintings (not made into puppets)
- `research/raw/asia/vishvarupa_mia.jpg`, 6325 x 7866, Public domain, Minneapolis. Superb.
- `research/raw/asia/vishvarupa_bilaspur.jpg`, 1848 x 3000, CC0, National Museum of Asian Art.

## Honest notes
**Strongest:** simurgh, oni, nurikabe, lantern, the three lords, both Ethiopian angels, nasca_sun. Use these near the camera.
**Weaker, keep them mid-size or in the crowd:**
- `nurikabe` has a painted mouth that turns down. He is cheerful by his bulk, his wag and `face='happy'` (laughing eyes); the mouth never smiles.
- `mask_lady` is pale and nearly the colour of the vellum. Give her shadow .5 or a darker ground.
- `div` has small dark eyes: his glances only read above about 600 px. His arms stay behind his back, as painted, although the chains are gone.
- `borgia_earth` comes from a 590 px drawing. Never above 600 px.
- `rake_dog` is one piece except for the head and one leg, so he hops; he cannot swing the rake.
- `lord_*` in the kneel: some scraps of cloth and strap show at the hip. Put someone's shoulder in front, or keep u at .7. Small ones do not show it.
- `elephant_*`: pen strokes at the neck stick out a little when torso passes 12.
- `red_one` and `paracas_flyer` lower themselves only a little: their legs are short.
- Angels, winged head, lantern and sun mask cannot kneel. They fold and close their eyes.
**Missing:** the umbrella spirit (its host refused the download again and again), tools with legs, and any Mughal animal. The Qazwini figures are from an Ottoman Turkish copy, not a Persian one.
**Left out on purpose:** the trophy heads the Nasca figure carries on the cloth, and the demon's chains.
Seams where a cut runs through a plain area (red_one, cloak_one, elephants) are melted with `fade()` in `scenes/t_world/lib.py`; `build.py` does it by itself after each build.

## One line each, ready to copy

    p = step(t)
    S.oni.draw(x,y,520,t=t,pose=stride('oni',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.red_one.draw(x,y,520,t=t,pose=stride('red_one',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.cloak_one.draw(x,y,520,t=t,pose=stride('cloak_one',p),face=look(p,('peek','calm','left','calm','right','calm')),seed=1,shadow=.4,rim=.4)
    S.div.draw(x,y,520,t=t,pose=stride('div',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.persian_wings.draw(x,y,260,t=t,pose=flap('persian_wings',p,.8),face=look(p),seed=1,shadow=.4,rim=.4)
    S.elephant_blue.draw(x,y,520,t=t,pose=stride('elephant_blue',p),face=look(p,('calm','up','calm','right')),seed=1,shadow=.4,rim=.4)
    S.elephant_pink.draw(x,y,520,t=t,pose=stride('elephant_pink',p),face=look(p,('calm','up','calm','left')),seed=1,shadow=.4,rim=.4)
    S.lord_plain.draw(x,y,520,t=t,pose=stride('lord_plain',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.lord_jaguar.draw(x,y,520,t=t,pose=stride('lord_jaguar',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.lord_feather.draw(x,y,520,t=t,pose=stride('lord_feather',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.nasca_dancer.draw(x,y,520,t=t,pose=stride('nasca_dancer',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.ethiopian_green.draw(x,y,380,t=t,pose=flap('ethiopian_green',p,.8),face=look(p),seed=1,shadow=.4,rim=.4)
    S.ethiopian_halo.draw(x,y,360,t=t,pose=flap('ethiopian_halo',p,.8),face=look(p),seed=1,shadow=.4,rim=.4)
    S.mask_lady.draw(x,y,520,t=t,pose=stride('mask_lady',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.tengu_toy.draw(x,y,520,t=t,pose=stride('tengu_toy',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.rake_dog.draw(x,y,520,t=t,pose=stride('rake_dog',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.paracas_flyer.draw(x,y,520,t=t,pose=stride('paracas_flyer',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.nasca_sun.draw(x,y,420,t=t,pose=sunrays(p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.nurikabe.draw(x,y,330,t=t,pose=stride('nurikabe',p),face=look(p),seed=1,shadow=.4,rim=.4)
    S.simurgh.draw(x,y,390,t=t,pose=add(flap('simurgh',p,.7),tailwave(p)),face='left',seed=1,shadow=.4,rim=.4)
    S.lantern.draw(x,y,470,t=t,pose=dict(body=5*math.sin(p*2),hair=9*math.sin(p*2-.8)),face=look(p),seed=1,shadow=.4,rim=.4)
    S.borgia_earth.draw(x,y,480,t=t,pose=stride('borgia_earth',p),face=look(p),seed=1,shadow=.4,rim=.4)
