"""one time: cut the raw regions this scene uses out of the big scans (decoding them is slow)"""
import cv2,json,os; cv2.setNumThreads(4); D='assets/plates/s08/'
J=dict(jer=('architecture/city_schedel_jerusalem_ring',400,3060,3860,5950),sky=('architecture/city_getty_ms51_walled',560,520,3700,1750),gate=('architecture/city_getty_ms51_walled',560,900,2200,3400),rtower=('architecture/city_getty_ms51_walled',3180,600,3700,1640),daisy=('book/border_isabella_4v_green',2350,3500,2950,4100),strip=('book/border_isabella_276v_strip',440,900,1220,3500),anne=('architecture/throne_getty_anne',560,300,4500,4900),samson=('architecture/palace_getty_samson',380,5000,760,6640),paris=('architecture/city_schedel_147',440,2780,3780,5680),
 wall=('architecture/city_getty_ms51_walled',1980,2130,3700,2800),dtower=('architecture/city_getty_ms51_walled',1500,1220,2160,3420),frame=('book/binding_jewelled_ivory_a',330,520,2790,3460),cope=('fool/mantle_cope_red_gold',200,620,3860,2300),leaf2=('book/gold_worn_luke',110,1260,555,1940))   # anne, paris, gate, rtower: tried, not used
for k,(f,x0,y0,x1,y1) in J.items():
    o=D+'raw_'+k+'.png'
    if os.path.exists(o): continue
    a=cv2.imread(f'research/raw/{f}.jpg')[y0:y1,x0:x1]; cv2.imwrite(o,a,[16,1]); print(k,a.shape,flush=True)
