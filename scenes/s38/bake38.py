"""s38: the door wings out of a real book binding (LJS 300, University of Pennsylvania, public domain): left half of the cover, the clasps with their letters stay outside. -> assets/plates/s38/wing.jpg"""
import cv2,numpy as np
a=cv2.imread('research/raw/book/ljs300_front_cover.jpg').astype(np.float32)/255
w=a[450:4430,1010:2245]; w=cv2.resize(w,(620,2000),interpolation=cv2.INTER_AREA)
g=cv2.GaussianBlur(w,(0,0),60); w=w*(.16/(g.mean(2,keepdims=True)+.02))**.6
w=np.clip(w*np.array([.95,1.0,2.1]),0,1); w=np.clip((w-.03)*1.5,0,1); cv2.imwrite('assets/plates/s38/wing.jpg',(w*255).astype(np.uint8),[1,94])
