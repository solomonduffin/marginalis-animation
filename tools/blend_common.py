"""Import inside Blender scripts:  import sys; sys.path.insert(0,'tools'); from blend_common import *
gpu(scene) switches Cycles to CUDA and refuses to run on the CPU. frames(scene, out, a, b, chunk_s) renders PNGs, skipping those that exist, and stops after chunk_s seconds so the queue can serve others (exit code 3 = more to do)."""
import bpy,os,sys,time
def gpu(s=None,samples=64,w=1920,h=1080,denoise=True,adaptive=.02):
    s=s or bpy.context.scene; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='CUDA'; p.get_devices()
    for d in p.devices: d.use=d.type=='CUDA'
    if not p.has_active_device(): raise SystemExit('NO GPU DEVICE: refusing to render on the CPU')
    s.render.engine='CYCLES'; s.cycles.device='GPU'; s.cycles.samples=samples; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=adaptive; s.cycles.use_denoising=denoise; s.cycles.denoiser='OPENIMAGEDENOISE'
    try: s.cycles.denoising_use_gpu=True
    except Exception: pass
    s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.fps=24; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'
def frames(s,out,a,b,chunk_s=120):
    os.makedirs(out,exist_ok=True); t0=time.time()
    for f in range(a,b):
        p=os.path.abspath(os.path.join(out,f'{f:05d}.png'))
        if os.path.exists(p): continue
        if time.time()-t0>chunk_s: print('CHUNK DONE, more to do'); sys.stdout.flush(); os._exit(3)
        s.frame_set(f); s.render.filepath=p[:-4]+'.tmp.png'; t=time.time(); bpy.ops.render.render(write_still=True); os.replace(p[:-4]+'.tmp.png',p); print('FRAME',f,round(time.time()-t,2))
    print('ALL DONE'); sys.stdout.flush(); os._exit(0)
