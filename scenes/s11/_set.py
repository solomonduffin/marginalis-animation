import importlib.util,os
s=importlib.util.spec_from_file_location('s11x',os.path.join(os.path.dirname(os.path.abspath(__file__)),'scene.py')); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
DUR=m.DUR; setup=m.setup
def draw(S,t):
    keep={k:getattr(m,k) for k in('crowd','hunt','redhat','marotte','shell','cam')}
    for k in('crowd','hunt','redhat','marotte','shell'): setattr(m,k,lambda *a:None)
    m.cam=lambda t_:(-430,130,1.30)
    m.draw(S,t); [setattr(m,k,v) for k,v in keep.items()]
