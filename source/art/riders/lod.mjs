// two lighter triangle lists over the same vertices
import {MeshoptSimplifier as M} from '/home/claude/mo/node_modules/meshoptimizer/index.js';import fs from 'fs';await M.ready;
const id=process.argv[2],d=JSON.parse(fs.readFileSync(`/home/claude/art/out/r_${id}.json`)),b=k=>{const x=Buffer.from(d[k],'base64');return x.buffer.slice(x.byteOffset,x.byteOffset+x.length)};
const q=new Uint16Array(b('pos')),n=d.n,p=new Float32Array(n*3);for(let i=0;i<n*3;i++)p[i]=d.min[i%3]+q[i]/65535*(d.max[i%3]-d.min[i%3]);const ix=new Uint32Array(new Uint16Array(b('idx')));
d.lod=[.36,.12].map(r=>{const[o]=M.simplify(ix,p,3,Math.floor(ix.length*r/3)*3,.05,[]);console.log(id,ix.length/3,'->',o.length/3);return Buffer.from(new Uint16Array(o).buffer).toString('base64')});fs.writeFileSync(`/home/claude/v2/hands0/r_${id}.json`,JSON.stringify(d));
