#include <math.h>
#include <stdlib.h>
#include <stdint.h>
static uint32_t hs(int x,int y,int z){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u+(uint32_t)z*2147483647u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static float rf(uint32_t h){return (h&0xffffff)/16777216.0f;}
static float sm(float t){return t*t*(3-2*t);}
static float vn(float x,float y,float z){int ix=floorf(x),iy=floorf(y),iz=floorf(z);float fx=sm(x-ix),fy=sm(y-iy),fz=sm(z-iz);
 float c[8];for(int i=0;i<8;i++)c[i]=rf(hs(ix+(i&1),iy+((i>>1)&1),iz+((i>>2)&1)));
 float a=c[0]+(c[1]-c[0])*fx,b=c[2]+(c[3]-c[2])*fx,d=c[4]+(c[5]-c[4])*fx,e=c[6]+(c[7]-c[6])*fx;
 a+=(b-a)*fy;d+=(e-d)*fy;return a+(d-a)*fz;}
/* fbm on an array of 3D points */
void fbm(int n,const float*p,float*out,float sx,float sy,float sz,int oct,int seed){
 for(int i=0;i<n;i++){float x=p[3*i]*sx+seed*17.3f,y=p[3*i+1]*sy+seed*5.1f,z=p[3*i+2]*sz+seed*9.7f,a=.5f,s=0,t=0;
  for(int o=0;o<oct;o++){s+=a*vn(x,y,z);t+=a;a*=.55f;x=x*2.03f+11.1f;y=y*2.03f+3.7f;z=z*2.03f+7.9f;}out[i]=s/t;}}
static float ridged(float x,float y,int seed,int oct){float a=.5f,s=0,t=0,w=1;
 for(int o=0;o<oct;o++){float v=1-fabsf(2*vn(x,y,seed*3.3f)-1);v*=v;s+=a*v*w;t+=a;w=v*1.6f;if(w>1)w=1;a*=.52f;float nx=1.7f*x-1.1f*y+5.2f,ny=1.1f*x+1.7f*y+1.3f;x=nx;y=ny;}return s/t;}
/* peaks: x,y,H,R,nfacet,angle,power  in unit square [-1,1] */
void gen(int N,float*h,const float*pk,int np,int seed,float rough){
 for(int j=0;j<N;j++)for(int i=0;i<N;i++){float u=2.f*i/(N-1)-1,v=2.f*j/(N-1)-1;
  float wu=u+.16f*(vn(u*2.3f,v*2.3f,seed)-.5f)+.07f*(vn(u*6,v*6,seed+1)-.5f)+.025f*(vn(u*17,v*17,seed+2)-.5f);
  float wv=v+.16f*(vn(u*2.3f,v*2.3f,seed+5)-.5f)+.07f*(vn(u*6,v*6,seed+6)-.5f)+.025f*(vn(u*17,v*17,seed+7)-.5f);
  float acc=0;
  for(int k=0;k<np;k++){const float*P=pk+7*k;float dx=wu-P[0],dy=wv-P[1];float r=sqrtf(dx*dx+dy*dy);int nf=(int)P[4];float d=0;
   for(int f=0;f<nf;f++){float an=P[5]+6.28318f*f/nf+.5f*(rf(hs(k,f,seed))-.5f);float q=(dx*cosf(an)+dy*sinf(an))*(1+.45f*(rf(hs(f,k,seed+3))-.5f));if(q>d)d=q;}
   d=.82f*d+.18f*r; float t=d/P[3];if(t<1){float val=P[2]*powf(1-t,P[6]);acc+=powf(val,6.f);} }
  float b=powf(acc,1.f/6.f);
  float R=ridged(wu*4.2f,wv*4.2f,seed,7),R2=ridged(wu*13,wv*13,seed+9,5);
  float e=(1-fabsf(u))*(1-fabsf(v));e=e>.12f?1:e/.12f;
  float z=b*(1-.34f*rough+.55f*rough*R)+rough*(.10f*R2-.04f)*b+.05f*R*sm(e)*(.3f+b);
  h[j*N+i]=z>0?z*e:0;}
}
/* droplet hydraulic erosion, h in cell units */
void hydro(int N,float*h,int nd,int seed){
 uint32_t s=seed*2654435761u+1;
 #define RND() (s^=s<<13,s^=s>>17,s^=s<<5,(s&0xffffff)/16777216.0f)
 for(int d=0;d<nd;d++){float x=1+RND()*(N-3),y=1+RND()*(N-3),dx=0,dy=0,sp=1,w=1,sed=0;
  for(int l=0;l<80;l++){int ix=x,iy=y;float fx=x-ix,fy=y-iy;float*c=h+iy*N+ix;
   float a=c[0],b=c[1],cc=c[N],dd=c[N+1];
   float gx=(b-a)*(1-fy)+(dd-cc)*fy,gy=(cc-a)*(1-fx)+(dd-b)*fx;float h0=a*(1-fx)*(1-fy)+b*fx*(1-fy)+cc*(1-fx)*fy+dd*fx*fy;
   dx=dx*.06f-gx*.94f;dy=dy*.06f-gy*.94f;float L=sqrtf(dx*dx+dy*dy);if(L<1e-6f)break;dx/=L;dy/=L;x+=dx;y+=dy;
   if(x<1||x>N-2||y<1||y>N-2)break;int jx=x,jy=y;float ax=x-jx,ay=y-jy;float*e=h+jy*N+jx;
   float h1=e[0]*(1-ax)*(1-ay)+e[1]*ax*(1-ay)+e[N]*(1-ax)*ay+e[N+1]*ax*ay;float dh=h1-h0;
   float cap=fmaxf(-dh,.02f)*sp*w*5.f;
   if(sed>cap||dh>0){float amt=dh>0?fminf(dh,sed):(sed-cap)*.3f;sed-=amt;
     c[0]+=amt*(1-fx)*(1-fy);c[1]+=amt*fx*(1-fy);c[N]+=amt*(1-fx)*fy;c[N+1]+=amt*fx*fy;}
   else{float amt=fminf((cap-sed)*.3f,-dh);if(amt>1.5f)amt=1.5f;
     for(int q=-1;q<=1;q++)for(int r=-1;r<=1;r++){float wt=(q==0&&r==0)?.25f:((q==0||r==0)?.125f:.0625f);if(ix+r>0&&iy+q>0)c[q*N+r]-=amt*wt;}
     sed+=amt;}
   sp=sqrtf(fmaxf(sp*sp-dh*.6f,.01f));if(sp>4)sp=4;w*=.975f;}
 }
}
void thermal(int N,float*h,float talus,int it){
 for(int k=0;k<it;k++)for(int j=1;j<N-1;j++)for(int i=1;i<N-1;i++){float*c=h+j*N+i;int o[4]={-1,1,-N,N};float mx=0;int m=0;
  for(int n=0;n<4;n++){float d=c[0]-c[o[n]];if(d>mx){mx=d;m=o[n];}}
  if(mx>talus){float a=(mx-talus)*.4f;c[0]-=a;c[m]+=a;}}
}
