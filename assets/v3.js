(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---- language (same key on every page) ---- */
let lang='it';try{lang=localStorage.getItem('form-language')||'it'}catch(e){}
const setLang=l=>{lang=l==='en'?'en':'it';document.documentElement.lang=lang;try{localStorage.setItem('form-language',lang)}catch(e){}
  $$('.lang').forEach(b=>b.classList.toggle('active',b.dataset.lang===lang));
  $$('[data-ph-it]').forEach(el=>el.placeholder=el.dataset[lang==='en'?'phEn':'phIt']);
  const t=document.documentElement.dataset[lang==='en'?'titleEn':'titleIt'];if(t)document.title=t;
  dispatchEvent(new Event('form-lang'))};
$$('.lang').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.lang)));setLang(lang);

/* ---- brand intro: once per session ---- */
const intro=$('.intro');
if(intro){if(RM||document.documentElement.classList.contains('seen'))intro.remove();
  else{try{sessionStorage.setItem('form-intro','1')}catch(e){}
    setTimeout(()=>{intro.classList.add('out');setTimeout(()=>intro.remove(),850)},1150)}}

/* ---- O shape helper (stadium rotated 35°) ---- */
const stad=(cx,cy,w,h,an=35)=>{const r=w/2,a=Math.max(0,h/2-r),t=an*Math.PI/180,ca=Math.cos(t),sa=Math.sin(t),P=[],N=26,pt=(x,y)=>P.push([cx+x*ca-y*sa,cy+x*sa+y*ca]);
  for(let i=0;i<=N;i++){const k=Math.PI*i/N;pt(r*Math.cos(k),-a-r*Math.sin(k))}for(let i=0;i<=N;i++){const k=Math.PI+Math.PI*i/N;pt(r*Math.cos(k),a-r*Math.sin(k))}return P};
const poly=P=>'polygon('+P.map(q=>q[0].toFixed(1)+'px '+q[1].toFixed(1)+'px').join(',')+')',pathd=P=>'M'+P.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join('L')+'Z';
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const tween=(ms,f,done)=>{const t0=performance.now();const k=now=>{const p=Math.min(1,(now-t0)/ms);f(p);if(p<1)requestAnimationFrame(k);else done&&done()};requestAnimationFrame(k)};

/* ---- page arrival: the page opens through the violet O ---- */
{const H=document.documentElement,pg=$('.pg'),ring=$('.vtr');
  if(H.classList.contains('vt')&&pg&&ring&&!RM){const W=innerWidth,Hh=innerHeight,top=-pg.getBoundingClientRect().top,w0=64,h0=104,end=Math.hypot(W,Hh)*1.12/w0,rp=ring.querySelector('path');
    ring.setAttribute('viewBox','0 0 '+W+' '+Hh);
    const draw=p=>{const s=.02+ease(p)*end,P=stad(W/2,Hh/2,w0*s,h0*s,35+(1-ease(p))*25);pg.style.clipPath=pg.style.webkitClipPath=poly(P.map(q=>[q[0],q[1]+top]));rp.setAttribute('d',pathd(P));ring.style.opacity=p>.82?String((1-p)/.18):'1'};
    draw(0);H.classList.remove('vt');H.classList.add('vtj');
    tween(900,draw,()=>{pg.style.clipPath=pg.style.webkitClipPath='';H.classList.remove('vtj')})}
  else H.classList.remove('vt');
  document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||a.target)return;
    const u=new URL(a.href,location.href);if(u.origin!==location.origin||(u.pathname===location.pathname&&u.search===location.search))return;try{sessionStorage.setItem('form-vt','1')}catch(err){}});
  addEventListener('pageshow',e=>{if(e.persisted){H.classList.remove('vt','vtj');if(pg)pg.style.clipPath=pg.style.webkitClipPath=''}})}

/* ---- mobile menu: opens through the O from the burger ---- */
const bg=$('.burger'),mn=$('.mnav');let mstate=0,mrun=0;
const mdraw=(p,bx,by)=>{const W=innerWidth,Hh=innerHeight,w0=46,h0=74,far=Math.hypot(Math.max(bx,W-bx),Math.max(by,Hh-by))*2.3/w0,s=.02+p*far,P=stad(bx,by,w0*s,h0*s,35+(1-p)*40);
  mn.style.clipPath=mn.style.webkitClipPath=poly(P);const e=mn.querySelector('.medge');if(e){e.setAttribute('viewBox','0 0 '+W+' '+Hh);e.querySelector('path').setAttribute('d',pathd(P));e.style.opacity=p>.85?String((1-p)/.15):'1'}};
