/* Bean to Bytecode · interactive parts
   Sections: helpers, copy buttons, runnable programs (Compiler Explorer, JDK 25), quizzes,
   progress, the roast chart (course map), hero, theme. */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const store={get(k,d){try{const v=JSON.parse(localStorage.getItem(k));return v??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const calm=!window.matchMedia||matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- copy buttons and language tags on every code block ---------- */
const LANG={text:'Output',java:'Java',shell:'Terminal',sh:'Terminal',bash:'Terminal',json:'JSON',xml:'XML',kotlin:'Kotlin',kts:'Gradle',groovy:'Groovy',properties:'Properties',yaml:'YAML',sql:'SQL',dockerfile:'Dockerfile',csharp:'C#',asm:'Bytecode',ini:'Config',html:'HTML',css:'CSS'};
$$('pre.astro-code').forEach(pre=>{
  const cb=document.createElement('div');cb.className='cb';
  pre.parentNode.insertBefore(cb,pre);cb.appendChild(pre);
  const lg=pre.dataset.language;
  if(lg&&LANG[lg]){const t=document.createElement('span');t.className='lang';t.textContent=LANG[lg];cb.appendChild(t)}
  const b=document.createElement('button');b.type='button';b.className='copy';b.textContent='Copy';cb.appendChild(b);
});
document.addEventListener('click',e=>{
  const b=e.target.closest('.copy');if(!b)return;
  const pre=b.parentNode.querySelector('pre');if(!pre)return;
  const done=()=>{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1400)};
  if(navigator.clipboard)navigator.clipboard.writeText(pre.innerText).then(done,()=>{});
});

/* ---------- runnable programs: sent to Compiler Explorer (godbolt.org), which compiles them with javac and runs them on JDK 25 ----------
   Compiler Explorer saves the code as example.java, so a top-level "public class Main" would not compile there.
   We drop the word public from top-level types before sending; nothing else changes, so line numbers stay the same. */
const CE={id:'java2502',lang:'java'};
const prep=src=>src.replace(/^public\s+((?:final\s+|abstract\s+|sealed\s+|non-sealed\s+|strictfp\s+)*(?:class|interface|enum|record|@interface)\s)/gm,'$1');
const fixOut=t=>t.replace(/<source>/g,'Main.java').replace(/\/app\/example\.java/g,'Main.java').replace(/example\.java/g,'Main.java').replace(/\/app\//g,'');
function runner(el){
  const blocks=$$('.cb',el);if(!blocks.length)return;
  const codeEl=$('code',blocks[0]),orig=codeEl.textContent;
  let out=blocks[1];
  if(out){out.classList.add('out');$('.copy',out)?.remove();const lg=$('.lang',out);if(lg)lg.textContent='Output';else{const t=document.createElement('span');t.className='lang';t.textContent='Output';out.appendChild(t)}}
  else{out=document.createElement('div');out.className='cb out';out.innerHTML='<pre class="astro-code"><code></code></pre><span class="lang">Output</span>';blocks[0].after(out)}
  if(el.dataset.norun){const n=document.createElement('p');n.className='run-b rs';n.textContent=el.dataset.lib?'Run this one on your own computer: it needs '+el.dataset.lib+', which the online runner doesn\'t have. The output shown is from a real run with it on the classpath.':'Run this one on your own computer: it uses files, the network or the machine in ways a shared online runner doesn\'t allow. The output shown is from a real run.';blocks[0].after(n);return}
  const outCode=$('code',out)||$('pre',out);
  const bar=document.createElement('div');bar.className='run-b';
  bar.innerHTML='<button type="button" class="btn pri rb">Run it</button><button type="button" class="btn eb">Edit</button><button type="button" class="btn xb" hidden>Reset</button><a class="ce" target="_blank" rel="noopener">Open in Compiler Explorer ↗</a><span class="rs" aria-live="polite"></span>';
  blocks[0].after(bar);
  const [rb,eb,xb]=$$('button',bar),st=$('.rs',bar),ce=$('.ce',bar);
  const src=()=>{const t=codeEl.innerText;return(t&&t.trim()?t:codeEl.textContent).replace(/\u00a0/g,' ')};
  const stdin=()=>(el.dataset.stdin||'').replace(/\\n/g,'\n'),args=(el.dataset.args||'').split(' ').filter(Boolean);
  const link=()=>{const state={sessions:[{id:1,language:CE.lang,source:prep(src()),compilers:[{id:CE.id,options:''}],executors:[{compiler:{id:CE.id,options:'',libs:[]},stdin:stdin(),arguments:args.join(' ')}]}]};
    ce.href='https://godbolt.org/clientstate/'+btoa(unescape(encodeURIComponent(JSON.stringify(state))));};
  ce.addEventListener('mousedown',link);ce.addEventListener('focus',link);link();
  eb.addEventListener('click',()=>{const on=codeEl.isContentEditable;codeEl.contentEditable=on?'false':'plaintext-only';
    if(codeEl.contentEditable!=='plaintext-only'&&!on)codeEl.contentEditable='true';
    eb.textContent=on?'Edit':'Done editing';xb.hidden=false;if(!on)codeEl.focus();el.classList.toggle('editing',!on)});
  codeEl.addEventListener('keydown',e=>{if(e.key==='Tab'){e.preventDefault();document.execCommand('insertText',false,'    ')}});
  xb.addEventListener('click',()=>{codeEl.textContent=orig;codeEl.contentEditable='false';el.classList.remove('editing');eb.textContent='Edit';xb.hidden=true});
  rb.addEventListener('click',async()=>{
    rb.disabled=true;st.textContent='Compiling and running on Compiler Explorer…';out.classList.remove('err');
    try{
      const r=await fetch(`https://godbolt.org/api/compiler/${CE.id}/compile`,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
        body:JSON.stringify({source:prep(src()),lang:CE.lang,allowStoreCodeDebug:false,options:{userArguments:'',executeParameters:{args,stdin:stdin()},compilerOptions:{executorRequest:true},filters:{execute:true},tools:[],libraries:[]}})});
      if(!r.ok)throw new Error('HTTP '+r.status);
      const j=await r.json(),t=a=>fixOut((a||[]).map(x=>x.text).join('\n').replace(/\x1b\[[0-9;]*[A-Za-z]/g,''));
      const build=j.buildResult||{},bErr=t(build.stderr)||t(build.stdout);
      let text='';
      if(j.didExecute===false||(build.code&&build.code!==0)){text=bErr||t(j.stderr)||'The program did not compile.';out.classList.add('err');st.textContent='It did not compile. The messages are below.'}
      else{text=t(j.stdout);const e=t(j.stderr);if(e)text+=(text?'\n':'')+e;
        st.textContent=`Exit code ${j.code}`+(j.code?' (not 0, so the program reported an error or threw an exception)':'')+'.';if(j.code)out.classList.add('err')}
      outCode.textContent=text||'(no output)';out.dataset.live='1';
    }catch(e){st.textContent='Compiler Explorer could not be reached just now. The output shown is from our own run.'}
    rb.disabled=false;
  });
}
$$('.run').forEach(runner);

/* ---------- quizzes (from the Quiz component: [{q,o,a,w}]) ---------- */
function quiz(el){
  const qs=el.dataset.json?JSON.parse(el.dataset.json).map(x=>[x.q,x.o,x.a,x.w]):null;if(!qs)return;
  let right=0,answered=0;
  el.innerHTML=qs.map((q,i)=>`<div class="qq" data-i="${i}"><p class="q"><span class="qn">${i+1}.</span>${esc(q[0])}</p><div class="opts">${q[1].map((o,j)=>`<button type="button" data-j="${j}">${esc(o)}</button>`).join('')}</div><p class="fb" aria-live="polite"></p></div>`).join('')+'<p class="qscore" aria-live="polite"></p>';
  el.addEventListener('click',e=>{
    const b=e.target.closest('.opts button');if(!b||b.disabled)return;
    const box=b.closest('.qq'),q=qs[+box.dataset.i],j=+b.dataset.j,ok=j===q[2];
    $$('button',box).forEach((x,k)=>{x.disabled=true;if(k===q[2])x.classList.add('right')});
    if(!ok)b.classList.add('wrong');
    $('.fb',box).innerHTML=`<b class="${ok?'ok':'no'}">${ok?'Right.':'Not quite.'}</b> ${esc(q[3])}`;
    answered++;if(ok)right++;
    if(answered===qs.length)$('.qscore',el).textContent=`${right} of ${qs.length} right.${right===qs.length?' Perfectly brewed.':' Read the explanations above, then try the exercises.'}`;
  });
}
$$('.quiz').forEach(quiz);

/* ---------- progress ---------- */
const KEY='jv-done';
let done=new Set(store.get(KEY,[]));
function sync(){
  $$('.done[data-m]').forEach(b=>{const on=done.has(b.dataset.m);b.setAttribute('aria-pressed',String(on));b.textContent=on?'Done ✓':'Mark done';const m=b.closest('.mod');if(m)m.classList.toggle('is-done',on)});
  $$('.track').forEach(t=>{const ids=$$('.mod',t).map(m=>m.id.slice(2)),n=ids.filter(id=>done.has(id)).length;
    const bar=$('.prog .bar i',t),c=$('.prog .cnt',t);if(bar)bar.style.width=(ids.length?100*n/ids.length:0)+'%';if(c)c.textContent=`${n} of ${ids.length} done`});
  const tot=$('#tot');if(tot)tot.textContent=`${done.size} / ${tot.dataset.total} done`;
  $$('#roast .nt').forEach(a=>a.classList.toggle('done',done.has(a.dataset.m)));
}
document.addEventListener('click',e=>{
  const b=e.target.closest('.done[data-m]');if(!b)return;
  const id=b.dataset.m;done.has(id)?done.delete(id):done.add(id);store.set(KEY,[...done]);sync();
});
window.addEventListener('storage',e=>{if(e.key===KEY){done=new Set(store.get(KEY,[]));sync()}});

/* ---------- the roast chart (home page): x = lesson order, y = roast level ---------- */
const svg=$('#roast');
if(svg){
  const NS='http://www.w3.org/2000/svg',mk=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
  const tracks=$$('.track').map(s=>({id:s.id.slice(6),num:$('.roman',s).textContent,name:$('h2',s).textContent,mods:$$('.mod',s).map(m=>({id:m.id.slice(2),t:$('h3',m).textContent,lv:m.dataset.lv,r:m.classList.contains('ready')}))}));
  const n=tracks.reduce((a,t)=>a+t.mods.length,0);
  const W=1200,H=330,X0=70,X1=1180,Y0=90,Y1=290,LV={b:1,i:2,a:3,x:4},step=(X1-X0)/n;
  const y=l=>Y1-(l-1)*(Y1-Y0)/3;
  svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
  ['Light','Medium','Dark','Espresso'].forEach((nm,i)=>{mk('line',{class:'grid',x1:X0,x2:X1,y1:y(i+1),y2:y(i+1)},svg);mk('text',{class:'ax',x:X0-8,y:y(i+1)+4,'text-anchor':'end'},svg).textContent=nm});
  let k=0;const pts=[],groups=[];
  tracks.forEach((t,ti)=>{
    const g=mk('g',{class:'g-'+t.id},svg),x0=X0+k*step,w=t.mods.length*step;groups.push(g);
    mk('rect',{class:'band',x:x0+1,y:24,width:w-2,height:H-30,rx:8},g);
    mk('text',{class:'bl',x:x0+8,y:46},g).textContent=t.num;
    if(w>120)mk('text',{class:'bn',x:x0+24,y:45},g).textContent=t.name.split(':')[0].replace(/ and .*/,'');
    t.mods.forEach((m,i)=>{
      const cx=X0+(k+.5)*step,jit=((i*7+ti*3)%5-2)*4,cy=y(LV[m.lv])+jit;pts.push([cx,cy]);
      const a=mk('a',{class:'nt',href:'#m-'+m.id,'data-m':m.id},g);
      mk('title',{},a).textContent=`${t.num}.${m.id.slice(1)} ${m.t}${m.r?' (lesson ready)':''}`;
      if(m.r)mk('circle',{class:'rdy',cx,cy,r:12},a);
      mk('ellipse',{cx,cy,rx:5.5,ry:8,transform:`rotate(25 ${cx} ${cy})`},a);
      mk('path',{d:`M${cx-2.2} ${cy-6}c3 3-1.5 7.5 2.4 12`},a);
      k++;
    });
  });
  let d=`M${pts[0][0]} ${pts[0][1]}`;
  for(let i=1;i<pts.length;i++){const [x,yy]=pts[i],[px,py]=pts[i-1],mx=(px+x)/2;d+=` C${mx} ${py} ${mx} ${yy} ${x} ${yy}`}
  // the curve goes above the bands but below the beans
  const curve=mk('path',{class:'curve',d});svg.appendChild(curve);
  groups.forEach(g=>{const beans=$$('.nt',g);const holder=mk('g',{class:g.getAttribute('class')},svg);beans.forEach(b=>holder.appendChild(b))});
  svg.addEventListener('click',e=>{const a=e.target.closest('.nt');if(!a)return;e.preventDefault();const m=document.getElementById('m-'+a.dataset.m);if(m){m.scrollIntoView({behavior:calm?'auto':'smooth',block:'center'});history.replaceState(null,'','#m-'+a.dataset.m)}});
}
sync();

/* ---------- hero: pour the menu lines ---------- */
const menu=$('#menu');
if(menu&&!calm){
  menu.classList.add('anim');
  const lines=$$('.ln',menu);let i=0;
  const tick=()=>{if(i<lines.length){lines[i++].classList.add('on');setTimeout(tick,i===5||i===9?900:480)}else setTimeout(()=>{lines.forEach(l=>l.classList.remove('on'));i=0;setTimeout(tick,700)},6500)};
  setTimeout(tick,400);
}

/* ---------- theme ---------- */
const tg=$('#theme'),root=document.documentElement;
const setLabel=()=>{if(tg)tg.setAttribute('aria-label',root.dataset.theme==='dark'?'Switch to light mode':'Switch to dark mode')};
setLabel();
if(tg)tg.addEventListener('click',()=>{const t=root.dataset.theme==='dark'?'light':'dark';root.dataset.theme=t;try{localStorage.setItem('jv-theme',t)}catch(e){}const m=$('meta[name=theme-color]');if(m)m.content=t==='dark'?'#18201d':'#f5ede0';setLabel()});

/* ---------- videos: swap the picture for YouTube's player only when pressed ---------- */
document.querySelectorAll('.video[data-yt]').forEach(v=>{const btn=v.querySelector('.yt-face');if(!btn)return;btn.addEventListener('click',()=>{
  const f=document.createElement('iframe');
  f.src='https://www.youtube.com/embed/'+encodeURIComponent(v.dataset.yt)+'?autoplay=1&rel=0';
  f.referrerPolicy='strict-origin-when-cross-origin';
  f.title=btn.getAttribute('aria-label').replace(/^Play the video: /,'');
  f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
  f.allowFullscreen=true;btn.replaceWith(f)})});
})();
