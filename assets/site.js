{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];

/* menu */
const bg=$('.burger');

/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(el=>io.observe(el));
$$('[data-year]').forEach(el=>el.textContent=new Date().getFullYear());

/* ---------- menu: a sheet of film laid from the corner ---------- */
const menu=$('#menu'),curl=$('.curl'),shade=$('.shade'),RM=matchMedia('(prefers-reduced-motion: reduce)');
function clip(P,f,keep){const o=[];for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],fa=f(a),fb=f(b),ia=keep(fa),ib=keep(fb);
  if(ia)o.push(a);if(ia!==ib){const k=(fa-lim)/(fa-fb);o.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k])}}return o}
let lim=0;const le=v=>v<=lim,ge=v=>v>=lim;
function band(W,H,c0,c1){const f=p=>(W-p[0])+p[1];let P=[[0,0],[W,0],[W,H],[0,H]];lim=c1;P=clip(P,f,le);lim=c0;P=clip(P,f,ge);
  return P.length>2?'polygon('+P.map(p=>p[0].toFixed(1)+'px '+p[1].toFixed(1)+'px').join(',')+')':'polygon(0 0,0 0,0 0)'}
let mraf=0,mstate=0;
function lay(open){if(!menu)return;cancelAnimationFrame(mraf);
  menu.classList.add('on');curl.hidden=shade.hidden=false;
  const W=innerWidth,H=innerHeight,S=W+H,K=Math.min(190,W*.42),T=open?820:620,t0=performance.now();let flip=!open;
  if(RM.matches){document.body.classList.toggle('film',open);menu.style.clipPath=open?'none':band(W,H,0,0);curl.hidden=shade.hidden=true;if(!open)menu.classList.remove('on');return}
  const from=open?0:S+K,to=open?S+K:0;
  const step=t=>{let p=Math.min(1,(t-t0)/T);p=p<.5?4*p*p*p:1-(-2*p+2)**3/2;const d=from+(to-from)*p,k=Math.min(K,d);
    menu.style.clipPath=band(W,H,-1,d);const cov=d>W*.92;if(cov!==flip){flip=cov;document.body.classList.toggle('film',cov)}
    curl.style.clipPath=band(W,H,d-k,d);shade.style.clipPath=band(W,H,d,d+38);
    const q=c=>(c/S*100).toFixed(2)+'%';
    curl.style.background=`linear-gradient(225deg,#0000 ${q(d-k)},#b6bdd8 ${q(d-k)},#f8f9fd ${q(d-k*.5)},#e3e6f1 ${q(d-k*.16)},#8b93b9 ${q(d)},#0000 ${q(d)})`;
    shade.style.background=`linear-gradient(225deg,#0000 ${q(d)},#0b1046${open?'66':'55'} ${q(d)},#0b104600 ${q(d+38)})`;
    if(p<1)mraf=requestAnimationFrame(step);else{curl.hidden=shade.hidden=true;if(open)menu.style.clipPath='none';else{menu.classList.remove('on')}}};
  mraf=requestAnimationFrame(step)}
const toggle=o=>{document.body.classList.toggle('open',o);bg&&bg.setAttribute('aria-expanded',o);lay(o)};
if(bg){bg.addEventListener('click',()=>toggle(!document.body.classList.contains('open')))}
addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('open'))toggle(false)});
menu&&menu.addEventListener('click',e=>{if(e.target.closest('a[href^="#"]'))toggle(false)});

