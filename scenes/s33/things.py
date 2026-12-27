"""What stands in the valley and is read, in this order. Feet on the picture in 1920 x 1080; h = height there. pic = its place in the dot atlas, y = distance of the leaf that takes it (near = a large leaf), roll = how the leaf leans."""
K='assets/cut/'
def O(n,f,x,y,h,ar,pic,d,roll,flip=0,tint=(1,1,1)): return dict(n=n,f=f,x=float(x),y=float(y),h=float(h),ar=ar,pic=pic,d=d,roll=roll,flip=flip,tint=tint)
TREE=O('maytree',K+'s06/maytree.png',760,846,400,553/762,3,19.,6.,tint=(1.12,1.12,1.0)); SHEEP=O('sheep',K+'s02/sheep1.png',1090,905,132,466/302,4,23.5,-5.)
FAST=[O('flora',K+'s02/tree_flora3.png',1610,846,390,604/1027,7,21.,4.,tint=(1.1,1.1,1.)),
      O('round',K+'s15/p_tree_round.png',1010,700,150,505/423,3,27.,-6.),
      O('stone',K+'plates5',1330,800,300,522/800,7,24.,5.),
      O('cow',K+'s02/cow1.png',1360,962,122,445/214,9,22.5,-6.,tint=(1.3,1.25,1.2)),
      O('pig',K+'s02/pig0.png',840,985,105,331/221,8,26.,5.,tint=(1.2,1.1,1.1)),
      O('horse',K+'s02/whitehorse.png',1735,985,250,1266/1386,10,22.,4.,flip=1),
      O('house',K+'s15/p_house.png',1200,722,205,880/762,5,20.,-5.),
      O('chapel',K+'s05/chapel.png',1810,742,300,617/1150,11,21.,4.),
      O('castle','assets/plates/s33/castle.png',1500,668,330,1295/965,6,14.2,-3.)]
FAST[2]['f']='assets/plates/s05/tree.png'; FAST[7]['f']='assets/plates/s33/chapel.png'
ALL=[TREE,SHEEP]+FAST
