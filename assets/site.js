{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const WA='393913834154';

/* menu */
const bg=$('.burger');
if(bg)bg.addEventListener('click',()=>{const o=document.body.classList.toggle('open');bg.setAttribute('aria-expanded',o)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('open')){document.body.classList.remove('open');bg&&bg.setAttribute('aria-expanded',false)}});

/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(el=>io.observe(el));
$$('[data-year]').forEach(el=>el.textContent=new Date().getFullYear());

/* ---------- colour helpers ---------- */
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,t)=>{const A=hx(a),B=hx(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*t).toString(16).padStart(2,'0')).join('')};
const lum=h=>{const[r,g,b]=hx(h);return(.299*r+.587*g+.114*b)/255};

/* ---------- the car ---------- */
const BODY='M70,300 C55,290 52,262 66,246 C90,222 200,205 360,186 C400,150 440,118 490,108 C560,96 640,98 690,108 C740,120 780,148 812,170 C860,174 905,178 926,190 C944,204 946,250 936,292 L835,300 A76,76 0 0 0 685,300 L322,300 A76,76 0 0 0 170,300 Z';
const GLASS='M394,183 C426,151 460,127 500,119 C562,110 628,111 672,120 C712,129 748,151 778,171 Z';
const COLORS=[['Oltremare','#2230f0'],['Rosso corsa','#c8102e'],['Nero','#18191c'],['Bianco perla','#efeee9'],['Verde inglese','#1f4d3a'],['Arancio','#ff6a1f'],['Grigio Nardo','#8e9196'],['Viola','#5b2a86']];
const STYLES=[['solid','Tinta unita'],['racing','Livrea racing'],['camo','Camo'],['carbon','Carbonio'],['fleet','Grafica flotta']];
const FIN=[['gloss','Lucido'],['satin','Satinato'],['matte','Opaco']];
let uid=0;

function rnd(seed){let s=seed>>>0||1;return()=>(s=(s*1664525+1013904223)>>>0)/4294967296}
function livery(st,id){
  const c=st.color,dk=lum(c)<.5;
  if(st.style==='carbon')return`<rect width="1000" height="380" fill="url(#cb${id})"/><rect width="1000" height="380" fill="${c}" opacity=".22"/>`;
  if(st.style==='fleet'){const b=lum(c)>.8?'#2230f0':c;return`<rect width="1000" height="380" fill="#f6f6f3"/><path d="M0,236 L1000,206 L1000,250 L0,284 Z" fill="${b}"/><path d="M0,292 L1000,258 L1000,266 L0,300 Z" fill="${mix(b,'#000000',.35)}"/><text x="420" y="214" font-family="Schibsted Grotesk,system-ui,sans-serif" font-weight="800" font-size="40" letter-spacing="-1.5" fill="${b}">LA TUA AZIENDA</text><text x="424" y="243" font-family="Schibsted Grotesk,system-ui,sans-serif" font-weight="600" font-size="17" fill="#fff">tuosito.it · il tuo numero</text>`}
  let s=`<rect width="1000" height="380" fill="${c}"/>`;
  if(st.style==='racing'){const a=lum(c)>.8?'#2230f0':'#ffffff',b2=c==='#2230f0'?'#ff6a1f':(lum(c)>.8?'#c8102e':'#2230f0');
    s+=`<path d="M0,262 L1000,150 L1000,198 L0,312 Z" fill="${a}"/><path d="M0,322 L1000,206 L1000,222 L0,338 Z" fill="${b2}"/><path d="M470,0 L560,0 L410,380 L320,380 Z" fill="${a}" opacity=".0"/><circle cx="548" cy="232" r="40" fill="${lum(c)>.8?'#18191c':'#fff'}"/><text x="548" y="248" text-anchor="middle" font-family="Schibsted Grotesk,system-ui,sans-serif" font-weight="800" font-size="44" letter-spacing="-2" fill="${lum(c)>.8?'#fff':'#18191c'}">27</text>`}
  if(st.style==='camo'){const r=rnd(7),t=[mix(c,'#000000',.38),mix(c,'#ffffff',.3),mix(c,'#000000',.65)];
    for(let i=0;i<58;i++){const x=r()*1040-20,y=r()*300+60,w=30+r()*70,h=18+r()*36;
      s+=`<path d="M${x},${y} q${w*.5},${-h} ${w},0 q${w*.3},${h*.8} ${-w*.2},${h} q${-w*.6},${h*.3} ${-w*.8},${-h}z" fill="${t[i%3]}" transform="rotate(${(r()*40-20).toFixed(1)} ${x} ${y})"/>`}}
  return s;
}
function finish(f,id){const a={gloss:[.62,.9],satin:[.26,.25],matte:[.07,0]}[f];
  return`<rect width="1000" height="380" fill="url(#hl${id})" opacity="${a[0]}"/><path d="M60,232 C300,196 600,170 940,186 L940,200 C600,184 300,210 60,246 Z" fill="#fff" opacity="${a[1]*.35}"/><rect width="1000" height="380" fill="url(#sh${id})"/>`}
