(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* language: same key as the homepage */
let lang='it';try{lang=localStorage.getItem('form-language')||'it'}catch(e){}
const setLang=l=>{lang=l==='en'?'en':'it';document.documentElement.lang=lang;try{localStorage.setItem('form-language',lang)}catch(e){}
  $$('.lang').forEach(b=>b.classList.toggle('active',b.dataset.lang===lang));
  $$('[data-ph-it]').forEach(el=>el.placeholder=el.dataset['ph'+(lang==='en'?'En':'It')]);
  document.title=document.documentElement.dataset['title'+(lang==='en'?'En':'It')]||document.title;
  window.dispatchEvent(new Event('form-lang'))};
$$('.lang').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.lang)));setLang(lang);
/* mobile menu */
const bg=$('.burger');
const close=()=>{document.body.classList.remove('mopen');bg&&bg.setAttribute('aria-expanded','false')};
bg&&bg.addEventListener('click',()=>{const o=document.body.classList.toggle('mopen');bg.setAttribute('aria-expanded',o)});
addEventListener('keydown',e=>{if(e.key==='Escape')close()});
$$('.mnav a').forEach(a=>a.addEventListener('click',close));
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(el=>io.observe(el));
$$('[data-year]').forEach(el=>el.textContent=new Date().getFullYear());
/* contact form → email */
const f=$('#cf');
if(f){const out=$('#cf-prev'),send=$('#cf-send');
  const build=()=>{const v=id=>($('#'+id)?.value||'').trim(),types=$$('input[name=tipo]:checked').map(i=>i.value),en=lang==='en';
    const L=en?['Hi FORM, I’m','Project','Timing','Website / company','Message','Reply to']:['Ciao FORM, sono','Progetto','Tempi','Sito / azienda','Messaggio','Rispondere a'];
    const t=[`${L[0]} ${v('nome')||'…'}.`,types.length&&`${L[1]}: ${types.join(', ')}`,v('tempi')&&`${L[2]}: ${v('tempi')}`,v('sito')&&`${L[3]}: ${v('sito')}`,v('msg')&&`${L[4]}:\n${v('msg')}`,v('email')&&`${L[5]}: ${v('email')}`].filter(Boolean).join('\n');
    out.textContent=t;send.href=`mailto:hello@form.studio?subject=${encodeURIComponent((en?'New project — ':'Nuovo progetto — ')+(v('nome')||'FORM'))}&body=${encodeURIComponent(t)}`};
  f.addEventListener('input',build);f.addEventListener('change',build);addEventListener('form-lang',build);
  f.addEventListener('submit',e=>{e.preventDefault();send.click()});build()}
})();
