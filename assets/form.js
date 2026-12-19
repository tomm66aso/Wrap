const copy={it:{navWork:"Lavori",navStudio:"Studio",navServices:"Cosa facciamo",navContact:"Parliamone",heroTag:"Studio creativo indipendente · Italia / Ovunque",heroOverline:"STRATEGIA / IDENTITÀ / ESPERIENZE",heroLine1:"Idee che",heroLine2:"cambiano",heroLine3:"prospettiva",heroText:"Strategia, identità e digitale per brand e prodotti che non vogliono somigliare agli altri.",heroBottom:"NON SEGUIAMO LE FORME. LE CREIAMO.",labelStudio:"LO STUDIO",statementSide:"PENSIERO INDIPENDENTE. RISULTATI CONCRETI.",statementTitle:"Non facciamo<br> semplicemente <em>siti.</em><br>Costruiamo ciò<br>che viene <em>dopo.</em>",statementText:"FORM è uno studio creativo indipendente che unisce visione strategica, sensibilità estetica e competenza tecnologica. Diamo forma a brand, piattaforme ed esperienze digitali pensate per lasciare il segno.",discover:"Scopri il nostro approccio",labelWork:"PROGETTI",workSide:"IDEE CHE DIVENTANO ESPERIENZE",workTitle:"Ogni progetto<br>ha una <em>forma</em><br>da scoprire.",workIntro:"Una selezione di progetti e direzioni creative nate nel nostro ecosistema.",caseCat1:"PRODOTTO DIGITALE · FINTECH",caseCat2:"BRAND EXPERIENCE · APP",caseCat3:"CREATIVE TECHNOLOGY",noiCaption:"UN PICCOLO UNIVERSO<br>DA CONDIVIDERE IN DUE.",caseTitle3:"Esperimenti di forma",workNote:"Progetti dell’ecosistema FORM, raccontati dall’idea alle scelte di design.",manifesto:"Meno rumore.<br><em>Più significato.</em><br>Meno convenzioni.<br><em>Più possibilità.</em>",manifestoBottom:"LA DIFFERENZA È NEL MODO IN CUI PRENDI FORMA.",labelServices:"COMPETENZE",servicesSide:"DALL'IDEA ALLA REALTÀ",servicesTitle:"Pensiamo.<br><em>Progettiamo.</em><br>Realizziamo.",s1:"Strategia digitale",sd1:"Posizionamento, visione di prodotto, direzione e roadmap.",s2:"Identità & direzione creativa",sd2:"Sistemi visivi, identità, tipografia e linguaggi di marca.",s3:"Web design & sviluppo",sd3:"Siti distintivi, interfacce curate e sviluppo ad alte prestazioni.",s4:"Tecnologia creativa",sd4:"Motion, 3D, esperienze interattive e sperimentazione digitale.",s5:"Prodotti digitali",sd5:"Applicazioni, piattaforme e strumenti progettati intorno alle persone.",labelContact:"CONTATTI",contactSide:"OGNI COSA INIZIA DA UN'IDEA.",contactTitle:"Hai qualcosa<br>in <em>mente?</em>",contactText:"Raccontaci cosa vorresti realizzare. Il prossimo progetto interessante potrebbe iniziare proprio qui.",contactButton:"Parliamo del tuo progetto",footerLine:"STUDIO CREATIVO INDIPENDENTE · ITALIA / OVUNQUE",backTop:"TORNA SU ↑"},en:{navWork:"Work",navStudio:"Studio",navServices:"What we do",navContact:"Let's talk",heroTag:"Independent creative studio · Italy / Everywhere",heroOverline:"STRATEGY / IDENTITY / EXPERIENCE",heroLine1:"Ideas that",heroLine2:"change",heroLine3:"perspective",heroText:"Strategy, identity and digital for brands and products that refuse to look like everyone else.",heroBottom:"WE DON'T FOLLOW FORMS. WE CREATE THEM.",labelStudio:"THE STUDIO",statementSide:"INDEPENDENT THINKING. TANGIBLE RESULTS.",statementTitle:"We don't just<br> make <em>websites.</em><br>We build what<br>comes <em>next.</em>",statementText:"FORM is an independent creative studio bringing together strategic vision, aesthetic sensitivity and technological expertise. We shape brands, platforms and digital experiences designed to make a lasting impression.",discover:"Discover our approach",labelWork:"PROJECTS",workSide:"IDEAS TURNED INTO EXPERIENCES",workTitle:"Every project<br>has a <em>shape</em><br>to discover.",workIntro:"A selection of projects and creative directions born within our ecosystem.",caseCat1:"DIGITAL PRODUCT · FINTECH",caseCat2:"BRAND EXPERIENCE · APP",caseCat3:"CREATIVE TECHNOLOGY",noiCaption:"A SMALL UNIVERSE<br>TO SHARE BETWEEN TWO.",caseTitle3:"Experiments in form",workNote:"Projects from the FORM ecosystem, from first idea to design decisions.",manifesto:"Less noise.<br><em>More meaning.</em><br>Fewer conventions.<br><em>More possibilities.</em>",manifestoBottom:"THE DIFFERENCE IS IN HOW YOU TAKE SHAPE.",labelServices:"CAPABILITIES",servicesSide:"FROM IDEA TO REALITY",servicesTitle:"We think.<br><em>We design.</em><br>We make.",s1:"Digital strategy",sd1:"Positioning, product vision, direction and roadmaps.",s2:"Identity & art direction",sd2:"Visual systems, identities, typography and brand language.",s3:"Web design & development",sd3:"Distinctive websites, thoughtful interfaces and high-performance builds.",s4:"Creative technology",sd4:"Motion, 3D, interactive experiences and digital experimentation.",s5:"Digital products",sd5:"Applications, platforms and tools designed around people.",labelContact:"CONTACT",contactSide:"EVERYTHING STARTS WITH AN IDEA.",contactTitle:"Got something<br>in <em>mind?</em>",contactText:"Tell us what you want to make. The next interesting project could start right here.",contactButton:"Let's talk about your project",footerLine:"INDEPENDENT CREATIVE STUDIO · ITALY / EVERYWHERE",backTop:"BACK TO TOP ↑"}};
const langButtons=[...document.querySelectorAll('.lang')];function setLanguage(lang){const dict=copy[lang]||copy.it;document.documentElement.lang=lang;document.querySelectorAll('[data-i18n]').forEach(el=>{const key=el.dataset.i18n;if(dict[key])el.innerHTML=dict[key]});langButtons.forEach(b=>b.classList.toggle('active',b.dataset.lang===lang));document.title=lang==='it'?'FORM® — Studio creativo indipendente':'FORM® — Independent Creative Studio';document.querySelector('meta[name="description"]').content=lang==='it'?'FORM è uno studio creativo indipendente. Strategia, identità e tecnologia per dare forma a idee ambiziose.':'FORM is an independent creative studio. Strategy, identity and technology for ambitious ideas.';try{localStorage.setItem('form-language',lang)}catch(e){}}
let saved='it';try{saved=localStorage.getItem('form-language')||'it'}catch(e){}setLanguage(saved);langButtons.forEach(b=>b.addEventListener('click',()=>setLanguage(b.dataset.lang)));
const toggle=document.querySelector('.menu-toggle'),nav=document.querySelector('.nav');function closeMenu({restoreFocus=false}={}){if(!toggle||!nav)return;toggle.setAttribute('aria-expanded','false');nav.classList.remove('open');document.body.classList.remove('menu-open');nav.setAttribute('aria-hidden','true');nav.inert=true;if(restoreFocus)toggle.focus()}function openMenu(){toggle.setAttribute('aria-expanded','true');nav.classList.add('open');document.body.classList.add('menu-open');nav.removeAttribute('aria-hidden');nav.inert=false;requestAnimationFrame(()=>nav.querySelector('a')?.focus())}if(toggle&&nav){nav.id='primary-navigation';toggle.setAttribute('aria-controls',nav.id);nav.setAttribute('aria-hidden','true');nav.inert=true;toggle.addEventListener('click',()=>toggle.getAttribute('aria-expanded')==='true'?closeMenu({restoreFocus:true}):openMenu());nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>closeMenu()));document.addEventListener('keydown',e=>{if(e.key==='Escape'&&toggle.getAttribute('aria-expanded')==='true')closeMenu({restoreFocus:true})});document.addEventListener('click',e=>{if(toggle.getAttribute('aria-expanded')==='true'&&!nav.contains(e.target)&&!toggle.contains(e.target))closeMenu()})}
const reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;function reveal(){const targets=document.querySelectorAll('.statement-body,.work-heading,.case,.service,.contact-body');if(reduce){targets.forEach(el=>{el.style.opacity=1;el.style.transform='none'});return}const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.animate([{opacity:0,transform:'translateY(25px)'},{opacity:1,transform:'translateY(0)'}],{duration:750,easing:'cubic-bezier(.2,.7,.2,1)',fill:'forwards'});observer.unobserve(entry.target)}}),{threshold:.12});targets.forEach(el=>observer.observe(el))}
window.addEventListener('load',reveal);
const codeTargets=[...document.querySelectorAll('.code-content[data-code]')];
const laptopBox=document.querySelector('.code-computer');
const reducedCodeMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
let laptopOpened=Promise.resolve();
if(laptopBox){
 /* closed pose -> open pose; one timeline drives lid, camera and screen */
 const C={rx:57,rz:-36,lid:0,lift:0,on:0},O={rx:63,rz:-21,lid:104,lift:-4,on:1};
 const set=v=>{laptopBox.style.setProperty('--rx',v.rx.toFixed(2)+'deg');laptopBox.style.setProperty('--rz',v.rz.toFixed(2)+'deg');
  laptopBox.style.setProperty('--lid',v.lid.toFixed(2)+'deg');laptopBox.style.setProperty('--lift',v.lift.toFixed(2)+'cqh');laptopBox.style.setProperty('--on',v.on.toFixed(3))};
 const lerp=(a,b,t)=>a+(b-a)*t,io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
 const back=t=>{const c=1.25;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
 const pose=p=>{const cam=io(Math.min(1,p*1.15)),lidT=Math.max(0,Math.min(1,(p-.12)/.78));
  return{rx:lerp(C.rx,O.rx,cam),rz:lerp(C.rz,O.rz,cam),lift:lerp(C.lift,O.lift,cam),lid:lerp(C.lid,O.lid,back(lidT)),on:Math.max(0,Math.min(1,(lidT-.45)/.4))}};
 let mx=0,my=0,tx=0,ty=0,live=true,done=false,t0=0;
 if(reducedCodeMotion){set(O)}else{
  set(C);
  laptopOpened=new Promise(resolve=>{
   const D=2300,start=performance.now()+650;
   const loop=now=>{
    if(live){
     const p=Math.max(0,Math.min(1,(now-start)/D)),v=pose(p);
     if(p>=1&&!done){done=true;t0=now;resolve()}
     tx+=(mx-tx)*.06;ty+=(my-ty)*.06;
     const idle=done?Math.sin((now-t0)/2200)*1.2:0;
     v.rz+=tx*7+idle;v.rx+=-ty*4;v.lift+=done?Math.sin((now-t0)/1700)*.6:0;
     set(v);
    }
    requestAnimationFrame(loop)};
   requestAnimationFrame(loop);
  });
  laptopBox.addEventListener('pointermove',e=>{const r=laptopBox.getBoundingClientRect();mx=(e.clientX-r.left)/r.width-.5;my=(e.clientY-r.top)/r.height-.5});
  laptopBox.addEventListener('pointerleave',()=>{mx=0;my=0});
  new IntersectionObserver(es=>{live=es[0].isIntersecting}).observe(laptopBox);
 }
}
if(codeTargets.length){
  const codeCursor=document.createElement('span');codeCursor.className='code-cursor';
  const codeWindow=document.querySelector('.code-window');
  const reducedCodeMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const escapeCode=value=>value.replace(/[&<>]/g,char=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[char]));
  const tintCode=value=>escapeCode(value)
    .replace(/(\/\/.*$)/,'<span class="code-comment">$1</span>')
    .replace(/\b(const|return)\b/g,'<i>$1</i>')
    .replace(/\b(true|false)\b/g,'<em>$1</em>')
    .replace(/“[^”]*”/g,'<strong>$&</strong>')
    .replace(/\b(design)\b/g,'<span class="lime-code">$1</span>');
  if(reducedCodeMotion){
    codeTargets.forEach(target=>target.innerHTML=tintCode(target.dataset.code||''));
  }else{
    const wait=ms=>new Promise(resolve=>setTimeout(resolve,ms));
    (async()=>{
      await laptopOpened;
      while(true){
        if(document.hidden){await wait(500);continue}
        for(const target of codeTargets){
          const source=target.dataset.code||'';
          target.textContent='';
          target.parentElement.append(codeCursor);
          for(let index=0;index<source.length;index++){
            if(document.hidden)break;
            target.innerHTML=tintCode(source.slice(0,index+1));
            if(codeWindow){
              const line=target.closest('.code-line');
              codeWindow.scrollTop=Math.max(0,line.offsetTop+line.offsetHeight-codeWindow.clientHeight);
            }
            await wait(29);
          }
          if(!document.hidden)await wait(170);
        }
        if(codeWindow)codeWindow.scrollTop=0;
        codeCursor.remove();
        await wait(1500);
        codeTargets.forEach(target=>target.textContent='');
      }
    })();
  }
}
