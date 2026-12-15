// Reproduce the sign and gap checks from the accompanying HTML with Node.js.
// The fhs routine is identical to the copy in the atlas. Energies are in hopping units.
const pi=Math.PI,sin=Math.sin,cos=Math.cos,sqrt=Math.sqrt,abs=Math.abs;
function fhs(M,h,N){
const wf=[],flux=[];let gap=20,small=1,peak=0,mix=0;
for(let j=0;j<N;j++)for(let i=0;i<N;i++){
 const x=2*pi*i/N,y=2*pi*j/N,
 u=-1-cos(x)-cos(y),v=-sin(x)-sin(y),
 m=M-2*h/(3*sqrt(3))*(sin(y-x)-sin(y)+sin(x)),e=Math.hypot(u,v,m);
 if(e<1e-10)return null;gap=Math.min(2*e,gap);
 let a=m>=0?[-u,-v,e+m,0]:[e-m,0,-u,v],norm=Math.hypot(...a);
 wf.push(a.map(z=>z/norm))
}
function bond(i,j){
 const [a,b,c,d]=wf[i],[e,f,g,h]=wf[j],x=a*e+b*f+c*g+d*h,y=a*f-b*e+c*h-d*g;small=Math.min(small,Math.hypot(x,y));return Math.atan2(y,x)
}
let sum=0;
for(let j=0;j<N;j++)for(let i=0;i<N;i++){
 let ii=(i+1)%N,jj=(j+1)%N,p=j*N+i,q=j*N+ii,r=jj*N+ii,s=jj*N+i;
 let z=-(bond(p,q)+bond(q,r)+bond(r,s)+bond(s,p));
 let w=Math.atan2(sin(z),cos(z));sum+=w;peak=Math.max(peak,abs(w));flux.push(w)
}
return {N,gap,small,peak,flux,C:sum/(2*pi)}
}

let counts={gap:0,plus:0,minus:0,trivial:0,wrong:0},maxErr=0;
const rows=['M,m_T,N,expected,calculated,sampled_gap,min_overlap,max_abs_flux_rad'];
for(let i=-8;i<=8;i++)for(let j=-8;j<=8;j++)for(let n of [12,36,72]){
  let c=(Math.sign(i+j)-Math.sign(i-j))/2, M=i/8,h=j/8, r=fhs(M,h,n);
  if(abs(i)===abs(j)){counts.gap++;if(r)counts.wrong++;rows.push([M,h,n,'undefined',r?r.C:'undefined',0,'',''].join(','));continue}
  counts[c===0?'trivial':c>0?'plus':'minus']++;
  if(!r||!Number.isFinite(r.C)||abs(r.C-c)>1e-6)counts.wrong++;
  if(r)maxErr=Math.max(maxErr,abs(r.C-c));
  rows.push([M,h,n,c,r?.C,r?.gap,r?.small,r?.peak].join(','));
}
console.error(JSON.stringify({total:rows.length-1,...counts,maxErr}));
console.log(rows.join('\n'));
if(counts.wrong)process.exitCode=1;
