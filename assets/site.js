{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const WA='393913834154';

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

/* ---------- studio: recolour the real car, laid with a squeegee ---------- */
const stu=$('#studio');
if(stu){
  const COL=[['Originale',null],['Oltremare','#2230f0'],['Rosso corsa','#c8102e'],['Verde inglese','#1f4d3a'],['Bianco perla','#efeee9'],['Grigio Nardo','#8e9196'],['Arancio','#ff6a1f'],['Viola','#5b2a86']];
  const FIN=[['gloss','Lucido'],['satin','Satinato'],['matte','Opaco']];
  const st={c:2,f:'satin'};let L=null,M=null,base=null,W=0,H=0;
  const cv=$('#stu-new',stu),cx=cv.getContext('2d'),grip=$('.grip',stu),lab=$('#stu-l'),cta=$('#stu-wa');
  $('#stu-c').innerHTML=COL.map(([n,c],i)=>`<button class="dot${c?'':' orig'}" type="button" data-i="${i}" style="${c?'background:'+c:''}" aria-label="${n}" title="${n}" aria-pressed="${i===st.c}"></button>`).join('');
  $('#stu-f').innerHTML=FIN.map(([k,n])=>`<button type="button" data-f="${k}" aria-pressed="${k===st.f}">${n}</button>`).join('');
  const load=src=>new Promise((ok,ko)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=ko;i.src=src});
  function paint(){if(!L)return;const c=COL[st.c][1],img=cx.createImageData(W,H),o=img.data;
    if(!c){o.set(base);cx.putImageData(img,0,0);return}
    const C=[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)/255),lu=.2126*C[0]+.7152*C[1]+.0722*C[2];
    const [ex,sp,th]={gloss:[1.3,2.2,.5],satin:[1,.8,.6],matte:[.85,.15,.72]}[st.f],b0=.14+.4*lu*lu,g=1.15-.42*lu;
    for(let i=0,j=0;i<L.length;i++,j+=4){const m=M[i];if(m===0){o[j]=base[j];o[j+1]=base[j+1];o[j+2]=base[j+2];o[j+3]=255;continue}
      let t=(L[i]-.04)/.62;t=t<0?0:t>1?1:t;const s=t**ex,h=t>th?((t-th)**2)*sp*4:0,a=m/255;
      for(let k=0;k<3;k++){let v=(C[k]*(b0+g*s)+h)*255;v=v>255?255:v;o[j+k]=base[j+k]*(1-a)+v*a}o[j+3]=255}
    cx.putImageData(img,0,0)}
  let pos=0,raf=0;const setPos=p=>{pos=Math.max(0,Math.min(1,p));stu.style.setProperty('--x',(pos*100).toFixed(2)+'%')};
  const sweep=()=>{cancelAnimationFrame(raf);if(RM.matches){setPos(1);return}const t0=performance.now();
    const f=t=>{let p=Math.min(1,(t-t0)/1300);p=1-(1-p)**3;setPos(p);if(p<1)raf=requestAnimationFrame(f)};raf=requestAnimationFrame(f)};
  const say=()=>{const n=COL[st.c][0],fn=FIN.find(f=>f[0]===st.f)[1];lab.textContent=COL[st.c][1]?`${n} · ${fn.toLowerCase()}`:'Originale · come uscita dallo studio';
    cta.href=`https://wa.me/${WA}?text=${encodeURIComponent(`Ciao Wrapping Creative! Ho provato sul vostro sito il colore ${n}${COL[st.c][1]?', finitura '+fn.toLowerCase():''}. Posso avere un preventivo per la mia auto?`)}`};
  const apply=()=>{$('#stu-old',stu).getContext('2d').drawImage(cv,0,0);paint();setPos(0);sweep();say()};
  stu.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    if(b.dataset.i){st.c=+b.dataset.i;$$('#stu-c button').forEach(x=>x.setAttribute('aria-pressed',x===b))}
    else if(b.dataset.f){st.f=b.dataset.f;$$('#stu-f button').forEach(x=>x.setAttribute('aria-pressed',x===b))}else return;
    $('#stu-f').classList.toggle('off',!COL[st.c][1]);apply()});
  /* drag the squeegee */
  const area=$('.ph-img',stu);let drag=false;
  const at=e=>{const r=area.getBoundingClientRect();setPos((e.clientX-r.left)/r.width)};
  grip.addEventListener('pointerdown',e=>{drag=true;cancelAnimationFrame(raf);grip.setPointerCapture(e.pointerId);stu.classList.add('drag')});
  grip.addEventListener('pointermove',e=>{if(drag)at(e)});
  grip.addEventListener('pointerup',()=>{drag=false;stu.classList.remove('drag')});
  grip.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();cancelAnimationFrame(raf);setPos(pos+(e.key==='ArrowLeft'?-.05:.05))}});
  Promise.all([load(stu.dataset.img),load(stu.dataset.mask)]).then(([im,mk])=>{W=im.naturalWidth;H=im.naturalHeight;
    for(const c of [cv,$('#stu-old',stu)]){c.width=W;c.height=H}
    const t=document.createElement('canvas');t.width=W;t.height=H;const tx=t.getContext('2d',{willReadFrequently:true});
    tx.drawImage(im,0,0);base=tx.getImageData(0,0,W,H).data;tx.clearRect(0,0,W,H);tx.drawImage(mk,0,0,W,H);const md=tx.getImageData(0,0,W,H).data;
    L=new Float32Array(W*H);M=new Uint8Array(W*H);
    for(let i=0,j=0;i<L.length;i++,j+=4){L[i]=(.2126*base[j]+.7152*base[j+1]+.0722*base[j+2])/255;M[i]=md[j]}
    $('#stu-old',stu).getContext('2d').drawImage(im,0,0);paint();say();stu.classList.add('ready');
    const go=new IntersectionObserver(es=>{if(es[0].isIntersecting){setTimeout(sweep,500);go.disconnect()}});go.observe(area)
  }).catch(()=>{stu.classList.add('ready','nocv')});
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

/* quote form → WhatsApp / email */
const qf=$('#qf');
if(qf){const wa=$('#qf-wa'),ml=$('#qf-mail'),pv=$('#qf-prev');
  const build=()=>{const g=i=>($('#'+i)?.value||'').trim();
    const l=[`Ciao Wrapping Creative, sono ${g('nome')||'…'}.`,`Servizio: ${g('servizio')}`,g('mezzo')&&`Cosa: ${g('mezzo')}`,g('finitura')&&`Finitura: ${g('finitura')}`,g('quando')&&`Quando: ${g('quando')}`,g('msg')].filter(Boolean).join('\n');
    pv.textContent=l;wa.href=`https://wa.me/${WA}?text=${encodeURIComponent(l)}`;ml.href=`mailto:info@wrappingcreative.it?subject=${encodeURIComponent('Richiesta preventivo — '+g('servizio'))}&body=${encodeURIComponent(l)}`};
  qf.addEventListener('input',build);qf.addEventListener('change',build);qf.addEventListener('submit',e=>{e.preventDefault();wa.click()});
  const pre=new URLSearchParams(location.search).get('s')||location.hash.slice(1);
  if(pre){const o=[...$('#servizio').options].find(o=>o.dataset.k===pre);if(o)o.selected=true}
  build()}
}
