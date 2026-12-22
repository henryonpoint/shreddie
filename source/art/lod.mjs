import {MeshoptSimplifier as M} from 'meshoptimizer';import fs from 'fs';await M.ready;
for(const n of['Shredder','Wanda','Dex','Nana','Gary','Roxy','Queso']){const f=`/home/claude/art/out/r_${n}.json`,d=JSON.parse(fs.readFileSync(f)),b=(s,T)=>{const x=Buffer.from(s,'base64');return new T(x.buffer.slice(x.byteOffset,x.byteOffset+x.length))};
 const q=b(d.pos,Uint16Array),p=new Float32Array(d.n*3),nr=b(d.nor,Int8Array),at=new Float32Array(d.n*3);for(let i=0;i<d.n;i++)for(let k=0;k<3;k++){p[i*3+k]=d.min[k]+q[i*3+k]/65535*(d.max[k]-d.min[k]);at[i*3+k]=nr[i*3+k]/127}
 const ix=Uint32Array.from(b(d.idx,Uint16Array)),o=[];
 for(const[t,e,w]of[[.36,.02,.35],[.12,.05,.2]]){const[r,err]=M.simplifyWithAttributes(ix,p,3,at,3,[w,w,w],null,Math.floor(ix.length*t/3)*3,e,['Prune']);o.push(Buffer.from(Uint16Array.from(r).buffer).toString('base64'));console.log(n,ix.length/3,'->',r.length/3,err.toFixed(4))}
 d.lod=o;fs.writeFileSync(`/home/claude/v2/r_${n}.json`,JSON.stringify(d))}
