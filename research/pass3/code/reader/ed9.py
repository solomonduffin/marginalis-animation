p='research/pass3/reader.md'; s=open(p,encoding='utf-8').read(); a="LOOMTIME"; assert a in s
s=s.replace(a,"""Measured alone on the graphics card at 1920 x 1080, 64 samples, without the start of the program:

| | for each picture | 1 second of film |
|---|---|---|
| Reader | 1.1 s | about 26 s |
| Hand | 1.3 s, and about 2 s on the processor for cutting the leaves (only while it changes) | about 80 s |
| Loom | 9.2 s | about 220 s |

The film engine lays the result over the scene in about 0.1 s for each picture of the moving tests. The loom is slow, and the reason has not been looked for. Even so, twelve seconds of loom are about 45 minutes.""")
open(p,'w',encoding='utf-8',newline='\n').write(s)
