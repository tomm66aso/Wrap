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

/* ---- mobile menu ---- */
const bg=$('.burger');
const close=()=>{document.body.classList.remove('mopen');bg&&bg.setAttribute('aria-expanded','false')};
bg&&bg.addEventListener('click',()=>{const o=document.body.classList.toggle('mopen');bg.setAttribute('aria-expanded',o)});
addEventListener('keydown',e=>{if(e.key==='Escape')close()});
$$('.mnav a').forEach(a=>a.addEventListener('click',close));

/* ---- reveal on scroll ---- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(el=>io.observe(el));
$$('[data-year]').forEach(el=>el.textContent=new Date().getFullYear());

/* ---- stacked project cards: the card underneath settles back ---- */
const cards=$$('.card');
if(cards.length&&!RM){let ticking=false;
  const upd=()=>{ticking=false;if(innerWidth<=900){cards.forEach(c=>c.style.transform='');return}
    cards.forEach((c,i)=>{const nx=cards[i+1];if(!nx){c.style.transform='';return}
      const top=c.getBoundingClientRect().top,ntop=nx.getBoundingClientRect().top,h=c.offsetHeight;
      const p=Math.max(0,Math.min(1,1-(ntop-top)/h));c.style.transform=`scale(${(1-p*.06).toFixed(4)})`;c.style.filter=`brightness(${(1-p*.35).toFixed(3)})`})};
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
})();