function wheel(x){let sp='';for(let k=0;k<5;k++)sp+=`<rect x="${x-5}" y="246" width="10" height="44" rx="4" fill="#c9ccd2" transform="rotate(${k*72} ${x} 292)"/>`;
  return`<circle cx="${x}" cy="292" r="64" fill="#121314"/><circle cx="${x}" cy="292" r="46" fill="#2a2c31"/>${sp}<path d="M${x-30},262 a42,42 0 0 1 40,-8" stroke="#2230f0" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="${x}" cy="292" r="9" fill="#9a9ea6"/>`}
function carSVG(st,cls=''){const id=++uid;
  return`<svg class="car ${cls}" viewBox="40 70 920 300" role="img" aria-label="Auto sportiva con livrea ${STYLES.find(s=>s[0]===st.style)[1].toLowerCase()}"><defs>
<clipPath id="bd${id}"><path d="${BODY}"/></clipPath><clipPath id="wp${id}"><rect x="0" y="0" width="0" height="380"/></clipPath>
<pattern id="cb${id}" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#1b1c20"/><rect width="7" height="7" fill="#33353b"/><rect x="7" y="7" width="7" height="7" fill="#33353b"/><rect y="7" width="7" height="2" fill="#0003"/></pattern>
<linearGradient id="hl${id}" x1="0" y1="0" x2="0" y2="1"><stop offset=".15" stop-color="#fff"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="sh${id}" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-opacity="0"/><stop offset=".92" stop-opacity=".42"/></linearGradient>
<linearGradient id="gl${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a6272"/><stop offset=".5" stop-color="#1a1d24"/><stop offset="1" stop-color="#0e1014"/></linearGradient></defs>
<ellipse cx="500" cy="358" rx="450" ry="13" fill="#000" opacity=".18"/>
<g clip-path="url(#bd${id})"><g class="lo">${livery(st,id)}</g><g class="ln" clip-path="url(#wp${id})"></g><g class="fn">${finish(st.finish,id)}</g><rect class="sq" x="-20" y="0" width="6" height="380" fill="#fff" opacity="0"/></g>
<path d="${BODY}" fill="none" stroke="#000" stroke-opacity=".28" stroke-width="2"/>
<path d="${GLASS}" fill="url(#gl${id})"/><path d="M600,112 L616,112 L606,176 L590,177 Z" fill="#0b0c10"/><path d="M430,170 C460,140 500,124 540,120 L520,128 C488,136 458,152 440,170 Z" fill="#fff" opacity=".22"/>
<path d="M402,183 C392,172 398,163 414,164 L430,170 L420,185 Z" fill="#0f1014"/>
<path d="M404,190 L412,296 M642,178 C650,230 652,266 648,298" stroke="#000" stroke-opacity=".3" stroke-width="2" fill="none"/>
<rect x="590" y="200" width="34" height="7" rx="3.5" fill="#000" opacity=".35"/>
<path d="M66,250 C80,236 110,229 150,225 L142,240 C114,244 90,251 70,259 Z" fill="#eef3fb"/><path d="M910,182 L937,193 L939,214 L913,207 Z" fill="#d1132f"/>
<path d="M64,286 L170,292 M835,294 L934,288" stroke="#000" stroke-opacity=".45" stroke-width="5" stroke-linecap="round"/>
${wheel(246)}${wheel(760)}</svg>`}

