p='out/check/reader/bl_hand.py'; s=open(p).read()
s=s.replace("(.95,.55,.15,1); b.inputs['Emission Strength']","(1.,.50,.10,1); b.inputs['Emission Strength']").replace("(.90,.55,.16,1)","(.95,.55,.13,1)")
s=s.replace("SC=.047; Rw=np.array([[0,-1,0],[1,0,0],[0,0,1.]])","SC=.047; rr=math.radians(-14); Rw=np.array([[1,0,0],[0,math.cos(rr),-math.sin(rr)],[0,math.sin(rr),math.cos(rr)]])@np.array([[0,-1,0],[1,0,0],[0,0,1.]])")
s=s.replace("p=pts[p0:p0+m]; p0+=m; u=U[k]; d=max(0.,.50-u)/.50; far=max(0.,(-D[k]-30)/160.)","p=pts[p0:p0+m]; p0+=m; u=U[k]; d=max(0.,.50-u)/.50; far=max(0.,(-D[k]-30)/160.); g=max(0.,(-D[k]-62)/128.); p=p*(1+1.5*g**1.5)")
s=s.replace("        nv+=2*m\n","""        nv+=2*m
        if D[k]<-14:                                  # a gold line let into the face, along the rim
            q=p.mean(0); P1=q+(p-q)*.90; P2=q+(p-q)*.865
            for P_ in(P1,P2): X=P_[:,:1]*e1+P_[:,1:]*e2-(th/2+.04)*n; X=X@rz(a_).T+c0; Y=(X@Rw.T)*SC; Y[:,0]+=(1-e)*10.5; Y[:,2]+=(1-e)**2*1.6*math.sin(k*1.9)+pu*.05; V.append(Y)
            for i in range(m): j=(i+1)%m; F.append((nv+i,nv+j,nv+m+j,nv+m+i)); M.append(1)
            nv+=2*m
""").replace("X=X@rz(a).T; X=X+c0","a_=a; X=X@rz(a).T; X=X+c0")
open(p,'w').write(s)
