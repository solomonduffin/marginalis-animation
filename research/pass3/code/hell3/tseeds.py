import re
RAW='''beak_official .5 .08 red .66 .2 flesh .25 .52 olive .3 .42 pale .5 .62 olive .74 .5 rust .53 .87 red .6 .95 umber .88 .42 pale .42 .3 olive .15 .8 umber
fish_walker .5 .35 green .33 .5 pale .35 .75 flesh .78 .8 flesh .3 .95 red .35 .1 grey .9 .78 green .07 .5 green .6 .68 green
fish_ladder .3 .2 grey .08 .75 grey .55 .07 grey .5 .52 red .8 .38 red .5 .68 olive .6 .8 olive .4 .92 umber .6 .95 umber .55 .25 flesh
fish_flying .3 .3 rust .7 .3 rust .6 .72 pale .32 .87 blue .12 .6 red .55 .4 rust
knife_knight .42 .1 grey .22 .22 grey .27 .6 red .1 .35 umber .25 .38 umber .65 .25 bone .9 .2 bone .42 .45 ochre .3 .72 pale .42 .72 pale .07 .85 umber .33 .95 umber
hood_drinker .68 .14 bone .25 .07 rust .3 .25 plum .7 .35 plum .5 .7 plum .15 .6 umber .27 .93 flesh .6 .97 umber .85 .45 umber
giantess_barrel .6 .1 umber .68 .17 flesh .4 .25 bone .38 .42 red .15 .6 olive .35 .7 olive .93 .37 rust .5 .42 bone .15 .95 flesh .7 .38 red
windmill_head .45 .6 flesh .4 .3 ochre .15 .15 pale .85 .15 pale .85 .72 pale .45 .88 flesh .66 .1 rust .45 .4 ochre
egg_giant .3 .58 pale .75 .6 pale .4 .2 red .5 .04 umber .6 .58 flesh .35 .85 flesh .75 .85 flesh .25 .92 flesh .1 .4 pale .25 .33 umber
crank_crawler .6 .32 ochre .33 .5 flesh .6 .07 rust .55 .82 flesh .85 .75 umber .22 .8 flesh .65 .58 red
knife_hat_crawler .8 .25 red .9 .55 flesh .6 .45 olive .3 .4 olive .75 .8 flesh .45 .3 olive .95 .85 flesh
moth_miser .3 .2 blue .85 .6 blue .6 .22 ochre .15 .7 pale .35 .75 umber .62 .5 red .25 .45 red .45 .62 ochre .7 .7 red .3 .62 pale
bone_strider .15 .12 bone .35 .28 flesh .55 .3 flesh .65 .6 red .45 .55 red .35 .8 flesh .8 .85 umber .9 .95 umber .75 .7 grey
snail .5 .4 ochre .3 .9 olive .9 .35 olive .25 .55 ochre
bowl_beggar .55 .1 red .65 .4 olive .35 .55 flesh .6 .72 flesh .92 .5 umber .1 .35 rust .47 .28 flesh .65 .95 umber .75 .6 olive
fish_bat .5 .45 rust .2 .4 olive .8 .3 olive .3 .82 flesh .82 .65 flesh .65 .62 red .5 .2 rust
hair_head .5 .45 flesh .7 .15 rust .88 .5 rust .42 .68 flesh .25 .2 flesh .87 .75 flesh .06 .25 green .6 .2 rust
duck_pusher .4 .12 red .3 .5 red .7 .42 pale .4 .8 olive .35 .95 umber .15 .6 red
hat_pusher .5 .1 ochre .4 .4 blue .85 .3 umber .6 .68 pale .15 .9 umber .8 .95 umber .2 .7 red .2 .55 blue
mace_howler .12 .5 red .5 .45 grey .6 .55 grey .2 .85 flesh .95 .5 red .4 .25 flesh .75 .3 flesh .7 .85 umber .6 .4 flesh
jug_man .5 .4 ochre .1 .6 umber .3 .4 flesh .6 .75 red .75 .85 red .95 .2 ochre .35 .15 ochre .05 .2 red
moth_grinner .2 .15 blue .9 .3 blue .65 .2 rust .5 .4 flesh .4 .65 flesh .7 .8 umber .65 .7 flesh .8 .2 rust'''
SEEDS={}
for l in RAW.splitlines(): n,*r=l.split(); SEEDS[n]=[(float(r[i]),float(r[i+1]),r[i+2]) for i in range(0,len(r),3)]
