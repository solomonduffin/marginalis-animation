"""small look tests of the desk without the GPU line (use the CPU queue): blender -b -P scenes/s19/cputest.py -- s19 --patch --snail --a 440 --b 448 --step 7 --w 1600 --out out/frames3d/s19_snail"""
import sys,types,runpy,bpy
def gpu(s,samples=64,w=1920,h=1080,denoise=True,adaptive=.02):
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=22; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.render.threads_mode='FIXED'; s.render.threads=10
    s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.fps=24
m=types.ModuleType('blend_common'); m.gpu=gpu; sys.modules['blend_common']=m
runpy.run_path('scenes/s01/book3d.py',run_name='__main__')
