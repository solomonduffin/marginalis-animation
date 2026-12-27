"""Moving test of kit/gags.py: six small places, every running joke in its three states and its ending.
python render.py t_gags --scene scenes/t_gags/reel.py --preview     -> research/pass3/img/gags_test.mp4"""
from kit import *
from kit import gags as G
from kit.page import thread
L=7.; DUR=42.0
def setup(S): G.setup(S); S.V=S.tex('assets/plates/s18/vellum_healed.png')
def ground(S,y,z=0): S.sprite('assets/plates/s11/ground.png',0,y,w=2300,anchor=(.5,0),z=z)
def street(S,t):          # before the chaos: V1 V3 V7 V8 V12
    S.sprite('assets/plates/s11/sky_day.png',0,-120,w=2100); G.sun(S,330,-350,170,t,'hide' if t>1.5 else 'up',u=(t-1.5)/1.5); S.sprite('assets/plates/s11/middle.png',-330,230,h=700,anchor=(.5,1)); ground(S,150)
    k=prog(t,.3,5.5)**1.4*3; W=[(-496,-400),(-478,-335),(-395,-222),(-300,-150)]; i=min(2,int(k)); x,y=[lerp(a,b,k-i) for a,b in zip(W[i],W[i+1])]; tip=(-511,-455)          # down the roof of the tower; the scarf stays round the point
    G.wound(S,[(-511,-385),(-511,-440)],(17,7),20,3,1,t); G.knitter(S,x,y,86,t,'slide',rot=26,line=[(x-24,y-50),(lerp(x,tip[0],.5)+8,lerp(y,tip[1],.5)-16),(tip[0]+6,tip[1]+40)],rows=3+70*(k/3))
    h=G.house(S,560,300,470)['hole']; u=prog(t,.8,3.6); G.cloth(S,820-G.cloth_x(t,.9,46),330,150,t,'walk',flip=True)
    if t<3.6: G.door(S,h[0]-74,h[1]+118,158,t,'lift',u=u)
    else: G.door(S,h[0]-74-(t-3.6)*110,h[1]+118+min(1,t-3.6)*30,158,t,'carry',flip=True)
    G.goose(S,-560,400,190,t,'hiss' if 3.<t<5.5 else 'graze'); G.queue(S,[(-60,470),(500,452),(980,478)],116,t,'stand',move=prog(t,2,2.8)+prog(t,5,5.8)); G.official(S,-150,480,170,t,'count')
def river(S,t):          # A10 R5 S1 Y10 X9
    S.sprite('assets/plates/s11/sky_day.png',0,-120,w=2100); S.sprite('assets/plates/s11/town.png',500,130,h=560,anchor=(.5,1)); ground(S,60); S.sprite('assets/plates/s05/sky.png',0,330,w=2300,h=None,crop=(0,.35,1,.8),tint=(.75,.85,.8))
    q=G.washing(S,(-900,-170),(-330,-190),150,t,'robe sheet imp shirt'); G.washerman(S,-250,140,250,t,'feel' if t<4 else 'take',flip=True); G.umbrella(S,860,170,230,t,'feel' if t<3 else 'dry' if t<5 else 'hop',flip=True)
    if t<2.2: G.fish(S,140,200,200,t,'toe')
    elif t<4.2: G.fish(S,140,200,200,t,'pour',u=(t-2.2)/2)
    else: G.fish(S,300+(t-4.2)*70,300,190,t,'sit',water=(.2,.38,.62))
    G.goose(S,-520+t*95,440,170,t,'family',water=(.2,.38,.62)); G.child(S,560,150,150,t,'stand' if t<3.5 else 'turned')
def hell(S): S.sprite('assets/plates/hell3/sky.jpg',0,-60,w=2300,bright=1.25); S.sprite('assets/plates/hell3/far.png',0,-60,w=2300,anchor=(.5,.2),bright=1.6)
def flight(S,t):          # A6 R4 Y14 R16 A3 K4
    hell(S); S.sprite('assets/plates/hell3/mid_rock.png',-560,260,h=560,anchor=(.5,1),bright=1.5); S.sprite('assets/plates/s05/ground.png',0,130,w=3600,anchor=(.5,0),tint=(.50,.34,.24)); S.sprite('assets/plates/s05/ground.png',300,330,w=4200,anchor=(.5,0),tint=(.42,.27,.19))
    G.knitter(S,760-t*150,-250-40*t,130,t,'fly',wind=(1.,.25),rows=40,flip=True); G.umbrella(S,-560,-700+((t*330)%1500),240,t,'drop' if t<4.5 else 'fly'); G.card(S,250+60*np.sin(t*2),-560+t*150,90,t)
    G.sow(S,-1200+t*330,150,190,t,'run',riders=1 if t<3.5 else 2); G.door(S,-900+t*250,330,210,t,'run'); q=1100-t*230; G.goose(S,q+190,455,200,t,'run',flip=True); a=np.sin(step(t)*16); S.sprite(G.A+'queue/q13.png',q-60,455-abs(a)*14,h=92,flip=True,rot=-8+6*a,anchor=(.5,1),**G._fx(92,{}))
