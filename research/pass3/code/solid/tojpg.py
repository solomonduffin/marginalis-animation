import sys; from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); assert im.size==(1920,1080),im.size; im.save('research/pass3/img/'+sys.argv[2],quality=93,subsampling=0)