function wipe(svg,st){const ln=$('.ln',svg),lo=$('.lo',svg),r=$('clipPath rect',svg),sq=$('.sq',svg),id=$('pattern',svg).id.slice(2);
  ln.innerHTML=livery(st,id);$('.fn',svg).innerHTML=finish(st.finish,id);
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){lo.innerHTML=ln.innerHTML;ln.innerHTML='';return}
  const t0=performance.now(),D=950;cancelAnimationFrame(svg._raf);
  const step=t=>{let p=Math.min(1,(t-t0)/D);p=1-(1-p)**3;const x=60+p*900;r.setAttribute('width',p>=1?1000:x);sq.setAttribute('x',x-3);sq.setAttribute('opacity',p<1?.9:0);
    if(p<1)svg._raf=requestAnimationFrame(step);else{lo.innerHTML=ln.innerHTML;ln.innerHTML='';r.setAttribute('width',0)}};
  svg._raf=requestAnimationFrame(step)}

/* livery lab */
const lab=$('#lab');
if(lab){const st={style:'racing',color:'#2230f0',finish:'gloss'};
  const stage=$('.stage',lab);stage.insertAdjacentHTML('afterbegin',carSVG(st));
  const sty=$('#sty'),col=$('#col'),fin=$('#fin'),out=$('#lab-out'),cta=$('#lab-wa');
  sty.innerHTML=STYLES.map(([k,n])=>`<button class="chip" type="button" data-k="${k}" aria-pressed="${k===st.style}">${n}</button>`).join('');
  col.innerHTML=COLORS.map(([n,c])=>`<button class="dot" type="button" data-c="${c}" style="background:${c}" aria-label="${n}" title="${n}" aria-pressed="${c===st.color}"></button>`).join('');
  fin.innerHTML=FIN.map(([k,n])=>`<button class="chip" type="button" data-f="${k}" aria-pressed="${k===st.finish}">${n}</button>`).join('');
  const txt=()=>{const cn=COLORS.find(x=>x[1]===st.color)[0],sn=STYLES.find(x=>x[0]===st.style)[1],fn=FIN.find(x=>x[0]===st.finish)[1];
    out.textContent=`${sn} · ${cn} · ${fn}`;
    cta.href=`https://wa.me/${WA}?text=${encodeURIComponent(`Ciao Wrapping Creative! Mi piace questa idea dal vostro Livery lab: ${sn}, colore ${cn}, finitura ${fn.toLowerCase()}. Posso avere un preventivo?`)}`};
  const set=(box,attr,k)=>{$$('button',box).forEach(b=>b.setAttribute('aria-pressed',b.dataset[attr]===k))};
  lab.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    if(b.dataset.k){st.style=b.dataset.k;set(sty,'k',st.style)}else if(b.dataset.c){st.color=b.dataset.c;set(col,'c',st.color)}else if(b.dataset.f){st.finish=b.dataset.f;set(fin,'f',st.finish)}else return;
    wipe($('svg',stage),st);txt()});
  txt();
  /* first application on load */
  const first={...st};st.style='solid';st.color='#efeee9';$('.lo',stage).innerHTML=livery(st,$('pattern',stage).id.slice(2));Object.assign(st,first);setTimeout(()=>wipe($('svg',stage),st),700);
}

/* gallery (lavori) */
const gal=$('#gal');
if(gal){const items=JSON.parse($('#gal-data').textContent);
  const cats=['Tutti',...new Set(items.map(i=>i.c))];
  $('#gal-f').innerHTML=cats.map((c,i)=>`<button class="chip" type="button" data-cat="${c}" aria-pressed="${i===0}">${c}</button>`).join('');
  gal.innerHTML=items.map(i=>`<figure class="gi" data-c="${i.c}">${i.car?`<div class="gv car-bg">${carSVG(i.car)}</div>`:`<div class="gv ${i.m}"></div>`}<figcaption><b>${i.t}</b><span>${i.c} · ${i.f}</span></figcaption></figure>`).join('');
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