const setM=open=>{if(!bg||!mn||open===!!mstate)return;mstate=open?1:0;const id=++mrun,r=bg.getBoundingClientRect(),bx=r.left+r.width/2,by=r.top+r.height/2;bg.setAttribute('aria-expanded',open);
  if(open){mn.classList.add('vis');document.body.classList.add('mopen');if(RM){mn.style.clipPath='';return}mdraw(0,bx,by);tween(820,p=>{if(id===mrun)mdraw(ease(p),bx,by)},()=>{if(id===mrun)mn.style.clipPath=mn.style.webkitClipPath=''})}
  else{document.body.classList.remove('mopen');if(RM){mn.classList.remove('vis');return}tween(520,p=>{if(id===mrun)mdraw(1-ease(p),bx,by)},()=>{if(id===mrun)mn.classList.remove('vis')})}};
const close=()=>setM(false);
bg&&bg.addEventListener('click',()=>setM(!mstate));
addEventListener('keydown',e=>{if(e.key==='Escape')close()});
$$('.mnav a').forEach(a=>a.addEventListener('click',()=>{if(a.getAttribute('href').startsWith('#'))close()}));$$('.mnav .ml a').forEach((a,i)=>a.style.setProperty('--i',i));
addEventListener('resize',()=>{if(innerWidth>920&&mstate)close()});

