# Iguala color/luz (LAB media+desviación) de img a referencia, con fuerza k, y enfoca (unsharp).
import sys, cv2, numpy as np
src,ref,out,k,sh=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5])
a=cv2.cvtColor(cv2.imread(src),cv2.COLOR_BGR2LAB).astype(np.float32)
r=cv2.cvtColor(cv2.imread(ref),cv2.COLOR_BGR2LAB).astype(np.float32)
r=r[int(r.shape[0]*0.2):]  # sin la franja de textos de arriba
b=a.copy()
for c in range(3):
    ma,sa=a[...,c].mean(),a[...,c].std(); mr,sr=r[...,c].mean(),r[...,c].std()
    b[...,c]=(a[...,c]-ma)*(sr/sa)+mr
b=a*(1-k)+b*k
im=cv2.cvtColor(np.clip(b,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
bl=cv2.GaussianBlur(im,(0,0),1.6); im=im+sh*(im-bl)
cv2.imwrite(out,np.clip(im,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
