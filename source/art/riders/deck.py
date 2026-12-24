# lifts the board art out of Henry's picture and flattens it to a 256x1024 strip
import cv2,numpy as np
im=cv2.imread('/mnt/user-data/uploads/9a261253-image.png');H=im.shape[0]
sub=im[:,3820:4120].astype(int);bg=im[5:15,3830:3840].reshape(-1,3).mean(0);d=np.abs(sub-bg).max(2)
rows=[]
for y in range(H):
    q=np.where(d[y]>14)[0]
    rows.append((q[0],q[-1]) if len(q)>40 else None)
Y=[y for y in range(H) if rows[y]];print(Y[0],Y[-1],[rows[y] for y in(60,200,400,700,1000,1200)])
L=np.array([rows[y][0] for y in range(Y[0],Y[-1])]);R=np.array([rows[y][1] for y in range(Y[0],Y[-1])]);np.save('/tmp/lr.npy',np.c_[L,R]);cv2.imwrite('/tmp/bd.png',im[Y[0]:Y[-1],3820:4120])
S=im[Y[0]:Y[-1]];n=len(S);k=np.ones(41)/41
c=np.median([(L[i]+R[i])/2 for i in range(n) if not(330<i<460 or 770<i<900)]);hw=c-L.astype(float);mid=slice(110,n-110);h2=hw.copy();h2[mid]=np.convolve(np.pad(hw,20,'edge'),k,'valid')[mid]
W=256;Ht=1024;my=np.linspace(1,n-2,Ht);u=(np.arange(W)+.5)/W*2-1;hh=np.interp(my,np.arange(n),h2)-3.0
mx=(3820+c+u[None]*np.maximum(hh,4)[:,None]).astype('f4');o=cv2.remap(im,mx,np.repeat((my+Y[0])[:,None],W,1).astype('f4'),cv2.INTER_AREA if 0 else cv2.INTER_CUBIC)
hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype('f4');hsv[...,1]=np.clip(hsv[...,1]*1.28,0,255);hsv[...,2]=np.clip(hsv[...,2]*1.12+4,0,255);o=cv2.cvtColor(hsv.astype('u1'),cv2.COLOR_HSV2BGR)
cv2.imwrite('/home/claude/v2/deck_Juannie.webp',o,[cv2.IMWRITE_WEBP_QUALITY,88]);cv2.imwrite('/tmp/dk.jpg',o)