/* ---- reveal on scroll ---- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(el=>io.observe(el));
$$('[data-year]').forEach(el=>el.textContent=new Date().getFullYear());

/* ---- stacked project cards: the card underneath settles back ---- */
const cards=$$('.card');
if(cards.length&&!RM){let ticking=false;
  const upd=()=>{ticking=false;if(innerWidth<=900){cards.forEach(c=>c.style.setProperty('--e',0));return}
    cards.forEach((c,i)=>{const nx=cards[i+1];if(!nx){c.style.transform='';c.style.setProperty('--e',0);return}
      const top=c.getBoundingClientRect().top,ntop=nx.getBoundingClientRect().top,h=c.offsetHeight;
      const p=Math.max(0,Math.min(1,1-(ntop-top)/h));c.style.transform=`scale(${(1-p*.06).toFixed(4)})`;const e=Math.max(0,Math.min(1,p/.5));c.style.setProperty('--e',(e*e*(3-2*e)).toFixed(3));c.style.filter=`brightness(${(1-p*.35).toFixed(3)})`})};
  addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',upd);upd()}

/* ---- laptop: one timeline drives lid, camera and screen ---- */
const box=$('.code-computer');let opened=Promise.resolve();
if(box){const C={rx:57,rz:-36,lid:0,lift:0,on:0},O={rx:63,rz:-21,lid:104,lift:-4,on:1};
  const set=v=>{const s=box.style;s.setProperty('--rx',v.rx.toFixed(2)+'deg');s.setProperty('--rz',v.rz.toFixed(2)+'deg');s.setProperty('--lid',v.lid.toFixed(2)+'deg');s.setProperty('--lift',v.lift.toFixed(2)+'cqh');s.setProperty('--on',v.on.toFixed(3))};
  const lerp=(a,b,t)=>a+(b-a)*t,io3=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,back=t=>1+2.25*Math.pow(t-1,3)+1.25*Math.pow(t-1,2);
  const pose=p=>{const cam=io3(Math.min(1,p*1.15)),l=Math.max(0,Math.min(1,(p-.12)/.78));return{rx:lerp(C.rx,O.rx,cam),rz:lerp(C.rz,O.rz,cam),lift:lerp(C.lift,O.lift,cam),lid:lerp(C.lid,O.lid,back(l)),on:Math.max(0,Math.min(1,(l-.45)/.4))}};
  if(RM)set(O);else{set(C);let mx=0,my=0,tx=0,ty=0,live=true,done=false,t0=0,sc=0;
    const delay=document.documentElement.classList.contains('seen')?450:1700;
    opened=new Promise(res=>{const start=performance.now()+delay,D=2300;
      const loop=now=>{if(live){const p=Math.max(0,Math.min(1,(now-start)/D)),v=pose(p);if(p>=1&&!done){done=true;t0=now;res()}
          tx+=(mx-tx)*.06;ty+=(my-ty)*.06;v.rz+=tx*7+(done?Math.sin((now-t0)/2200)*1.2:0);v.rx+=-ty*4;v.lift+=done?Math.sin((now-t0)/1700)*.6:0;set(v)}
        requestAnimationFrame(loop)};requestAnimationFrame(loop)});
    box.addEventListener('pointermove',e=>{const r=box.getBoundingClientRect();mx=(e.clientX-r.left)/r.width-.5;my=(e.clientY-r.top)/r.height-.5});
    box.addEventListener('pointerleave',()=>{mx=0;my=0});
    new IntersectionObserver(es=>{live=es[0].isIntersecting}).observe(box)}}

/* ---- live code typing ---- */
const lines=$$('.code-content[data-code]');
if(lines.length){const cur=document.createElement('span');cur.className='code-cursor';
  const esc=v=>v.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
  const tint=v=>{if(/^\s*\/\//.test(v))return '<span class="code-comment">'+esc(v)+'</span>';return esc(v).replace(/"[^"]*"?/g,'<strong>$&</strong>').replace(/\b(const|return)\b/g,'<i>$1</i>').replace(/\b(true|false)\b/g,'<em>$1</em>').replace(/\b(design)\b/g,'<span class="lime-code">$1</span>')};
  if(RM)lines.forEach(t=>t.innerHTML=tint(t.dataset.code));
  else{const wait=ms=>new Promise(r=>setTimeout(r,ms));
    (async()=>{await opened;for(;;){for(const t of lines){const s=t.dataset.code;t.textContent='';t.parentElement.append(cur);
          for(let i=0;i<s.length;i++){t.innerHTML=tint(s.slice(0,i+1));await wait(document.hidden?400:22)}await wait(140)}
        await wait(1800);if(box){box.dataset.screen='noi';await wait(4200);box.dataset.screen='tg';await wait(3600);box.dataset.screen='code'}lines.forEach(t=>t.textContent='');await wait(400)}})()}}

/* ---- contact form → Supabase (t-lifeo · form_richieste, insert-only) ---- */
const f=$('#cf');
if(f){const SB='https://qpcvabkbjtvgqxsfjvup.supabase.co/rest/v1/form_richieste',KEY='sb_publishable_hm0QRbp643C8vxTjaaKDyg_H5-odAuk';
  const msg=$('#cf-msg'),btn=$('#cf-send'),wrap=f.closest('.cg');
  const q=new URLSearchParams(location.search).get('offerta');if(q&&$('#offerta')){const o=[...$('#offerta').options].find(o=>o.value===q);if(o)o.selected=true}
  const say=(t,err)=>{msg.textContent=t;msg.className='fmsg'+(err?' err':'')};
  f.addEventListener('submit',async e=>{e.preventDefault();const en=lang==='en',v=id=>($('#'+id)?.value||'').trim();
    if(v('sito_web'))return;
    if(!v('nome')||!/^\S+@\S+\.\S+$/.test(v('email'))){say(en?'Please add your name and a valid email.':'Inserisci nome ed email valida.',true);return}
    btn.disabled=true;say(en?'Sending…':'Invio in corso…');
    const body={nome:v('nome'),email:v('email'),telefono:v('telefono')||null,azienda:v('azienda')||null,tipi:$$('input[name=tipo]:checked').map(i=>i.value),offerta:v('offerta')||null,tempi:v('tempi')||null,messaggio:v('messaggio')||null,lingua:lang,pagina:location.pathname.slice(0,200)};
    try{const r=await fetch(SB,{method:'POST',headers:{'apikey':KEY,'Authorization':'Bearer '+KEY,'Content-Type':'application/json','Prefer':'return=minimal'},body:JSON.stringify(body)});
      if(!r.ok)throw new Error(r.status);wrap.classList.add('sent');f.reset();say('');window.scrollTo({top:wrap.getBoundingClientRect().top+scrollY-120,behavior:'smooth'})}
    catch(err){say(en?'Something went wrong. Write to t.porro@yahoo.com or on WhatsApp.':'Qualcosa non ha funzionato. Scrivi a t.porro@yahoo.com o su WhatsApp.',true)}
    finally{btn.disabled=false}})}

/* ===== v3.1 ===== */
{
const $$=(s,r=document)=>[...r.querySelectorAll(s)],RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* line-by-line heading reveals */
const heads=$$('.sh h2,.big,.cta h2,.ph h1,.nextc h2,.two h2');
const split=el=>{const mk=()=>{const w=document.createElement('span');w.className='wd';const i=document.createElement('span');w.append(i);return[w,i]};
  const walk=n=>{[...n.childNodes].forEach(c=>{
    if(c.nodeType===3){if(c.__glued)return;const parts=c.textContent.split(/(\s+)/);const fr=document.createDocumentFragment();parts.forEach(p=>{if(!p)return;if(/^\s+$/.test(p))fr.append(p);else{const[w,i]=mk();i.textContent=p;fr.append(w)}});c.replaceWith(fr)}
    else if(c.nodeType===1&&/^(EM|I|STRONG|B)$/.test(c.tagName)){const[w,i]=mk();c.replaceWith(w);i.append(c);const nx=w.nextSibling;if(nx&&nx.nodeType===3){const m=nx.textContent.match(/^\S+/);if(m){i.append(m[0]);nx.textContent=nx.textContent.slice(m[0].length)}}}
    else if(c.nodeType===1&&c.tagName!=='BR')walk(c)})};walk(el);el.classList.add('lr')};
const lines=el=>{let top=null,l=-1;$$('.wd',el).forEach(w=>{if(!w.offsetParent)return;const t=w.offsetTop;if(top===null||Math.abs(t-top)>4){l++;top=t}w.style.setProperty('--l',l)})};
if(!RM){heads.forEach(h=>{h.classList.remove('rv');split(h)});
  const go=()=>heads.forEach(lines);(document.fonts?document.fonts.ready:Promise.resolve()).then(go);addEventListener('form-lang',go);addEventListener('resize',go);
  const ob=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');ob.unobserve(e.target)}}),{rootMargin:'0px 0px -10% 0px'});heads.forEach(h=>ob.observe(h))}
/* scroll-driven: portal, parallax, giant drift */
const portal=document.querySelector('.portal-sec'),pars=$$('[data-par]'),giants=$$('.giant p');
if(!RM&&(portal||pars.length||giants.length)){let tick=false;
  const upd=()=>{tick=false;const vh=innerHeight;
    if(portal){const r=portal.getBoundingClientRect(),span=portal.offsetHeight-vh,p=Math.max(0,Math.min(1,-r.top/span));
      const st=portal.querySelector('.portal-sticky'),W=st.clientWidth,H=st.clientHeight,vm=Math.min(W,H),w0=Math.min(vm*.28,240),h0=Math.min(vm*.44,380),need=Math.hypot(W,H)/w0*1.08;
      const e=p<.08?0:Math.pow((p-.08)/.92,2.2),s=1+e*(need-1),rr=w0/2*s,a=Math.max(0,(h0/2-w0/2)*s),cx=W/2,cy=H/2,an=35*Math.PI/180,ca=Math.cos(an),sa=Math.sin(an);
      const pts=[],N=28,pt=(x,y)=>pts.push([cx+x*ca-y*sa,cy+x*sa+y*ca]);
      for(let i=0;i<=N;i++){const t=Math.PI*i/N;pt(rr*Math.cos(t),-a-rr*Math.sin(t))}
      for(let i=0;i<=N;i++){const t=Math.PI+Math.PI*i/N;pt(rr*Math.cos(t),a-rr*Math.sin(t))}
      const poly=pts.map(q=>q[0].toFixed(1)+'px '+q[1].toFixed(1)+'px').join(',');
      const inr=portal.querySelector('.portal-in');inr.style.clipPath=inr.style.webkitClipPath='polygon('+poly+')';
      const ring=portal.querySelector('.portal-ring path');if(ring){const sv=portal.querySelector('.portal-ring');sv.setAttribute('viewBox','0 0 '+W+' '+H);sv.setAttribute('preserveAspectRatio','none');ring.setAttribute('d','M'+pts.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join('L')+'Z')}
      portal.style.setProperty('--p',p.toFixed(3))}
    pars.forEach(el=>{const r=el.getBoundingClientRect(),d=r.top+r.height/2-vh/2;el.style.translate='0 '+Math.max(-60,Math.min(60,d*parseFloat(el.dataset.par))).toFixed(1)+'px'});
    giants.forEach(g=>{const r=g.getBoundingClientRect(),d=(r.top-vh)/(vh+r.height);g.style.setProperty('--gx',(d*28).toFixed(2)+'vw')})};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',upd);upd()}
/* business card tilt */
const bc=document.querySelector('.bcard');
if(bc&&!RM){const c=bc.querySelector('.c');bc.addEventListener('pointermove',e=>{const r=bc.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.setProperty('--ry',(x*28).toFixed(1)+'deg');c.style.setProperty('--rx',(-y*20).toFixed(1)+'deg');c.style.setProperty('--sh',(x*120).toFixed(0)+'%')});
  bc.addEventListener('pointerleave',()=>{c.style.removeProperty('--ry');c.style.removeProperty('--rx');c.style.removeProperty('--sh')})}
}

/* ===== v3.2 ===== */
{
/* 11 + 16 · swipe rows: mark the centred card, sync the dots */
const row=(el,items,dots,num)=>{let raf=0;const upd=()=>{raf=0;const r=el.getBoundingClientRect(),cx=r.left+r.width/2;let best=0,bd=1e9;
    items.forEach((c,i)=>{const b=c.getBoundingClientRect(),d=Math.abs(b.left+b.width/2-cx);if(d<bd){bd=d;best=i}});
    items.forEach((c,i)=>c.classList.toggle('on',i===best));dots.forEach((d,i)=>d.classList.toggle('on',i===best));if(num)num.textContent=best+1};
  el.addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});addEventListener('resize',upd);upd()};
const cw=$('.cards');if(cw)row(cw,$$('.card',cw),$$('.cards+.cdots i'));
$$('[data-deck]').forEach(dk=>{const os=$$('.offer',dk).sort((a,b)=>(b.classList.contains('hot')?1:0)-(a.classList.contains('hot')?1:0));
  const nav=document.createElement('div');nav.className='dkn';nav.setAttribute('aria-hidden','true');
  nav.innerHTML='<span><b>1</b> / '+os.length+'</span><div class="cdots">'+os.map(()=>'<i></i>').join('')+'</div><span><span class="it">Scorri</span><span class="en">Swipe</span> →</span>';dk.before(nav);
  row(dk,os,$$('i',nav),nav.querySelector('b'))});

/* 7 · stepped form */
const fm=$('#cf');
if(fm){const steps=$$('.step',fm);let cur=0;fm.classList.add('js-steps');
  const sn=$('[data-sn]',fm),sl=$('[data-sl]',fm);
  const show=(i,back)=>{steps.forEach((s,k)=>{s.classList.toggle('cur',k===i);s.classList.toggle('bk',!!back)});cur=i;fm.style.setProperty('--sp',i+1);
    if(sn)sn.textContent=i+1;if(sl)sl.textContent=steps[i].dataset[lang==='en'?'labelEn':'labelIt'];
    if(i||back){const t=fm.getBoundingClientRect().top;if(t<80||t>innerHeight*.5)scrollTo({top:scrollY+t-110,behavior:'smooth'});
      const f=steps[i].querySelector('input:not([type=checkbox]):not([tabindex="-1"]),textarea');if(f&&matchMedia('(pointer:fine)').matches)setTimeout(()=>f.focus({preventScroll:true}),350)}};
  fm.addEventListener('click',e=>{if(e.target.closest('.next')){e.preventDefault();show(Math.min(cur+1,steps.length-1))}else if(e.target.closest('.back')){e.preventDefault();show(Math.max(cur-1,0),true)}});
  fm.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.tagName==='INPUT'&&e.target.type!=='checkbox'&&cur<steps.length-1){e.preventDefault();show(cur+1)}});
  fm.addEventListener('submit',()=>{setTimeout(()=>{const m=$('#cf-msg');if(m&&m.classList.contains('err')){const n=$('.nav',steps[cur]);n&&(n.classList.remove('shake'),void n.offsetWidth,n.classList.add('shake'))}},30)});
  new MutationObserver(()=>{if(fm.closest('.sent'))show(0)}).observe(fm.closest('.cg')||fm,{attributes:true,attributeFilter:['class']});
  addEventListener('form-lang',()=>show(cur));show(0)}

/* 15 · sticky "Parliamone" */
const cx=$('.cta-fix');
if(cx){if(/contatti/.test(location.pathname))cx.setAttribute('href','#cf');
  const zones=$$('#cf,.vf,.cform,.done,.curtain');const vis=new Set();
  const up=()=>cx.classList.toggle('show',scrollY>innerHeight*.7&&!vis.size);
  const ob=new IntersectionObserver(es=>{es.forEach(e=>e.isIntersecting?vis.add(e.target):vis.delete(e.target));up()});zones.forEach(z=>ob.observe(z));
  addEventListener('scroll',up,{passive:true});up()}

/* 19 · background colour morph between sections */
const secs=[...$$('main>section'),$('footer.vf')].filter(Boolean);
if(secs.length>1&&!RM){const rgb=v=>{const m=v.match(/[\d.]+/g)||[0,0,0,0];return m.map(Number)};
  const base=rgb(getComputedStyle(document.body).backgroundColor);
  const own=secs.map(s=>{const c=getComputedStyle(s),b=rgb(c.backgroundColor);return{bg:(b.length>3&&b[3]===0)?base.slice(0,3):b.slice(0,3),fg:rgb(c.color).slice(0,3)}});
  const tr=[];secs.forEach((s,i)=>{if(i&&own[i].bg.join()!==own[i-1].bg.join())tr.push({s,a:own[i-1],b:own[i]})});
  const mix=(x,y,t)=>'rgb('+x.map((v,k)=>Math.round(v+(y[k]-v)*t)).join(',')+')';
  let raf=0;const upd=()=>{raf=0;const vh=innerHeight;tr.forEach(o=>{const r=o.s.getBoundingClientRect();let t=Math.max(0,Math.min(1,(vh-r.top)/(vh*.55)));t=t*t*(3-2*t);
      if(t===o.t)return;o.t=t;if(t>=1){o.s.style.backgroundColor='';o.s.style.color=''}else{o.s.style.backgroundColor=mix(o.a.bg,o.b.bg,t);o.s.style.color=mix(o.a.fg,o.b.fg,t)}})};
  addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});addEventListener('resize',upd);upd()}

