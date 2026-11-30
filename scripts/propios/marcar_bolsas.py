# Marca bolsas bajo los ojos: luz suave encima de la bolsa + sombra en el pliegue inferior.
# Uso: base out h s  cx1,cy1 cx2,cy2 ancho alto   (cy = linea de pestanas inferiores)
import sys, cv2, numpy as np
base,out,h,s=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
eyes=[tuple(map(int,p.split(','))) for p in sys.argv[5:7]]; W,H=int(sys.argv[7]),int(sys.argv[8])
im=cv2.imread(base); lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
hi=np.zeros(im.shape[:2],np.float32); sh=np.zeros_like(hi)
for cx,cy in eyes:
    cv2.ellipse(hi,(cx,cy+int(H*0.55)),(int(W*0.85),int(H*0.38)),0,0,360,1,-1)
    cv2.ellipse(sh,(cx,cy+int(H*0.25)),(int(W*0.98),int(H*0.8)),0,20,160,1,int(H*0.16))
hi=cv2.GaussianBlur(hi,(0,0),H*0.22); sh=cv2.GaussianBlur(sh,(0,0),H*0.12)
lab[...,0]+=h*hi-s*sh; lab[...,1]+=0.12*s*sh; lab[...,2]+=0.08*s*sh
cv2.imwrite(out,cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR),[cv2.IMWRITE_JPEG_QUALITY,95])
