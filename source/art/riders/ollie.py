# ---- long, salty, sun bleached waves falling out from under a backwards cap
cap(.012,ey+.055,-.5,'hr','hair',5)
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
def wave(a,k0,L,ph,amp,r,part='hair',flat=.42):
    y0=ey+.085;pts=[]
    for i in range(11):
        t=i/10;aa=a+amp*1.9*math.sin(t*10.5+ph)*t**.6;y=y0-L*t;kk=k0+.16*math.sin(min(1,t*1.1)*math.pi*.62)*t**.4+.085*math.sin(t*10.5+ph+1.2)*t**.5
        if y<nk+.075:kk+=.30*((nk+.075-y)/.1)
        pts.append(ell(aa,kk,y))
    return sweep(pts,r,part,flat,out_(a))
# big overlapping sheets first, then lighter locks on top
for i in range(26):
    a=1.0+(i/25)*(TAU-2.0);d=abs(((a+math.pi)%TAU)-math.pi);wave(a,1.04+.03*(i%2),.205+.045*min(1,(d-1)/1.2)+.045*rng.random(),i*.9,.10,.041)
for i in range(24):
    a=1.08+((i+.5)/24)*(TAU-2.16);wave(a,1.13,.17+.09*rng.random(),i*1.7+.4,.13,.027,'hair2' if i%2==0 else 'hair',.5)
# front pieces sweep off the brow and curl past the cheekbones
for s in(-1,1):
    for q,(b,l) in enumerate(((.62,.13),(.76,.165),(.90,.20))):
        sweep([ell(s*b*.9,1.05,ey+.095),ell(s*(b+.12),1.19,ey+.055),ell(s*(b+.36),1.22,ey+.005),ell(s*(b+.16),1.12,ey-l*.45),ell(s*(b+.42),1.24,ey-l*.78),ell(s*(b+.22),1.17,ey-l)],.029-.002*q,'hair2' if q==1 else 'hair',.45,out_(s*(b+.2)))
for q in range(3):lock([ell(-.05+.13*q,1.04,ey+.10),ell(.12+.15*q,1.2,ey+.088),ell(.34+.13*q,1.19,ey+.05),ell(.50+.10*q,1.08,ey+.022)],.021,'hair2' if q==1 else 'hair',.45,11,8,tip=.1,up=out_(.3))
# backwards cap built as a proper dome
HT=top+.034;YE=ey+.078;KH=1.165
P=[];Fa=[];n,m=64,13
for i in range(n):
    a=-math.pi+TAU*i/n
    for j in range(m+1):
        t=j/m;y=YE+(HT-.0008-YE)*math.sin(t*math.pi/2);k=KH*math.sqrt(max(.0004,1-((y-YE)/(HT-YE))**2.15));P.append(ell(a,k*(1+.007*abs(math.cos(a*3))**12*0),y))
for i in range(n):
    for j in range(m):k=(i+1)%n;Fa.append([i*(m+1)+j,k*(m+1)+j,k*(m+1)+j+1,i*(m+1)+j+1])
Fa.append([i*(m+1)+m for i in range(n)]);add(fixn(g.mk('band',np.array(P),Fa)),['trim' if f%m>=0 and (f//m)%n in range(n//2-9,n//2+9) and f<n*m and 0 else 'hat' for f in range(len(Fa))])
band(ey+.070,ey+.094,KH+.012,KH+.010,'trim',rows=5,th=.012);ball((0,-czh,HT+.002),.012,'trim',2,None,(1,1,.6))
P=[];Fa=[];n,m=26,9;w_=.80
for i in range(n+1):
    u=-1+2*i/n;a=math.pi+u*w_
    for j in range(m+1):
        t=j/m;ln=.62*math.sqrt(max(0,1-abs(u)**2.6));P.append(ell(a,KH-.01+ln*t,ey+.084-.045*t*t-.03*u*u*t))
for i in range(n):
    for j in range(m):Fa.append([i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j])
o=fixn(g.mk('band',np.array(P),Fa));g.mod(o,'SOLIDIFY',thickness=.010,offset=0);add(o,'trim')
# ---- shell necklace, shark tooth
SB=bvh_of(['shirt']);C_=[(-.085,nk+.0,.10),(-.06,nk-.055,.15),(0,nk-.085,.18),(.06,nk-.055,.15),(.085,nk+.0,.10)]
for i,p in enumerate(spl(C_,7)):
    q,nn=snap(SB,hz(p),hz((p[0]*1.2,0.1,.16)));ball(tuple(q+nn*.006),.0095,'frame' if i%3 else 'pad',2,None,(1,1,.8)) if 0 else plate(q,nn,.0175,.0175,.012,'fur' if i%4 else 'gold','disc',off=.001)
q,nn=front(SB,0,nk-.108);cone(q+nn*.004+np.array((0,0,.012)),(0,-.35,-1),.0135,.046,'fur')
# ---- skate pads, board leash, belt
for s in'LR':knee(BV,s,'pad',.086,.1,.032,.006)
legring(BT,'R',fy+.12,.042,'gold','strap',th=.01)
belt(BV,hy-.02,.042,'strap','gold','disc',.075,.075)
bootstraps([fy+.045],'strap','gold',.022)
