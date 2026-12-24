def out_(a):return Vector((math.sin(a),-math.cos(a),0))
def sweep(pts,r,part,flat,up,n=22,m=8):
    # follows the points themselves (a bezier would iron the waves out)
    Q=np.array([tuple(p) for p in pts]);D=spl(Q,3);u=np.linspace(0,len(D)-1,n+1);D=np.stack([np.interp(u,range(len(D)),D[:,k]) for k in range(3)],1);T=np.gradient(D,axis=0);P=[];Fa=[]
    for i in range(n+1):
        t=i/n;d=Vector(T[i]).normalized();a_=up.cross(d).normalized();w=d.cross(a_);rr=r*(math.sin(min(1,t*2.2+.3)*math.pi/2)*(1-t**2.6)+.1*(1-t))
        for j in range(m):b=j/m*TAU;P.append(Vector(D[i])+a_*math.cos(b)*rr+w*math.sin(b)*rr*flat)
    for i in range(n):
        for j in range(m):Fa.append([i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j])
    Fa.append(list(range(m))[::-1]);Fa.append([n*m+j for j in range(m)]);return add(fixn(g.mk('lock',np.array(P),Fa)),part)
