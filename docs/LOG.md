# Production log (times are MST)

| Time | Entry |
|---|---|
| Dec 23 18:41 | Start. Deadline Dec 24 04:41. Research + script by 20:10, test scene by 21:40, rough cut by 23:40, no new scenes after 01:40, final hour from 03:40. |
| 18:41 | Machine: RTX 4080 Laptop 12 GB (driver 555.97, CUDA 12.5), Ryzen 9 7940HS 8c/16t, 31 GB RAM, 528 GB free on C:. Blender 5.3 and ffmpeg 8.1 with NVENC already installed. |
| 18:46 | On AC power, charging. Sleep lock held by tools/keepawake.ps1. |
| 18:50 | Blender 5.3 needs NVIDIA driver 580+ and silently rendered on the CPU. Not updating the driver unattended. Using portable Blender 4.5.18 LTS in tools/bin (checksum verified): same test 0.6 s vs 4.5 s, GPU confirmed active through CUDA. |
| 18:51 | OpenGL picks the AMD chip by default. Loading nvapi64.dll first puts it on the RTX 4080. |
| 18:55 | Treatment v1 written (docs/TREATMENT.md). Research starts. |

## Decisions from Solomon (before logging off)
- Release: public, non-commercial. So non-commercial scans (Gallica, Bodleian, e-codices) are allowed; each is flagged in the source log.
- AI: cut-outs only as far as possible; filling holes and extending backgrounds is allowed only where the quality holds up. Never generated figures.
- No words at all: no voice, no lettering that needs reading.

## Decisions I made
- The GitHub repo is public, so `references/` stays out of git: it holds copyrighted art and a browser screenshot with private bookmarks. Raw scans also stay local; the source log has every URL.
- Druillet, Sage, Destiny, Sparth etc. are style references only. None of their pixels appear in the film.
- Figures from living religions appear as awe, never as villains or jokes.
