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
  if(RM)set(O);else{set(C);let mx=0,my=0,tx=0,ty=0,live=true,done=false,t0=0;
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
  const tint=v=>esc(v).replace(/(\/\/.*$)/,'<span class="code-comment">$1</span>').replace(/\b(const|return)\b/g,'<i>$1</i>').replace(/\b(true|false)\b/g,'<em>$1</em>').replace(/“[^”]*”|&quot;[^&]*&quot;|"[^"]*"/g,'<strong>$&</strong>').replace(/\b(design)\b/g,'<span class="lime-code">$1</span>');
  if(RM)lines.forEach(t=>t.innerHTML=tint(t.dataset.code));
  else{const wait=ms=>new Promise(r=>setTimeout(r,ms));
    (async()=>{await opened;for(;;){for(const t of lines){const s=t.dataset.code;t.textContent='';t.parentElement.append(cur);
          for(let i=0;i<s.length;i++){t.innerHTML=tint(s.slice(0,i+1));await wait(document.hidden?400:30)}await wait(170)}
        await wait(2600);lines.forEach(t=>t.textContent='')}})()}}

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
})();