/* ---------- studio: recolour real cars, laid with a squeegee ---------- */
const stu=$('#studio');
if(stu){
  const CARS=JSON.parse($('#stu-cars').textContent);
  const COL=[['Originale',null],['Oltremare','#2230f0'],['Rosso corsa','#c8102e'],['Verde inglese','#1f4d3a'],['Bianco perla','#efeee9'],['Grigio Nardo','#8e9196'],['Arancio','#ff6a1f'],['Viola','#5b2a86'],['Nero','#141518']];
  const FIN=[['gloss','Lucido'],['satin','Satinato'],['matte','Opaco']];
  const st={car:0,c:2,f:'satin'};let L=null,M=null,base=null,W=0,H=0,busy=0;
  const area=$('.ph-img',stu),cv=$('#stu-new',stu),old=$('#stu-old',stu),cx=cv.getContext('2d'),grip=$('.grip',stu),lab=$('#stu-l'),pic=$('img',area);
  $('#stu-car').innerHTML=CARS.map((c,i)=>`<button type="button" data-car="${i}" aria-pressed="${i===st.car}">${c.n}</button>`).join('');
  $('#stu-c').innerHTML=COL.map(([n,c],i)=>`<button class="dot${c?'':' orig'}" type="button" data-i="${i}" style="${c?'background:'+c:''}" aria-label="${n}" title="${n}" aria-pressed="${i===st.c}"></button>`).join('');
  $('#stu-f').innerHTML=FIN.map(([k,n])=>`<button type="button" data-f="${k}" aria-pressed="${k===st.f}">${n}</button>`).join('');
  const load=src=>new Promise((ok,ko)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=ko;i.src=src});
  const lum=c=>.2126*c[0]+.7152*c[1]+.0722*c[2];
  function setLum(C,l){let d=l-lum(C),c=C.map(v=>v+d),Lc=lum(c),n=Math.min(...c),x=Math.max(...c);
    if(n<0)c=c.map(v=>Lc+(v-Lc)*Lc/(Lc-n||1e-6));if(x>1)c=c.map(v=>Lc+(v-Lc)*(1-Lc)/(x-Lc||1e-6));return c.map(v=>Math.max(0,Math.min(1,v)))}
  function paint(){if(!L)return;const hex=COL[st.c][1],img=cx.createImageData(W,H),o=img.data;
    if(!hex){o.set(base);cx.putImageData(img,0,0);return}
    const C=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255),Cl=lum(C),med=CARS[st.car].med;
    const k={gloss:1.35,satin:1,matte:.72}[st.f]*(1-.55*Cl*Cl);
    const N=1024,lut=new Uint8ClampedArray(N*3);for(let q=0;q<N;q++){const v=setLum(C,q/(N-1));lut[q*3]=v[0]*255;lut[q*3+1]=v[1]*255;lut[q*3+2]=v[2]*255}
    for(let i=0,j=0;i<L.length;i++,j+=4){const m=M[i];o[j+3]=255;if(m===0){o[j]=base[j];o[j+1]=base[j+1];o[j+2]=base[j+2];continue}
      const l=L[i];let r=l/med;r=r>6?6:r;let ln=Cl*r**k;
      if(st.f==='gloss'){const e=l-med*1.8;if(e>0)ln+=e*.6}else if(st.f==='matte')ln=ln*.9+Cl*.1;
      if(ln>1)ln=1;const q=(ln*(N-1))|0,a=m/255;
      o[j]=base[j]+(lut[q*3]-base[j])*a;o[j+1]=base[j+1]+(lut[q*3+1]-base[j+1])*a;o[j+2]=base[j+2]+(lut[q*3+2]-base[j+2])*a}
    cx.putImageData(img,0,0);stu.style.setProperty('--film',hex)}
  let pos=0,raf=0;const setPos=p=>{pos=Math.max(0,Math.min(1,p));stu.style.setProperty('--x',(pos*100).toFixed(2)+'%');stu.classList.toggle('laying',pos>0&&pos<1)};
  const sweep=()=>{cancelAnimationFrame(raf);if(RM.matches){setPos(1);return}const t0=performance.now();
    const f=t=>{let p=Math.min(1,(t-t0)/1500);p=p<.5?2*p*p:1-(-2*p+2)**2/2;setPos(p);if(p<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)};
  const say=()=>{const n=COL[st.c][0],fn=FIN.find(f=>f[0]===st.f)[1];lab.textContent=COL[st.c][1]?`${n} · ${fn.toLowerCase()}`:'Originale, com’è uscita dallo studio'};
  const apply=()=>{old.getContext('2d').drawImage(cv,0,0);paint();setPos(0);sweep();say()};
  async function useCar(i){const my=++busy,c=CARS[i];stu.classList.remove('ready');
    const [im,mk]=await Promise.all([load(c.img),load(c.mask)]);if(my!==busy)return;
    W=im.naturalWidth;H=im.naturalHeight;for(const k of [cv,old]){k.width=W;k.height=H}
    const t=document.createElement('canvas');t.width=W;t.height=H;const tx=t.getContext('2d',{willReadFrequently:true});
    tx.drawImage(im,0,0);base=tx.getImageData(0,0,W,H).data;tx.clearRect(0,0,W,H);tx.drawImage(mk,0,0,W,H);const md=tx.getImageData(0,0,W,H).data;
    L=new Float32Array(W*H);M=new Uint8Array(W*H);
    for(let q=0,j=0;q<L.length;q++,j+=4){L[q]=(.2126*base[j]+.7152*base[j+1]+.0722*base[j+2])/255;M[q]=md[j]}
    pic.src=c.img;pic.alt=c.alt;$('.cap',area).textContent=c.cap;area.style.setProperty('--pos',c.pos);
    old.getContext('2d').drawImage(im,0,0);paint();say();stu.classList.add('ready');setPos(0);return true}
  stu.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b===grip)return;
    if(b.dataset.car){st.car=+b.dataset.car;$$('#stu-car button').forEach(x=>x.setAttribute('aria-pressed',x===b));useCar(st.car).then(ok=>ok&&sweep());return}
    if(b.dataset.i){st.c=+b.dataset.i;$$('#stu-c button').forEach(x=>x.setAttribute('aria-pressed',x===b))}
    else if(b.dataset.f){st.f=b.dataset.f;$$('#stu-f button').forEach(x=>x.setAttribute('aria-pressed',x===b))}else return;
    $('#stu-f').classList.toggle('off',!COL[st.c][1]);apply()});
  let drag=false;const at=e=>{const r=area.getBoundingClientRect();setPos((e.clientX-r.left)/r.width)};
  grip.addEventListener('pointerdown',e=>{drag=true;cancelAnimationFrame(raf);grip.setPointerCapture(e.pointerId);stu.classList.add('drag')});
  grip.addEventListener('pointermove',e=>{if(drag)at(e)});
  grip.addEventListener('pointerup',()=>{drag=false;stu.classList.remove('drag');setPos(pos)});
  grip.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();cancelAnimationFrame(raf);setPos(pos+(e.key==='ArrowLeft'?-.05:.05))}});
  useCar(0).then(()=>{const go=new IntersectionObserver(es=>{if(es[0].isIntersecting){setTimeout(sweep,450);go.disconnect()}});go.observe(area)}).catch(()=>stu.classList.add('ready','nocv'));
}