/* 18 · gentle snapping for the portal and the giant lines */
if(!RM){const portal=$('.portal-sec'),giants=$$('.giant');
  if(portal){let touching=false,dir=1,ly=scrollY,tm=0,busy=false;
    const go=y=>{busy=true;scrollTo({top:Math.round(y),behavior:'smooth'});setTimeout(()=>busy=false,800)};
    const snap=()=>{if(touching||busy)return;const vh=innerHeight;
      if(portal){const top=portal.getBoundingClientRect().top+scrollY,span=portal.offsetHeight-vh,p=(scrollY-top)/span;if(span>0&&p>.04&&p<.96){go(dir>0?top+span:top);return}}
};
    const sched=()=>{clearTimeout(tm);tm=setTimeout(snap,200)};
    addEventListener('touchstart',()=>{touching=true},{passive:true});addEventListener('touchend',()=>{touching=false;sched()},{passive:true});
    addEventListener('scroll',()=>{const y=scrollY;if(Math.abs(y-ly)>2)dir=y>ly?1:-1;ly=y;sched()},{passive:true})}}

/* 20 · elastic FAQ */
if(!RM)$$('.faq details').forEach(d=>{const s=$('summary',d),p=$('p',d);if(!s||!p)return;
  s.addEventListener('click',e=>{e.preventDefault();if(d.classList.contains('cl'))return;
    if(d.open){const h=p.offsetHeight;d.classList.add('cl');const an=p.animate([{height:h+'px',opacity:1,paddingBottom:'26px'},{height:'0px',opacity:0,paddingBottom:'0px'}],{duration:360,easing:'cubic-bezier(.6,0,.4,1)'});an.onfinish=()=>{d.open=false;d.classList.remove('cl')}}
    else{d.open=true;const h=p.offsetHeight;p.animate([{height:'0px',opacity:0,paddingBottom:'0px',transform:'translateY(-10px)'},{height:(h*1.07)+'px',opacity:1,paddingBottom:'26px',transform:'none',offset:.55},{height:(h*.985)+'px',offset:.8},{height:h+'px'}],{duration:700,easing:'cubic-bezier(.2,.8,.2,1)'})}})});

