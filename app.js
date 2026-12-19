const app=document.getElementById('app');
function esc(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function home(){
  app.innerHTML='<section class="hero"><h1>역사가 다르게 흘렀다면?</h1><p>가상 시나리오 웹툰 시리즈</p></section>'+
  SERIES.map(s=>`<a class="card" href="#/s/${s.id}"><img loading="lazy" src="${s.eps[0].path}01.jpg" alt=""><div><h2>${esc(s.title)}</h2><p>${esc(s.desc)}</p><span class="status">${esc(s.status)}</span></div></a>`).join('');
  window.scrollTo(0,0);
}
function seriesPage(id){
  const s=SERIES.find(x=>x.id===id); if(!s)return home();
  app.innerHTML=`<a class="back" href="#/">← 시리즈 목록</a><h1 class="stitle">${esc(s.title)}</h1><p class="sdesc">${esc(s.desc)}</p><p class="notice">가상 시나리오입니다</p>`+
  s.eps.map((e,i)=>`<a class="ep" href="#/s/${s.id}/${i}"><img loading="lazy" src="${e.path}01.jpg" alt=""><div><strong>${typeof e.n==='number'?e.n+'화':'특별편'}</strong><span>${esc(e.title)}</span></div></a>`).join('');
  window.scrollTo(0,0);
}
function reader(id,idx){
  const s=SERIES.find(x=>x.id===id); if(!s)return home();
  idx=+idx; const e=s.eps[idx]; if(!e)return seriesPage(id);
  let imgs='';
  for(let i=1;i<=e.cuts;i++) imgs+=`<img ${i>3?'loading="lazy"':''} src="${e.path}${String(i).padStart(2,'0')}.jpg" alt="${i}컷">`;
  const prev=idx>0?`<a class="navbtn" href="#/s/${id}/${idx-1}">← 이전 화</a>`:'<span class="navbtn dim">첫 화입니다</span>';
  const next=idx<s.eps.length-1?`<a class="navbtn" href="#/s/${id}/${idx+1}">다음 화 →</a>`:'<span class="navbtn dim">마지막 화입니다</span>';
  app.innerHTML=`<div class="rhead"><a class="back" href="#/s/${id}">← 회차 목록</a><h1>${esc(s.title)} ${typeof e.n==='number'?e.n+'화':'특별편'} · ${esc(e.title)}</h1><p class="notice">가상 시나리오입니다</p></div><div class="cuts">${imgs}</div><nav class="rnav">${prev}<a class="navbtn" href="#/s/${id}">목록</a>${next}</nav>`;
  window.scrollTo(0,0);
}
function route(){
  const h=location.hash.replace(/^#\/?/,'').split('/');
  if(h[0]==='s'&&h.length===2)seriesPage(h[1]);
  else if(h[0]==='s'&&h.length===3)reader(h[1],h[2]);
  else home();
}
window.addEventListener('hashchange',route); route();
