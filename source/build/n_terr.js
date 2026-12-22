 const m=comic(new T.MeshLambertMaterial({}),{key:'terr',uniforms:{night:U.night,sunC:U.sunC,sI:{value:TX.snow_ink},sN:{value:TX.snow_nrm},rI:{value:TX.rock_ink}},
  vpars:'attribute vec3 gl0,color;attribute vec2 trk,pa;varying vec3 vG,vW,vZ;varying vec2 vT,vP;',vert:'vG=gl0;vT=trk;vP=pa;vW=position;vZ=color;',
  fpars:'uniform float night;uniform vec3 sunC;uniform sampler2D sI,sN,rI;varying vec3 vG,vW,vZ;varying vec2 vT,vP;float rockK;'+GL_N,
  pre:`{float D=length(vViewPosition);vec2 q=vW.xz;float n1=fbm(q*.35),n2=fbm(q*.06+3.);float ov=abs(vT.x)-vT.y,dd=-vW.z,inT=1.-smoothstep(-2.,3.,ov);
   float ik=texture2D(sI,q/7.).r*mix(1.,texture2D(sI,q/31.+.3).r,.8);
   vec3 snow=vec3(.70,.785,.93)*mix(1.,ik,.9);
   snow*=1.-inT*.10*band(sin(vT.x*5.2+n1*1.4),.55,.12)*exp(-D*.03);
   snow=mix(snow,snow*vec3(.72,.86,1.02),band(n2+n1*.18,.66,.015)*.65);
   vec3 rk=texture2D(rI,vec2(dd,vW.y*1.0+vT.x*.35)/42.).rgb;rk*=mix(vec3(1.),vZ.z>.5?vec3(.75,.7,1.15):vec3(.85,.95,1.2),step(.25,vZ.y));
   float e=vZ.x+(n1-.5)*.75+(n2-.5)*.4;rockK=band(e,.5,.03);float edge=band(e,.42,.02)*(1.-band(e,.5,.02));
   vec3 red=vec3(.80,.03,.11),blu=vec3(.04,.22,.82);
   float br=fbm(vec2(dd*.9+sign(vT.x)*40.,vT.x*.11));float seg=band(fract(dd/30.+ov*.02),.04,.03)*(1.-band(fract(dd/30.+ov*.02),.56,.03));
   float bd=band(ov,2.5,.8)*(1.-band(ov,11.,1.2))*seg*band(br,.45,.04);float alt=step(.5,fract(dd/60.+ov*.01));
   float run=band(fbm(vec2(vT.x*1.3,dd*.06)),.46,.04);
   snow=mix(snow,mix(red,blu,alt)*mix(.8,1.,ik),bd*.92);snow=mix(snow,red*mix(.8,1.,ik),band(vP.x*run,.35,.06)*.92);snow=mix(snow,blu*mix(.8,1.,ik),band(vP.y*run,.35,.06)*.85);
   diffuseColor.rgb=mix(snow,rk*.95,rockK);tInk=edge*.55*exp(-D*.004);tRim=0.;tHalf=.7*exp(-D*.02);
   totalEmissiveRadiance+=vG*night*.8*mix(1.,.5,rockK);
   vec2 cl=q*6.;float r=h21(floor(cl));float tw=pow(max(0.,sin(r*400.+dot(normalize(vViewPosition),vec3(31.,47.,23.))*5.)),30.);totalEmissiveRadiance+=(1.-rockK)*step(.86,r)*tw*(1.-smoothstep(.0,.35,length(fract(cl)-.5)))*sunC*1.3*exp(-D*.05);}`,
  nrm:`{float D=length(vViewPosition);vec3 a=texture2D(sN,vW.xz/6.5).xyz*2.-1.,b=texture2D(sN,vW.xz/27.).xyz*2.-1.;vec2 k=a.xy*.42*exp(-D*.03)+b.xy*.5*exp(-D*.006);if(rockK>.5){vec3 c=texture2D(rI,vec2(-vW.z,vW.y+vT.x*.35)/42.).rgb;k+=(c.rg-.4)*.9;}normal=normalize(normal+(viewMatrix*vec4(k.x,0.,k.y,0.)).xyz);}`});