/* 9 · living footer: Genoa clock + letters */
$$('[data-clock]').forEach(ck=>{const tm=$('[data-time]',ck),st=$('[data-st]',ck);
  const tick=()=>{const pr={};new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Rome',hour:'2-digit',minute:'2-digit',weekday:'short',hourCycle:'h23'}).formatToParts(new Date()).forEach(x=>pr[x.type]=x.value);
    const h=+pr.hour,wd=pr.weekday,en=lang==='en',sun=wd==='Sun',sat=wd==='Sat',on=!sun&&h>=9&&h<20;tm.textContent=pr.hour+':'+pr.minute;ck.classList.toggle('on',on);
    st.textContent=on?(en?'Available now':'Disponibili ora'):(h<9&&!sun)?(en?'We reply from 9:00':'Rispondiamo dalle 9'):(sun||sat)?(en?'We reply on Monday':'Rispondiamo lunedì'):(en?'We reply tomorrow':'Rispondiamo domani')};
  tick();setInterval(tick,30000);addEventListener('form-lang',tick)});
const hg=$('.vf .huge');
if(hg&&!RM){const ls=$$('b,span',hg);ls.forEach((l,i)=>l.style.setProperty('--i',i));hg.classList.add('rise');
  new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){requestAnimationFrame(()=>{hg.classList.remove('rise');hg.classList.add('up');setTimeout(()=>hg.classList.remove('up'),1400)});o.disconnect()}},{threshold:.35}).observe(hg);
  const move=(x,y)=>ls.forEach(l=>{const r=l.getBoundingClientRect(),dx=x-(r.left+r.width/2),dy=y-(r.top+r.height/2),k=Math.max(0,1-Math.hypot(dx,dy)/(r.width*1.7));
    l.style.setProperty('--y',(-k*16).toFixed(1)+'%');l.style.setProperty('--s',(1+k*.07).toFixed(3));if(l.tagName==='SPAN')l.style.setProperty('--r',(dx/r.width*18).toFixed(1)+'deg')});
  const reset=()=>ls.forEach(l=>['--y','--s','--r'].forEach(v=>l.style.removeProperty(v)));
  hg.addEventListener('pointermove',e=>move(e.clientX,e.clientY));hg.addEventListener('pointerleave',reset);hg.addEventListener('pointercancel',reset);
  hg.addEventListener('pointerdown',e=>{const l=e.target.closest('b,span');if(!l)return;l.classList.remove('hop');void l.offsetWidth;l.classList.add('hop');if(navigator.vibrate)navigator.vibrate(8)});
  ls.forEach(l=>l.addEventListener('animationend',()=>l.classList.remove('hop')))}
}

