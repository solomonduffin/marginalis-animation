import re
def sub(p,L):
    s=open(p,encoding='utf-8').read()
    for a,b in L:
        assert a in s,(p,a); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
D='out/check/reader/'
sub(D+'hand.py',[("x=17.-5.5*i","x=19.-6.2*i"),("a=-25.+8.6*i,L=(28.,19.,15.),r=(4.0,3.5,3.0,2.0),c=(6+2*(i%3),12-3*(i%2),8+4*(i%2))","a=-37.+12.4*i,L=(29.,20.,16.),r=(3.7,3.1,2.6,1.8),c=(9+2*(i%3),12-3*(i%2),8+4*(i%2))"),
  ("x=16.5-8.2*i","x=17.-8.6*i"),("a=-14.+7.4*i,L=(27.,16.5,12.),r=(4.9,4.2,3.7,2.7),c=(11,15,11)","a=-25.+12.6*i,L=(28.,17.5,13.),r=(4.6,3.9,3.4,2.5),c=(12,15,11)"),
  ("# proportions measured on the engraved hand named in reader.md; index","# proportions from general anatomy; index")])
sub(D+'slices.py',[("T0,T1,T2=0.,1.55,2.60","T0,T1,T2=0.,1.75,3.15"),("(t-2.75)/.75","(t-3.3)/.75")])
sub(D+'bl_hand.py',[("T1,T2=1.55,2.60","T1,T2=1.75,3.15"),("ta=.02+(1-u)*.62; e=eo((t-ta)/.62)","ta=-.10+(1-u)*.45; e=eo((t-ta)/.60)"),("min(sc.frame_current,87)","min(sc.frame_current,101)")])
sub(D+'comp_hand.py',[("DUR=5.6","DUR=5.9"),("dict(t=.6,","dict(t=.4,"),("dict(t=1.9,","dict(t=2.2,"),("dict(t=3.5,","dict(t=4.1,"),("p<.6 ","p<.4 "),("p<1.9 ","p<2.2 "),("p<3.5 ","p<4.1 ")])
sub(D+'hseq.sh',[("hseq2","hseq3"),("0 135","0 142")])
