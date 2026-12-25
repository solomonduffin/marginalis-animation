"""book3d19.py on the CPU (CPU queue), for when the GPU line is long: REV=1 ... -P scenes/s19/pullcpu.py -- s19pull --out out/frames3d/s19_p"""
import sys,types,runpy,bpy
def gpu(s,samples=64,w=1920,h=1080,denoise=True,adaptive=.02):
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=16; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.render.threads_mode='FIXED'; s.render.threads=10
    s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.fps=24
m=types.ModuleType('blend_common'); m.gpu=gpu; sys.modules['blend_common']=m
runpy.run_path('scenes/s19/book3d19.py',run_name='__main__')
