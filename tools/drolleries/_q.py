import prev,sys
sys.path.insert(0,'scenes/t_drolleries'); import moves as dm
A=[('snail',330,{},'calm',False),('snail',330,dict(neck=14,head=10),'patient',False),('snail',330,dict(neck=-14,head=-12,shell=-4),'shock',False),('snail',330,dm.snail_hide(1),'blink',False),('snail',330,dm.snail_crawl(1.1),'us',False),('rabbit_spear',330,{},'us',False),('rabbit_spear',330,dict(armR=-12,legL=10),'front',False),('rabbit_horn',330,{},'calm',False),('rabbit_horn',330,dm.play(.1,'rabbit_horn'),'happy',False),('pig',360,{},'calm',False),('pig',360,dm.play(.1,'pig'),'us',False),('elephant',360,dict(armR=12,legL=-14,legR=12),'happy',False)]
prev.show('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/q.jpg',A,(720,440),3)