/* gallery (lavori) */
const gal=$('#gal');
if(gal){const items=JSON.parse($('#gal-data').textContent);
  const cats=['Tutti',...new Set(items.map(i=>i.c))];
  $('#gal-f').innerHTML=cats.map((c,i)=>`<button class="chip" type="button" data-cat="${c}" aria-pressed="${i===0}">${c}</button>`).join('');
  gal.innerHTML=items.map(i=>`<figure class="gi${i.img?' big':''}" data-c="${i.c}">${i.img?`<img class="gv" src="${i.img}" alt="${i.t}" loading="lazy">`:`<div class="gv ${i.m}"></div>`}<figcaption><b>${i.t}</b><span>${i.c} · ${i.f}</span></figcaption></figure>`).join('');
  $('#gal-f').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const c=b.dataset.cat;
    $$('button',e.currentTarget).forEach(x=>x.setAttribute('aria-pressed',x===b));
    $$('.gi',gal).forEach(f=>f.hidden=!(c==='Tutti'||f.dataset.c===c))});
}

/* interior before/after + material */
const ba=$('#ba');
if(ba){const r=$('input',ba),d=$('.after',ba);
  const upd=()=>ba.style.setProperty('--p',r.value+'%');r.addEventListener('input',upd);upd();
  $('#mat').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    $$('button',e.currentTarget).forEach(x=>x.setAttribute('aria-pressed',x===b));
    d.className='after '+b.dataset.m;$('#mat-n').textContent=b.textContent.trim()})}

/* window film tint */
const tint=$('#tint');
if(tint){const v=$('#tint-v'),sc=$('#win');const u=()=>{sc.style.setProperty('--t',tint.value/100);v.textContent=tint.value<34?'Più luce':tint.value<67?'Equilibrio':'Più privacy'};tint.addEventListener('input',u);u()}

/* ppf demo */
const pp=$('#ppf');
if(pp){let on=true;const film=$('.film',pp),paint=$('.paint',pp),msg=$('#ppf-msg'),tg=$('#ppf-on');
  const say=t=>msg.textContent=t;
  tg.addEventListener('click',()=>{on=!on;tg.setAttribute('aria-pressed',on);tg.textContent=on?'Con PPF XPEL':'Senza pellicola';film.classList.toggle('off',!on);film.innerHTML='';paint.innerHTML='';say(on?'Pellicola applicata. Lancia qualche sassolino.':'Vernice nuda. Lancia qualche sassolino.')});
  $('#ppf-hit').addEventListener('click',()=>{for(let i=0;i<9;i++){const s=document.createElement('i');s.style.left=(8+Math.random()*84)+'%';s.style.top=(10+Math.random()*78)+'%';s.style.setProperty('--z',(.6+Math.random()*.9).toFixed(2));(on?film:paint).append(s)}
    say(on?'I colpi restano sulla pellicola. Ora prova a toglierla.':'Ogni colpo è una scheggiatura sulla vernice.')});
  $('#ppf-peel').addEventListener('click',()=>{if(!on){say('Non c’è pellicola da togliere: i segni sono sulla vernice.');return}
    film.classList.add('peel');setTimeout(()=>{film.innerHTML='';film.classList.remove('peel');film.classList.add('off');on=false;tg.setAttribute('aria-pressed',false);tg.textContent='Senza pellicola';say('Sotto, la vernice è intatta. La pellicola si sostituisce, la carrozzeria resta originale.')},900)});
}

/* quote form → email */
const qf=$('#qf');
if(qf){const ml=$('#qf-mail'),pv=$('#qf-prev');
  const build=()=>{const g=i=>($('#'+i)?.value||'').trim();
    const l=[`Buongiorno Wrapping Creative, sono ${g('nome')||'…'}.`,`Servizio: ${g('servizio')}`,g('mezzo')&&`Cosa: ${g('mezzo')}`,g('finitura')&&`Finitura: ${g('finitura')}`,g('quando')&&`Quando: ${g('quando')}`,g('tel')&&`Recapito: ${g('tel')}`,g('msg')].filter(Boolean).join('\n');
    pv.textContent=l;ml.href=`mailto:info@wrappingcreative.it?subject=${encodeURIComponent('Richiesta preventivo — '+g('servizio'))}&body=${encodeURIComponent(l)}`};
  qf.addEventListener('input',build);qf.addEventListener('change',build);qf.addEventListener('submit',e=>{e.preventDefault();ml.click()});
  const pre=location.hash.slice(1);
  if(pre){const o=[...$('#servizio').options].find(o=>o.dataset.k===pre);if(o)o.selected=true}
  build()}
}
