import requests,cv2,numpy as np,json
UA={'User-Agent':'Mozilla/5.0 (compatible; AssetResearch/1.0)'}; seen={}
for q in ('gradual leaf','antiphonary leaf','choir book leaf initial','leaf from a gradual historiated initial','antiphonary initial'):
    r=requests.get('https://openaccess-api.clevelandart.org/api/artworks/',params=dict(q=q,cc0=1,has_image=1,limit=60),headers=UA,timeout=40).json()['data']
    for a in r:
        t=a['title'].lower()
        if any(k in t for k in ('gradual','antiphon','choir')) and a['id'] not in seen: seen[a['id']]=a
print(len(seen)); C=[];L=[]
for i,a in enumerate(list(seen.values())[:48]):
    im=a['images']; u=im['web']['url']; g=cv2.imdecode(np.frombuffer(requests.get(u,headers=UA,timeout=40).content,'u1'),1); s=min(300/g.shape[1],400/g.shape[0]); g=cv2.resize(g,None,fx=s,fy=s,interpolation=3); c=np.zeros((400,300,3),'u1'); c[:g.shape[0],:g.shape[1]]=g; cv2.putText(c,str(i),(6,34),0,1.1,(0,0,255),3); C.append(c)
    p=im.get('print') or {}; f=im.get('full') or {}; L.append(dict(i=i,acc=a['accession_number'],title=a['title'],date=a['creation_date'],cul=(a.get('culture') or [''])[0],print=p.get('url'),pw=p.get('width'),ph=p.get('height'),full=f.get('url'),fw=f.get('width'),fh=f.get('height'),page=a['url']))
C+=[C[0]*0]*((-len(C))%12); cv2.imwrite('out/check/colossus/w/leaf/sheet.jpg',np.vstack([np.hstack(C[k:k+12]) for k in range(0,len(C),12)])); json.dump(L,open('out/check/colossus/w/leaf/list.json','w'),indent=0)
for l in L: print(l['i'],l['acc'],l['title'][:70],l['date'],l['cul'][:30],l['pw'],l['ph'],l['fw'],l['fh'])
