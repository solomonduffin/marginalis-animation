"""Cut figures out of scans, or patch holes. Paths are relative to the project root. Coordinates are pixels in the source scan.
 python tools/cut.py spec.json [--sheet check.jpg]      spec = one job or a list of jobs:
 CUT   {"src":"research/raw/people/x.jpg","box":[x0,y0,x1,y1],"out":"assets/cut/people/ploughman.png"}
       optional: "pos":[[x,y]..] / "neg":[[x,y]..] points on / off the figure; "add":[poly..] "sub":[poly..] polygons to force in or out;
       "poly":[[x,y]..] pure scissors cut, no AI; "rect":[..] plain crop; "border":px or fraction of height (cream paper rim, default .006, use 0 for scenery); "keep":n separate pieces to keep
 PATCH {"op":"patch","src":"...","out":"assets/plates/x.jpg","boxes":[[figure box]..],"polys":[[[x,y]..]..]}   removes those things and fills the hole
--sheet writes the results on a mid-grey ground so you can LOOK at the edges. Always look."""
import sys,json,urllib.request,urllib.error,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
def call(op,j):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8765/'+op,json.dumps(j).encode()),timeout=300).read())
    except urllib.error.HTTPError as e: return json.loads(e.read())
if __name__=='__main__':
    js=json.load(open(sys.argv[1],encoding='utf-8')); js=js if isinstance(js,list) else [js]; ok=[]
    for j in js:
        r=call(j.get('op','cut'),j); print(json.dumps(r)[:700]); ok+=[os.path.join(R,r['out'])] if 'out' in r else []
    if '--sheet' in sys.argv and ok:
        from PIL import Image
        c=460; n=min(5,len(ok)); rows=(len(ok)+n-1)//n; S=Image.new('RGB',(n*c,rows*c),(112,118,126))
        for i,f in enumerate(ok): im=Image.open(f).convert('RGBA'); im.thumbnail((c-16,c-16),Image.LANCZOS); S.paste(im,((i%n)*c+8,(i//n)*c+8),im)
        p=sys.argv[sys.argv.index('--sheet')+1]; S.save(p,quality=90); print('sheet',p)
