import runpy,os; H=os.path.dirname(os.path.abspath(__file__)); b3=runpy.run_path(H+'/b3.py')['B']; b4=runpy.run_path(H+'/b4.py')['B']
B=dict(coin_pourer=b3['coin_pourer'],mirror_kisser=b3['mirror_kisser'],egg_cutter={**b4['egg_cutter'],'sub':[[[60,60],[430,60],[400,95],[255,140],[245,360],[210,640],[60,840]]]})
