import prev,sys
sys.path.insert(0,'scenes/t_drolleries'); import moves as dm
from kit.motion import add
A=[('rabbit',270,dm.hop(i/8),'us',False) for i in range(6)]+[('snail',170,dm.snail_crawl(i*.37),'patient',False) for i in range(6)]+[('wolf',300,dm.beast_walk(i/8),'smug',False) for i in range(6)]+[('hellmouth',300,add(dm.trot(i/8),dm.chomp(i/8)),'angry',False) for i in range(6)]+[('sheep',300,dm.play(i/8,'sheep'),'calm',False) for i in range(6)]+[('cat',300,dm.play(i/8,'cat'),'us',False) for i in range(6)]
prev.show('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/puppets_drol/m.jpg',A,(420,400),6)