/* ===== v3.3 ===== */
{
const FINE=matchMedia('(pointer:fine)').matches;
/* D4 · header hides on the way down */
const vh=$('.vh');
if(vh){let ly=scrollY;addEventListener('scroll',()=>{const y=scrollY,d=y-ly;if(Math.abs(d)<6)return;
  vh.classList.toggle('away',innerWidth>920&&d>0&&y>260&&!document.body.classList.contains('mopen'));ly=y},{passive:true})}

/* D3 · projects index preview */
const pidx=$('.pidx'),pp=$('.pprev');
if(pidx&&pp&&FINE&&!RM){const pvs=$$('.pv',pp);let x=innerWidth/2,y=innerHeight/2,cx=x,cy=y,run=false,on=false;
  const loop=()=>{cx+=(x-cx)*.14;cy+=(y-cy)*.14;const rt=Math.max(-8,Math.min(8,(x-cx)*.05));pp.style.setProperty('--x',cx.toFixed(1)+'px');pp.style.setProperty('--y',cy.toFixed(1)+'px');pp.style.setProperty('--rt',rt.toFixed(2)+'deg');
    if(on||Math.abs(x-cx)>.5)requestAnimationFrame(loop);else run=false};
  pidx.addEventListener('pointermove',e=>{x=e.clientX;y=e.clientY;if(!run){run=true;requestAnimationFrame(loop)}});
  $$('a',pidx).forEach(a=>{a.addEventListener('pointerenter',e=>{if(!on){cx=x=e.clientX;cy=y=e.clientY}on=true;pidx.classList.add('hov');pp.classList.add('on');pvs.forEach(v=>v.classList.toggle('on',v.classList.contains(a.dataset.prev)))})});
  pidx.addEventListener('pointerleave',()=>{on=false;pidx.classList.remove('hov');pp.classList.remove('on')})}

/* D5 · offers tilt + light */
if(FINE&&!RM)$$('.offer').forEach(o=>{o.addEventListener('pointermove',e=>{if(innerWidth<=1000)return;const r=o.getBoundingClientRect(),px=(e.clientX-r.left)/r.width,py=(e.clientY-r.top)/r.height;
    o.classList.add('tilt');o.style.setProperty('--ty',((px-.5)*10).toFixed(2)+'deg');o.style.setProperty('--tx',(-(py-.5)*8).toFixed(2)+'deg');o.style.setProperty('--lx',(px*100).toFixed(1)+'%');o.style.setProperty('--ly',(py*100).toFixed(1)+'%')});
  o.addEventListener('pointerleave',()=>{o.classList.remove('tilt');['--tx','--ty'].forEach(v=>o.style.removeProperty(v))})});

/* D6 + E9 · scroll-driven curtain and timeline */
const curt=$$('.curtain'),phs=$$('.phases');
phs.forEach(ph=>{ph.classList.add('js');const tl=document.createElement('i');tl.className='tl';tl.innerHTML='<i></i>';ph.prepend(tl);$$('.phase',ph).forEach(f=>{const d=document.createElement('b');d.className='dot';f.prepend(d)})});
if(curt.length||phs.length){let raf=0;
  const upd=()=>{raf=0;const H=innerHeight;
    curt.forEach(c=>{const r=c.getBoundingClientRect(),span=r.height-H;let p=span>0?Math.max(0,Math.min(1,-r.top/(span*.7))):1;p=RM?1:p*p*(3-2*p);c.style.setProperty('--c',p.toFixed(3))});
    phs.forEach(ph=>{const tl=ph.firstElementChild,r=tl.getBoundingClientRect(),vert=r.height>r.width;
      const p=RM?1:vert?Math.max(0,Math.min(1,(H*.62-r.top)/r.height)):Math.max(0,Math.min(1,(H*.78-ph.getBoundingClientRect().top)/(H*.45)));
      ph.style.setProperty('--tp',p.toFixed(3));
      $$('.phase',ph).forEach(f=>{const d=f.firstElementChild.getBoundingClientRect(),at=vert?(d.top+d.height/2-r.top)/r.height:(d.left+d.width/2-r.left)/r.width;f.classList.toggle('lit',p>=at-.01)})})};
  addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});addEventListener('resize',upd);upd()}

