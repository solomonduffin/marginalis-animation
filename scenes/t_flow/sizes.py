"""how large may each family be? One figure at 250, 500, 1000 px. t = family"""
from kit import *
from kit.flow import *
DUR=99.; FAM=['cn_table_head','in_pink_asura','cloth_dragger','kk_drum_fish','div_akvan_bed','sq_red_cap','tr_jinn_green','hs_beak_warder','ear_arrow','knife_knight','bed_puller','fish_grin','porter_block','egg_frog','skate_letter','vigne_wing','flute_crawler','split_belly_fish','ar_jinn_hare','sq_saw_left','sk_walker','jp_small_oni','beast_blue','rat_nurse']
def setup(S): pass
def draw(S,t):
    n=FAM[int(t)]; S.shader('vec4 image(vec2 p){ return vec4(vec3(.30,.17,.10)*(.7+.5*fbm(p*3.)),1.); }'); L=night()
    one(S,t,n,-760,300,250,light=L); one(S,t,n,-370,440,500,light=L); one(S,t,n,420,530,1000,light=L)
