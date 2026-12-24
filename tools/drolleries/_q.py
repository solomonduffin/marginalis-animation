import prev,sys
sys.path.insert(0,'scenes/t_drolleries'); import moves as dm
A=[('snail_knight',330,{},'calm',False),('snail_knight',330,dm.charge(1.1),'angry',False),('snail_knight',330,dict(neck=12,head=10,rider=8,lance=6),'shock',False),('rabbit_spear',330,{},'us',False),('rabbit_spear',330,dict(armR=-12,legL=10),'front',False),('snail',250,dm.snail_hide(1),'blink',False),('rabbit_horn',330,{},'calm',False),('rabbit_horn',330,dm.play(.1,'rabbit_horn'),'happy',False),('rabbit',330,dict(armR=12),'front',False),('pig',360,{},'calm',False),('pig',360,dm.play(.1,'pig'),'us',False),('cat',360,dm.play(.1,'cat'),'us',False)]
prev.show('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/q.jpg',A,(720,520),3)