def rock(S,t):          # A7 R13 R17 R21 Y3 Y11 K6
    hell(S); S.sprite('assets/plates/hell3/mid_rock.png',-640,190,h=560,anchor=(.5,1),bright=1.6); S.sprite('assets/plates/s05/ground.png',0,130,w=3600,anchor=(.5,0),tint=(.50,.34,.24)); S.sprite('assets/plates/s05/ground.png',300,330,w=4200,anchor=(.5,0),tint=(.42,.27,.19)); G.rabbits(S,-690,90,200,t,'play' if t<3 else 'look' if t<4.6 else 'curtain',u=(t-4.6)/1.2)
    L_=[(-560,250),(-300,215),(40,232),(330,205)]; G.queue(S,L_,120,t,'stand' if t<5 else 'turn',u=(t-5)/2,move=prog(t,1.5,2.5),shoes=2); G.official(S,-650,262,170,t,'shoes' if 1.3<t<2.7 else 'count' if t<5 else 'point',u=None if t>2.7 else (t-1.3)/1.3)
    G.longneck(S,860,440,300,t,'shiver',flip=True); G.knitter(S,560,400,150,t,'hold',rows=22); G.painter(S,-820,500,270,t,'chin' if 2<t<4 else 'paint','sitter',sitter=1.05)
    G.nest(S,760,150,210,t,'ark'); G.nest(S,30,500,150,t,'eggs'); G.doorpiece(S,310,500,230,t,eye=min(1,max(0,t-2)))
def page(S,x=0): S.sprite(S.V,x,0,w=2100)
def mend(S,t):          # P3 K2 K3 K7 K11 P12 K10
    page(S); pts=[(-960+i*120,-40+30*np.sin(i*1.3)) for i in range(17)]; n=int(2+prog(t,0,7)*15); thread(S,pts[:n],width=9)
    F=S.__dict__.setdefault('F_',None) or Puppet(S,'assets/cut/fool/motley'); S.F_=F; q=dict(armR=-30+2*np.sin(step(t)*3)); M=F.draw(660,-60,400,t=t,pose=q,flip=False); cuff=F.point(M,'foreR',*F.parts['handR']['at']) if 'handR' in F.parts and 'at' in F.parts['handR'] else (560,-230)
    if t<2.2: G.knitter(S,250,-150,210,t,'empty',rows=0)
    else: G.knitter(S,250,-150,210,t,'pull',to=cuff,rows=6+(t-2.2)*4)
    S.sprite(G.A+'post.png',250,-20,h=130,anchor=(.5,1),sx=2.4); G.broom(S,-620,-60 if 0 else 420,260,t,'left' if t<1 else 'right' if t<1.8 else 'under',u=(t-1.8)/3.6)
    G.nest(S,-60,420,120,t,'crack',u=min(1,(t-1)/3)); G.sow(S,-420,-190,170,t,'turn',u=t/5); G.cloth(S,330,430,250,t,'lift',u=t/2) if t<3 else G.cloth(S,330,430,250,t,'sink',u=(t-3.3)/2.4); G.child(S,740,440,300,t,'near',flip=True)
def last(S,t):          # the endings
    page(S); vine=[(-960,-250),(-600,-300),(-250,-255),(150,-300),(560,-250),(960,-290)]; thread(S,vine,width=9); G.sun(S,-740,-400,150,t,'crooked'); G.washing(S,(130,-290),(700,-275),130,t,'cloth imp sheet'); G.washerman(S,770,-90,200,t,'hang',flip=True); G.nest(S,-420,-275,190,t,'house'); G.rider(S,-60,-270,120,t,'vine')
    y=330; G.longneck(S,-800,y,280,t,'warm',scarf=min(1,.25+t/4)); G.knitter(S,-610,y-70,120,t,'lap',flip=True); G.doorpiece(S,40,y,230,t,rot=-9,open=0 if t<2 else .5*prog(t,2,2.6)); G.queue(S,[(150,y+20),(620,y+10),(940,y+24)],110,t,'walk',v=70); G.official(S,-100,y+30,165,t,'roll' if t>2 else 'stand',u=(t-2)/4)
    G.umbrella(S,-330,y,190,t,'open' if t<2 else 'hold',u=(t-.4)/1.); G.fish(S,-330,480,70,t,'bucket'); G.goose(S,480+t*20,480,120,t,'family',water=None); G.painter(S,-760,-50,170,t,'look','healed'); G.rabbits(S,560,190,150,t,'play')
SHOTS=[street,river,flight,rock,mend,last]
def draw(S,t):
    i=min(5,int(t/L)); u=t-i*L; S.camera(-10+u*3,0,0,1.+.004*u); SHOTS[i](S,u); S.post.update(bloom=.2,vig=.15)