/* E7 · playable 404: throw the O */
const ball=$('.e404 .ball'),slot=$('.e404 .slot');
if(ball&&slot){const sec=$('.e404'),box=()=>sec.getBoundingClientRect();let W,Hh,x,y,vx=0,vy=0,drag=null,live=false,ang=35,va=0,last=0;
  const size=()=>{const s=slot.getBoundingClientRect(),b=box(),w=s.width*.92,h=s.height*1.05;ball.style.width=w+'px';ball.style.height=h+'px';ball.style.borderWidth=Math.max(6,w*.19)+'px';W=b.width;Hh=b.height;return{s,b,w,h}};
  const home=()=>{const{s,b,w,h}=size();x=s.left-b.left+(s.width-w)/2;y=s.top-b.top+(s.height-h)/2;vx=vy=0;ang=35;draw()};
  const draw=()=>{ball.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px) rotate('+ang.toFixed(1)+'deg)'};
  const step=t=>{if(!live)return;const dt=Math.min(.033,(t-(last||t))/1000)||.016;last=t;const w=ball.offsetWidth,h=ball.offsetHeight,r=Math.max(w,h)/2;
    if(!drag){vy+=2400*dt;x+=vx*dt;y+=vy*dt;ang+=va*dt;va*=.995;
      if(x<0){x=0;vx=-vx*.78;va=-va}if(x>W-w){x=W-w;vx=-vx*.78;va=-va}
      if(y<0){y=0;vy=-vy*.78}if(y>Hh-h){y=Hh-h;vy=-vy*.72;vx*=.96;va=vx*.6;if(Math.abs(vy)<40)vy=0}}
    draw();requestAnimationFrame(step)};
  const start=()=>{if(!live){live=true;last=0;requestAnimationFrame(step)}};
  ball.addEventListener('pointerdown',e=>{e.preventDefault();ball.setPointerCapture(e.pointerId);const b=box();drag={ox:e.clientX-b.left-x,oy:e.clientY-b.top-y,px:e.clientX,py:e.clientY,t:performance.now()};vx=vy=0;start()});
  ball.addEventListener('pointermove',e=>{if(!drag)return;const b=box(),now=performance.now(),dt=Math.max(8,now-drag.t)/1000;
    vx=vx*.4+((e.clientX-drag.px)/dt)*.6;vy=vy*.4+((e.clientY-drag.py)/dt)*.6;drag.px=e.clientX;drag.py=e.clientY;drag.t=now;
    x=Math.max(0,Math.min(W-ball.offsetWidth,e.clientX-b.left-drag.ox));y=Math.max(0,Math.min(Hh-ball.offsetHeight,e.clientY-b.top-drag.oy))});
  const up=()=>{if(!drag)return;drag=null;vx=Math.max(-3200,Math.min(3200,vx));vy=Math.max(-3200,Math.min(3200,vy));va=vx*.5};
  ball.addEventListener('pointerup',up);ball.addEventListener('pointercancel',up);
  ball.addEventListener('dblclick',()=>{live=false;home()});
  (document.fonts?document.fonts.ready:Promise.resolve()).then(()=>{home();if(!RM)setTimeout(()=>{vy=-900;vx=(Math.random()-.5)*700;va=260;start()},1200)});
  addEventListener('resize',()=>{const{b}=size();x=Math.min(x,W-ball.offsetWidth);y=Math.min(y,Hh-ball.offsetHeight);draw()})}
}
})();
