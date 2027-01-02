// 96조합 회귀 고정 (fix133, 2026-12-23). 실행: NODE_PATH=<jsdom 설치 경로>/node_modules node tools/regress96.js
// 조합: 토익 700·800·900 × 한능검(없음·2급·1급·선택 안 함) × 자격증 4종 × 학점 3.3·3.8, IT 직렬 = 96
// 출력 분리: 72(선택 안 함 제외) / 24(선택 안 함)
const fs=require('fs'),path=require('path');
let JSDOM; try{({JSDOM}=require('jsdom'))}catch(e){console.error('jsdom 없음: 저장소 루트에서 npm ci 먼저 실행하세요 (코드 실패 아님)');
const reg10=[];
try{
 // 연도 전환 회귀(fix563, 클로드 16:38 지적): 집계 연도 폴백이 해 넘김에서 0건이 되지 않아야 한다
 const pickYear=(asof,years)=>{const y=asof.slice(0,4);const ys=years.filter(v=>v<=y).sort();return ys.includes(y)?y:(ys[ys.length-1]||y)};
 const cases=[['2026-12-31',['2025','2026'],'2026'],['2027-01-01',['2025','2026'],'2026'],['2027-06-01',['2025','2026','2027'],'2027'],['2028-01-01',['2026','2027'],'2027']];
 for(const [a,ys,want] of cases){const got=pickYear(a,ys);if(got!==want)reg10.push('연도 폴백 '+a+' -> '+got+' (기대 '+want+')')}
 const py=fs.readFileSync(path.join(repo,'tools/build_alio.py'),'utf8');
 if(!py.includes("_years[-1]"))reg10.push('build_alio.py 연도 폴백 코드 없음');
 const alio=fs.readFileSync(path.join(repo,'job/alio.js'),'utf8');
 const cy=(alio.match(/ALIO_COMP_YEAR="(\d{4})"/)||[])[1];
 if(!cy)reg10.push('ALIO_COMP_YEAR 없음');
 const pinM=alio.match(/const ALIO_PIN=(\{.*\});/); const compM=alio.match(/const ALIO_COMP26=(\{.*\});/);
 if(pinM){const pin=JSON.parse(pinM[1]);if(Object.keys(pin).length<14)reg10.push('ALIO_PIN '+Object.keys(pin).length+'곳 (<14)')}
 if(compM){const comp=JSON.parse(compM[1]);for(const [k,v] of Object.entries(comp)){if(!v.total)reg10.push(k+' 집계 0건 (연도 전환 의심)')}}
 if(!html.includes('확정 공고 3건 반영'))reg10.push('푸터 일정 갱신 표기 없음');
 if(/일정 데이터[^<]*\d+일 전/.test(html))reg10.push('일정 데이터 N일 전 표기 잔존');
}catch(e){reg10.push('연도 전환 검사 오류 '+e.message)}
console.log('회귀추가9(연도전환) 위반',reg10.length,reg10.join(' | '));









process.exit(2)}
const repo=path.join(__dirname,'..');
let html=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
// fix437: 인라인 스크립트 문법 검사 (문법 오류 시 탭 전체가 죽어도 회귀가 통과하던 문제 방지)
{const vm=require('vm');const scripts=[...html.matchAll(/<script(?![^>]*\bsrc=)(?![^>]*application\/ld\+json)[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);let bad=0;
 scripts.forEach((code,i)=>{try{new vm.Script(code)}catch(e){bad++;console.log('인라인 스크립트 문법 오류 #'+i+': '+e.message)}});
 console.log('인라인 스크립트 문법 검사',scripts.length+'개 · 오류',bad+'개');
 if(bad){console.log('문법 오류로 회귀 검사 실패');
const reg10=[];
try{
 // 연도 전환 회귀(fix563, 클로드 16:38 지적): 집계 연도 폴백이 해 넘김에서 0건이 되지 않아야 한다
 const pickYear=(asof,years)=>{const y=asof.slice(0,4);const ys=years.filter(v=>v<=y).sort();return ys.includes(y)?y:(ys[ys.length-1]||y)};
 const cases=[['2026-12-31',['2025','2026'],'2026'],['2027-01-01',['2025','2026'],'2026'],['2027-06-01',['2025','2026','2027'],'2027'],['2028-01-01',['2026','2027'],'2027']];
 for(const [a,ys,want] of cases){const got=pickYear(a,ys);if(got!==want)reg10.push('연도 폴백 '+a+' -> '+got+' (기대 '+want+')')}
 const py=fs.readFileSync(path.join(repo,'tools/build_alio.py'),'utf8');
 if(!py.includes("_years[-1]"))reg10.push('build_alio.py 연도 폴백 코드 없음');
 const alio=fs.readFileSync(path.join(repo,'job/alio.js'),'utf8');
 const cy=(alio.match(/ALIO_COMP_YEAR="(\d{4})"/)||[])[1];
 if(!cy)reg10.push('ALIO_COMP_YEAR 없음');
 const pinM=alio.match(/const ALIO_PIN=(\{.*\});/); const compM=alio.match(/const ALIO_COMP26=(\{.*\});/);
 if(pinM){const pin=JSON.parse(pinM[1]);if(Object.keys(pin).length<14)reg10.push('ALIO_PIN '+Object.keys(pin).length+'곳 (<14)')}
 if(compM){const comp=JSON.parse(compM[1]);for(const [k,v] of Object.entries(comp)){if(!v.total)reg10.push(k+' 집계 0건 (연도 전환 의심)')}}
 if(!html.includes('확정 공고 3건 반영'))reg10.push('푸터 일정 갱신 표기 없음');
 if(/일정 데이터[^<]*\d+일 전/.test(html))reg10.push('일정 데이터 N일 전 표기 잔존');
}catch(e){reg10.push('연도 전환 검사 오류 '+e.message)}
console.log('회귀추가9(연도전환) 위반',reg10.length,reg10.join(' | '));
process.exit(1)}}
const data=fs.readFileSync(path.join(repo,'job/data.js'),'utf8');
html=html.replace(/<script src="data\.js[^"]*"><\/script>/,'<script>'+data.replace(/<\/script>/g,'<\\/script>')+'</script>');
const alio=fs.readFileSync(path.join(repo,'job/alio.js'),'utf8');
html=html.replace(/<script src="alio\.js[^"]*"><\/script>/,'<script>'+alio+'</script>');
html=html.replace(/<script>const PAGE_VERSION[\s\S]*?<\/script>/,'');
const FORBIDDEN=['실측 기준','근거 C, 선택 직렬 실측','null','날조','기출부터','다음 회차','나중 회차','▸▸','알리오 보수 공시','알리오 공시 기반 계산값','추천 상위 3곳','토익 730 이상 만점','1순위: 경험 다듬기','근거 구절 미기재','필요 준비하세요','(큐넷 아님)'];
const BASE72={'IBK기업은행':54,'신용보증기금':54,'한국자산관리공사':48,'한국조폐공사':18,'주택도시보증공사':12,'한국산업은행':6};
const BASE24={'IBK기업은행':18,'신용보증기금':18,'한국조폐공사':6,'주택도시보증공사':4,'한국산업은행':2};
const dom=new JSDOM(html,{url:'https://choihuiseok.github.io/history-webtoon/job/',runScripts:'dangerously',pretendToBeVisual:true});
const w=dom.window,d=w.document;
const certSets=[[],['정보처리기사'],['정보처리기사','SQLD'],['정보처리기사','SQLD','정보보안기사','빅데이터분석기사']];
const counts72={},counts24={},viol=[];let combos=0,errors=0,mismatch=0;
for(const toeic of [700,800,900])for(const hk of ['none','2','1',''])for(const certs of certSets)for(const gpa of ['3.3','3.8']){
 try{
  d.getElementById('toeic').value=String(toeic);d.getElementById('gpa').value=gpa;d.getElementById('hankuk').value=hk;
  w.eval("selTrack='IT·전산·디지털'; selCerts=new Set("+JSON.stringify(certs)+"); analyze(true)");
  const t=d.getElementById('docOut').textContent.replace(/\s+/g,' ');
  combos++;
  const counts=hk===''?counts24:counts72;
  const m=t.match(/노릴 곳 \d+곳: (.+?) — 등급/);
  if(m)[...m[1].matchAll(/\[[^\]]+\] ([^·📍]+?)(?: 📍| \d| ·|$)/g)].forEach(x=>{const o=x[1].trim();counts[o]=(counts[o]||0)+1});
  else mismatch++;
  for(const p of FORBIDDEN)if(t.includes(p))viol.push(p+' @'+toeic+'/'+(hk||'미선택')+'/'+certs.length+'/'+gpa);
  if(/추천 묶음/.test(t.replace(/추천 지원 묶음/g,'')))viol.push('추천 묶음 @'+toeic+'/'+(hk||'미선택'));
  if(/확정 \d+곳 중/.test(t))viol.push('확정 n곳 중 @'+toeic+'/'+(hk||'미선택'));
  // 화면 간 일치 검사 (fix165, Claude 검토 10번)
  if(/토익 \d+(는|로|가|를)/.test(t))viol.push('토익 조사 @'+toeic);
  if(/최종 경쟁은 \d+\.\d{2}/.test(t))viol.push('경쟁률 범위 소수2자리 @'+toeic);
  const nc=(t.match(/다음 자격증 <b>|다음 자격증 ([A-Za-z가-힣]+) —/)||[])[1]||(t.match(/3\. 가장 큰 부족: 다음 자격증 ([^ —]+)/)||[])[1];
  const wk=(t.match(/다음 자격증 1순위 ([^ ]+) 미보유/)||[])[1];
  if(nc&&wk&&nc!==wk)viol.push('자격증 불일치 요약 '+nc+' vs 약점 '+wk+' @'+toeic+'/'+(hk||'미선택'));
  if(t.includes('정보보안 계열 자격증 없음'))viol.push('옛 약점 문구 @'+toeic);
  if(t.includes('※예요'))viol.push('※예요 @'+toeic);
  if(t.includes('(아래 이득표 참고) .'))viol.push('구두점 겹침 @'+toeic);
  if(t.includes('기준) (신보')||/마감 오늘(?!\s*\(\d)/.test(t)||/기관명 없음 \d/.test(t))viol.push('표시 어색 @'+toeic+'/'+(hk||'미선택'));
  if(/\d+\.\d{2}:1/.test(t))viol.push('경쟁률 소수2자리 @'+toeic+'/'+(hk||'미선택'));
  const _seg=(t.match(/노릴 곳 \d+곳: (.+?) — 등급/)||[])[1]||'';if(/(신용보증기금|기술보증기금)/.test(_seg)&&!/(대구 본사|부산 본사)/.test(_seg))viol.push('지방이전 배지 없음 @'+toeic+'/'+(hk||'미선택'));
 }catch(e){errors++;console.log('ERR',toeic,hk,e.message)}
}
const eq=(a,b)=>JSON.stringify(Object.entries(a).sort())===JSON.stringify(Object.entries(b).sort());
console.log('combos',combos,'errors',errors);
console.log('72 picks',JSON.stringify(counts72));
console.log('24 picks',JSON.stringify(counts24));
console.log((eq(counts72,BASE72)?'72 기준선 O':'72 기준선 X')+' · '+(eq(counts24,BASE24)?'24 기준선 O':'24 기준선 X')+' · 금지 문구 '+viol.length+' · 불일치 '+mismatch);
if(viol.length)console.log('위반:',viol.slice(0,20).join(' | '));
// 근거 표기 검사 (2026-12-23 Claude 검토): details 전수에서 등급 과장·과소 표기를 잡는다
const DATA=JSON.parse(data.trim().replace(/^const DATA=/,'').replace(/;$/,''));
const evGrade=(src,reviews,content,item)=>{if(/자소서/.test(String(item||''))&&/미열람|확정 불가|원문 대조 필요/.test(String(content||'')))return 'C'; // 문항 원문 미확정은 근거 A 금지 (fix390)
 const t=String(src||'').replace(/https?:\/\/\S+/g,' ');
 if(/2차|보도/.test(t))return 'C'; if(/후기|복원/.test(t))return reviews>=1?'B':'C';
 return /공고 원문|알리오|공시/.test(t)?'A':'C'};
const evViol=[];
for(const [org,v] of Object.entries(DATA))(v.details||[]).forEach((d,i)=>{
 const g=evGrade(d.source,d.reviews,d.content,d.item),title=String(d.item||''),content=String(d.content||'');
 if(/자소서/.test(title)&&/미열람|확정 불가|원문 대조 필요/.test(content)&&g!=='C')evViol.push(org+' details '+i+' '+title+' 문항 원문 미확정인데 등급 '+g);
 if((title.includes('(공고 원문)')||content.includes('[공고 원문'))&&g!=='A')evViol.push(org+' details '+i+' '+title+' 등급 '+g);
 const head=content.slice(0,200).replace(/\([^)]*근거 C[^)]*\)/g,'');
 if(g==='A'&&/복원|후기|추정/.test(head))evViol.push(org+' details '+i+' '+title+' 등급 A인데 복원·후기·추정 혼합');
});
// 겹침 목록 2027 예상일 요일 검사 (fix198): 토·일만 허용
const _ov=[...html.matchAll(/2027 예상 (\d+)\/(\d+) \(근거 C · 전년\+364일\)/g)].map(m=>new Date(2027,+m[1]-1,+m[2]).getDay());
if(_ov.length!==10||_ov.some(d=>d!==0&&d!==6))evViol.push('겹침 예상일 요일 '+_ov.join(','));
// 회귀 3종 (fix356, Claude 23:38 검토 10번): 공유 링크 탭 유지·일정 예상일·study 링크
const regViol=[];
if(!html.includes("sharedBanner')?.classList.remove('hidden');try{analyze(false);aoEnsureTodayData()}"))regViol.push('공유 보기 새로고침 시 analyze(true)로 탭 고정 위험');
try{w.eval("show('schedule')");const st=d.getElementById('schedOut').textContent;
 for(const line of st.split(/(?=IBK기업은행|예금보험공사|신용보증기금|금융감독원)/))if(/필기일 2026년[^]*10\.17/.test(line)&&!line.includes('2027 예상 10/16'))regViol.push('일정 탭 10.17 예상일 누락');
 if(!st.includes('2027 예상 10/16'))regViol.push('일정 탭 2027 예상 10/16 없음');}catch(e){regViol.push('일정 검사 오류 '+e.message)}
const studyHtml=fs.readFileSync(path.join(repo,'study/index.html'),'utf8');
const certIds=[...fs.readFileSync(path.join(repo,'study/data.js'),'utf8').matchAll(/"id":\s*"([a-z]+)"/g)].map(m=>m[1]);
for(const m of html.matchAll(/\.\.\/study\/\?cert=([a-z]+)/g))if(!certIds.includes(m[1]))regViol.push('study cert 값 없음 '+m[1]);
if(!fs.existsSync(path.join(repo,'study/index.html')))regViol.push('study/index.html 없음');
console.log('회귀3종 위반',regViol.length,regViol.join(' | '));

// 회귀 추가 (fix359, Claude 00:38 검토 1·2·3·10번)
const reg2=[];
try{const _vj=JSON.parse(fs.readFileSync(path.join(repo,'version.json'),'utf8'));
 const _fv=(html.match(/id="footVer">([^<]+)</)||[])[1];
 if(_fv!==_vj.job)reg2.push('푸터 버전 '+_fv+' != version.json '+_vj.job);
 const _rawHtml=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');if(!_rawHtml.includes("PAGE_VERSION='"+_vj.job+"'"))reg2.push('PAGE_VERSION != version.json');
}catch(e){reg2.push('버전 검사 오류 '+e.message)}
if(!html.includes('전체 직렬에서 찾기'))reg2.push('검색 0곳 전체 직렬 버튼 없음');
if(!html.includes('aoOutsideOrg')||!html.includes('곳 밖이에요'))reg2.push('354곳 밖 기관 안내 없음');
if(!html.includes('aoTodayStrip')||!html.includes('data-remain'))reg2.push('오늘 마감 띠·남은 시간 없음');
if(!html.includes("getBoundingClientRect().top>120"))reg2.push('공유 진입 요약 재스크롤 없음');
console.log('회귀추가 위반',reg2.length,reg2.join(' | '));

// 회귀 추가2 (fix362, Claude 01:38 검토 10번): 비IT 직렬·범위 밖 입력·한능검 미선택
const reg3=[];
try{for(const tr of ['금융·경영','법률'])for(const toeic of [700,800])for(const hk of ['none','1']){
 d.getElementById('toeic').value=String(toeic);d.getElementById('gpa').value='3.8';d.getElementById('hankuk').value=hk;
 w.eval("selTrack='"+tr+"'; selCerts=new Set(); analyze(true)");
 const t=d.getElementById('docOut').textContent;
 if(t.includes('IT 직렬 실제 경쟁'))reg3.push(tr+' 각주 IT 직렬 잔존');
 if(!t.includes(tr+' 직렬 실제 경쟁'))reg3.push(tr+' 각주 직렬명 없음');
}}
catch(e){reg3.push('비IT 검사 오류 '+e.message)}
try{for(const [tv,gv] of [['1200','3.8'],['-50','3.8'],['800','5.2']]){
 d.getElementById('toeic').value=tv;d.getElementById('gpa').value=gv;d.getElementById('hankuk').value='1';
 w.eval("selTrack='IT·전산·디지털'; selCerts=new Set(); analyze(true)");
 if(!d.getElementById('inputErr').textContent.includes('사이로 입력'))reg3.push('범위 밖 '+tv+'/'+gv+' 오류 문구 없음');
 if(d.getElementById('docOut').textContent.includes('학점 5.2')||d.getElementById('docOut').textContent.includes('토익 1200')||d.getElementById('docOut').textContent.includes('토익 -50'))reg3.push('범위 밖 '+tv+'/'+gv+' 조건 칩 생성됨');
}}catch(e){reg3.push('범위 밖 검사 오류 '+e.message)}
try{d.getElementById('toeic').value='800';d.getElementById('gpa').value='3.8';d.getElementById('hankuk').value='';
 w.eval("selTrack='IT·전산·디지털'; selCerts=new Set(); analyze(true)");
 const t=d.getElementById('docOut').textContent;
 if(t.includes('취득 계획'))reg3.push('한능검 미선택인데 취득 계획 표시');
 if(!t.includes('한능검 보유 여부 입력'))reg3.push('한능검 미선택 보유 여부 입력 안내 없음');
 d.getElementById('hankuk').value='none';w.eval("analyze(true)");
 if(!d.getElementById('docOut').textContent.includes('취득 계획'))reg3.push('한능검 없음인데 취득 계획 없음');
}catch(e){reg3.push('한능검 검사 오류 '+e.message)}

try{const _ao=fs.readFileSync(path.join(repo,'job/allorgs.js'),'utf8');
 const _types=JSON.parse(_ao.match(/"ncsTypes":(\[.*?\])/)[1]);
 const _map=JSON.parse(html.match(/AO_TRACK_NCS=(\{[^}]+\})/)[1]);
 for(const [k,v] of Object.entries(_map))if(!_types.includes(v))reg3.push('AO_TRACK_NCS '+k+' 값 '+v+'가 ncsTypes에 없음');
 if(_map['금융·경영']!=='금융.보험')reg3.push('금융·경영 매핑 금융.보험 아님');
 d.getElementById('toeic').value='800';d.getElementById('gpa').value='3.8';d.getElementById('hankuk').value='1';
 w.eval("selTrack='IT·전산·디지털'; selCerts=new Set(['정보처리기사']); analyze(true)");
 const _b=[...d.querySelectorAll('input[name="icsCert"]')];
 if(_b.find(b=>b.value==='정보처리기사')?.checked)reg3.push('분석 후 정처기 ics 체크됨');
 if(_b.find(b=>b.value==='한국사능력검정')?.checked)reg3.push('분석 후 한국사 ics 체크됨');
}catch(e){reg3.push('ics/매핑 검사 오류 '+e.message)}
console.log('회귀추가2 위반',reg3.length,reg3.join(' | '));


// 회귀 추가3 (fix365, Claude 02:38 검토 4번): 데이터 계약·모순 문구·접근성·홈 로드
const reg4=[];
try{
 const pinN=w.eval("typeof ALIO_PIN!=='undefined'?Object.keys(ALIO_PIN).length:0");
 const compN=w.eval("typeof ALIO_COMP26!=='undefined'?Object.keys(ALIO_COMP26).length:0");
 if(pinN<14)reg4.push('ALIO_PIN '+pinN+'곳 (<14)');
 if(compN<14)reg4.push('ALIO_COMP26 '+compN+'곳 (<14)');
 const ibk=w.eval("typeof ALIO_PIN!=='undefined'&&ALIO_PIN['IBK기업은행']?ALIO_PIN['IBK기업은행'].nope:0");
 if(ibk!==175)reg4.push('IBK PIN 인원 '+ibk+' (!=175)');
 const orgs=w.eval("Object.keys(DATA)");
 for(const o of orgs){
  d.getElementById('orgSel').value=o;w.eval('renderDetail()');
  const t=d.getElementById('detailOut').textContent;
  if(t.includes('정규직 신입 공채 없음')&&/정규직 신입/.test(t.split('공채 없음')[1]||''))reg4.push(o+' 공채 없음+정규직 신입 목록 모순');
  if(t.includes('은(는)'))reg4.push(o+' 은(는) 잔존');
  if(o==='IBK기업은행'&&!t.includes('175명'))reg4.push('IBK 카드 175명 없음');
  if(o==='IBK기업은행'&&!t.includes('2026 알리오 공고 구성'))reg4.push('IBK 공고 구성 줄 없음');
  if(o==='한국수출입은행'&&!t.includes('2019년 문항 · 최근 공고 2026년'))reg4.push('수은 자소서 시점 경고 없음');
  if(o==='한국수출입은행'&&t.includes('최신 자소서 문항(2019년)'))reg4.push('수은 최신 자소서 문항 표기 잔존');
  if(o==='금융감독원'&&t.includes('채용 사이트 주소 데이터 없음'))reg4.push('금감원 원문 링크 있는데 데이터 없음 문구');
  if(o==='한국거래소'&&!t.includes('한국거래소는 알리오 미수록'))reg4.push('한국거래소 조사 오류');
 }
 if(!d.body.textContent.includes('별도 페이지 · 88개 기관 수록'))reg4.push('푸터 별도 페이지 문구 없음');
 w.eval("show('allorgs')");
 const cur=[...d.querySelectorAll('#mainNav button[aria-current="page"]')];
 if(cur.length!==1||cur[0].dataset.tab!=='allorgs')reg4.push('aria-current allorgs 아님 ('+cur.length+')');
 const homeLoads=(html.match(/sc\.src='allorgs\.js/g)||[]).length;
 if(homeLoads!==2)reg4.push("allorgs.js 동적 로드 "+homeLoads+"곳 (!=2, 전 공공기관 탭+다음공고 이동)");
 if(!html.includes('__allorgsLoading'))reg4.push('allorgs 중복 로드 방지 플래그 없음');
 if(!html.includes("sc.src='allorgs_home.js"))reg4.push('홈 allorgs_home.js 로드 없음');
}catch(e){reg4.push('데이터 계약 검사 오류 '+e.message)}
console.log('회귀추가3 위반',reg4.length,reg4.join(' | '));

// 회귀 추가4 (fix369, Claude 03:38 검토 10건)
const reg5=[];
try{
 for(const tab of ['tab-home','tab-detail','tab-allorgs'])if(!d.querySelector('#'+tab+' .ev-legend'))reg5.push(tab+' 근거 범례 없음');
 if(!html.includes('전 공공기관 354곳에서 접수 중 보기'))reg5.push('일정→전 공공기관 접수 중 링크 없음');
 if(!html.includes('시험일 보기')||!html.includes('이 자격증 인정 기관 보기'))reg5.push('다음 자격증 행 링크 없음');
 if(!html.includes('공고 원문 링크 미확인 · 잡알리오 공고로 확인'))reg5.push('원문 링크 미확인 표기 없음');
 if(!html.includes('aoReasonChips')||!html.includes('추천 근거 전체 보기'))reg5.push('추천 근거 칩/펼침 없음');
 if(!alio.includes('"endTime": "1800"'))reg5.push('우체국 endTime 없음');
 const post=w.eval("ALIO['우체국금융개발원'].recent.find(x=>x.sn===308007)");
 if(!post||post.endTime!=='1800')reg5.push('우체국 endTime 값 오류');
 for(const o of Object.keys(w.eval('ALIO'))){
  const t=w.eval('alioDetailHtml('+JSON.stringify(o)+')');
  const m=t.match(/\d{4}년 그 외 (\d+)건 중 최근 (\d+)건 표시/);
  if(m&&+m[2]>+m[1])reg5.push(o+' 그 외 표시 건수 > 집계');
  if(/장애인|보훈|고졸/.test(t)&&t.includes('체험형')&&!t.includes('제한 전형'))reg5.push(o+' 제한 전형 칩 없음');
 }
 d.getElementById('toeic').value='800';d.getElementById('gpa').value='3.8';d.getElementById('hankuk').value='1';
 w.eval("selTrack='IT·전산·디지털'; selCerts=new Set(['정보처리기사']); analyze(true)");
 const doc=d.getElementById('docOut').textContent;
 if(!doc.includes('보정 계산식 보기')||!/25% × 1\.10 × 1\.10 ≈ 30\.3%/.test(doc))reg5.push('신보 보정 계산식 없음/불일치');
 const formula=(doc.match(/25% × 1\.10 × 1\.10 ≈ ([\d.]+)%/)||[])[1];
 if(formula&&Math.abs(25*1.1*1.1-+formula)>0.1)reg5.push('보정식 재계산 차이 >0.1%p');
}catch(e){reg5.push('fix369 검사 오류 '+e.message)}
console.log('회귀추가4 위반',reg5.length,reg5.join(' | '));
const reg6=[];
try{
 w.eval("goCertSchedule('ADP')");
 if(!d.getElementById('certSchedNotice').textContent.includes('ADP 시험일 데이터 없음'))reg6.push('ADP 시험일 데이터 없음 안내 없음');
 w.eval("goCertSchedule('SQLD')");
 if(d.getElementById('certSchedNotice').textContent.trim())reg6.push('SQLD인데 데이터 없음 안내 잔존');
 if(!d.querySelector('[data-cert="SQLD"]'))reg6.push('SQLD 일정 카드 data-cert 없음');
 if(!html.includes('[data-cert]{scroll-margin-top:72px}'))reg6.push('data-cert scroll-margin 없음');
 d.getElementById('aoView').value='open';w.eval("goAoCert('ADP')");
 if(d.getElementById('aoView').value!=='orgs')reg6.push('goAoCert aoView orgs 아님');
 if(!html.includes('인정 기관 '+''+'\'')&&!html.includes('인정 기관 '))reg6.push('인정 기관 N곳 표시 코드 없음');
 const layout=fs.readFileSync(path.join(repo,'tools/check_layout.py'),'utf8');
 if(!layout.includes('urljoin(URL, "../version.json")'))reg6.push('check_layout urljoin 없음');
 if(layout.includes('urlopen("https://choihuiseok.github.io'))reg6.push('check_layout 라이브 URL 고정 잔존');
}catch(e){reg6.push('fix370 검사 오류 '+e.message)}
console.log('회귀추가5 위반',reg6.length,reg6.join(' | '));
const reg7=[];
try{
 for(const id of ['stOrg','stBody','stContact'])if(!d.querySelector('label[for="'+id+'"]'))reg7.push(id+' label 없음');
 if(!html.includes('링크에 직렬·토익·말하기·학점(만점)·한능검·자격증(없음 체크 포함)·지역이 담겨요'))reg7.push('공유 안내 항목 불일치');
 if(!html.includes('[data-remain]::after{content:attr(data-printed)'))reg7.push('인쇄 남은시간 숨김 없음');
 if(!html.includes("'URL:'+(url||'https://choihuiseok.github.io/history-webtoon/job/#schedule')"))reg7.push('ICS URL 없음');
 if(!html.includes('[확정·체험형·정규직 아님]'))reg7.push('ICS 체험형 표기 없음');
 if(!html.includes("sharedMode)_ncs=AO_TRACK_NCS[selTrack]"))reg7.push('공유 직렬 배지 우선 없음');
 const rec=d.getElementById('recOut').textContent;
 if(rec.includes('[상대적 안정]'))reg7.push('#rec 상대적 안정 단독 표기 잔존');
 w.eval("renderIcsPicker()");
 const orgs=[...d.querySelectorAll('input[name="icsOrg"]')];
 if(!orgs.some(b=>b.checked))reg7.push('ICS 기본 선택 0개');
}catch(e){reg7.push('fix391 검사 오류 '+e.message)}
console.log('회귀추가6 위반',reg7.length,reg7.join(' | '));
const reg8=[];
try{
 const home=fs.readFileSync(path.join(repo,'job/allorgs_home.js'),'utf8');
 const total=+(home.match(/"total":\s*(\d+)/)||[])[1];
 for(const m of html.matchAll(/75,4\d\d/g)){const v=+m[0].replace(',','');if(total&&v!==total)reg8.push('하드코딩 총건수 '+m[0]+' != ALLORGS_HOME.total '+total)}
 d.getElementById('toeic').value='800';d.getElementById('gpa').value='3.8';d.getElementById('hankuk').value='1';
 w.eval("selTrack='IT·전산·디지털'; selCerts=new Set(['정보처리기사','SQLD']); analyze(true)");
 const sc=d.getElementById('summaryCard');
 const firsts=[...sc.querySelectorAll('.sum-first')].map(e=>e.textContent);
 if(firsts.some(t=>/\d\.\s+(근거↓|…)/.test(t)||/최종 경쟁은 \d+\.\s/.test(t)))reg8.push('요약 첫 문장 소수점 절단: '+firsts.join(' / '));
 if(sc.querySelectorAll(':scope > details').length!==3)reg8.push('summaryCard 직계 details '+sc.querySelectorAll(':scope > details').length+'개 (3개 기대: 1순위 기준·근거·링크에 담기는 것)');
 if(!d.getElementById('sumWhy'))reg8.push('sumWhy 없음');
 const t3=firsts[2]||'';
 if(t3.includes('ADP')&&!sc.innerHTML.includes('시행기관 원문에서 일정 확인'))reg8.push('ADP 시행기관 원문 링크 없음');
 const wk=sc.textContent;
 if(/예상(?!\s*(\d+\/\d+\s*)?C (전년)?\+364일 추정)/.test([...sc.querySelectorAll('.sum-first')].map(e=>e.textContent).join(' ')))reg8.push('요약 예상 뒤 근거 배지 없음');
 if(!html.includes('18시 지남, 이미 마감됐을 수 있어요'))reg8.push('오늘 마감 띠 18시 경고 없음');
 if(!html.includes('직렬 무관'))reg8.push('직렬 무관 칩 없음');
 if(!html.includes('시험일 원문 확인')||!html.includes("(시험 '"))reg8.push('자격증 띠 시험일 표기 없음');
 if(!html.includes('공유받은 조건으로 본 결과예요')||!html.includes('sharedToMine'))reg8.push('공유받은 조건 안내 없음');
 if(!html.includes('전체 목록의 시각 미확인 숨기기'))reg8.push('시각 미확인 토글 없음');
 if(!html.includes('aoToggleUnk')||html.includes('__hideUnkTime=!window.__hideUnkTime;renderHome'))reg8.push('토글 renderHome 재호출 잔존');
 if(html.indexOf('id="summaryToday"')<html.indexOf('sumWhy'))reg8.push('summaryToday 위치 오류');
 if(!html.includes('난이도 순 아님'))reg8.push('난이도 순 아님 경고 없음');
}catch(e){reg8.push('fix400 검사 오류 '+e.message)}
console.log('회귀추가7 위반',reg8.length,reg8.join(' | '));
const reg9=[];
try{
 if(html.indexOf('id="tracks"')>html.indexOf('id="toeic"'))reg9.push('직렬이 토익보다 아래');
 if(!html.includes('trackStickyLine')||!html.includes('(기본값)'))reg9.push('직렬 기본값 표시 없음');
 if(!html.includes('reloc-chip')||!html.includes('body.compact-hero #relocBanner'))reg9.push('지방이전 배너 compact 없음');
 if(!html.includes('aoNextLine')||!html.includes('다음 마감:'))reg9.push('다음 마감 줄 없음');
 if(!html.includes('오늘 마감(시각 미확인 · 띠 표시)'))reg9.push('오늘 마감 접기 없음');
 if(!html.includes('한국자산관리공사는 한능검 2급 이상 필수라 빠졌어요'))reg9.push('캠코 빠짐 안내 없음');
 if(!html.includes('둘 다 순위·합격 가능성이 아니에요'))reg9.push('빵꾸 척도 안내 없음');
 if(!html.includes('ALIO_MISSING.map'))reg9.push('미수록 7곳 이름 없음');
 if(html.includes('예상 <span class="ev ev-b">B 전년 패턴'))reg9.push('날짜 예상 B 배지 잔존');
}catch(e){reg9.push('fix403 검사 오류 '+e.message)}
console.log('회귀추가8 위반',reg9.length,reg9.join(' | '));
if(!html.includes('문항 원문 미확정'))evViol.push('evBadge 문항 원문 미확정 표기 코드 없음');
console.log('근거 표기 위반',evViol.length,evViol.join(' | '));

const reg10=[];
try{
 // 연도 전환 회귀(fix563, 클로드 16:38 지적): 집계 연도 폴백이 해 넘김에서 0건이 되지 않아야 한다
 const pickYear=(asof,years)=>{const y=asof.slice(0,4);const ys=years.filter(v=>v<=y).sort();return ys.includes(y)?y:(ys[ys.length-1]||y)};
 const cases=[['2026-12-31',['2025','2026'],'2026'],['2027-01-01',['2025','2026'],'2026'],['2027-06-01',['2025','2026','2027'],'2027'],['2028-01-01',['2026','2027'],'2027']];
 for(const [a,ys,want] of cases){const got=pickYear(a,ys);if(got!==want)reg10.push('연도 폴백 '+a+' -> '+got+' (기대 '+want+')')}
 const py=fs.readFileSync(path.join(repo,'tools/build_alio.py'),'utf8');
 if(!py.includes("_years[-1]"))reg10.push('build_alio.py 연도 폴백 코드 없음');
 const alio=fs.readFileSync(path.join(repo,'job/alio.js'),'utf8');
 const cy=(alio.match(/ALIO_COMP_YEAR="(\d{4})"/)||[])[1];
 if(!cy)reg10.push('ALIO_COMP_YEAR 없음');
 const pinM=alio.match(/const ALIO_PIN=(\{.*\});/); const compM=alio.match(/const ALIO_COMP26=(\{.*\});/);
 if(pinM){const pin=JSON.parse(pinM[1]);if(Object.keys(pin).length<14)reg10.push('ALIO_PIN '+Object.keys(pin).length+'곳 (<14)')}
 if(compM){const comp=JSON.parse(compM[1]);for(const [k,v] of Object.entries(comp)){if(!v.total)reg10.push(k+' 집계 0건 (연도 전환 의심)')}}
 if(!html.includes('확정 공고 3건 반영'))reg10.push('푸터 일정 갱신 표기 없음');
 if(/일정 데이터[^<]*\d+일 전/.test(html))reg10.push('일정 데이터 N일 전 표기 잔존');
}catch(e){reg10.push('연도 전환 검사 오류 '+e.message)}
console.log('회귀추가9(연도전환) 위반',reg10.length,reg10.join(' | '));
const reg11=[];
try{
 // fix564 클로드 17:38 지적: .ics 예상 제목 표기·종일 일정·모바일 390px 잘림 방지 CSS
 if(!html.includes('(예상 · 전년 패턴 · 근거 B)'))reg11.push('ics 예상 제목 표기 없음');
 if(!html.includes('DTSTART;VALUE=DATE:'))reg11.push('ics 종일 일정 표기 없음');
 if(!html.includes('@media(max-width:480px){button.chip'))reg11.push('모바일 480px 버튼 줄바꿈 CSS 없음');
 if(!html.includes('[data-icsbtn]{display:block;width:100%'))reg11.push('캘린더 버튼 모바일 전폭 CSS 없음');
}catch(e){reg11.push('fix564 검사 오류 '+e.message)}
console.log('회귀추가10(ics·모바일) 위반',reg11.length,reg11.join(' | '));
const reg12=[];
try{
 // fix565 클로드 18:38 지적: .ics DTSTART가 2027년·종일인지, 접수 중 6건/0건 범위 라벨 구분
 if(!html.includes('new Date(2027,a-1,1)'))reg12.push('ics 예상 일정 2027 고정 없음');
 if(!html.includes('while(_pd<_today)_pd.setDate(_pd.getDate()+364)'))reg12.push('ics 공고 확인 +364일 롤포워드 없음');
 if(!html.includes('if(start<today)return false'))reg12.push('ics 지난 날짜 제외 없음');
 const dt=(html.match(/DTSTART;VALUE=DATE:/g)||[]).length;
 if(dt<4)reg12.push('ics 종일 DTSTART '+dt+'곳 (<4)');
 if(/DTSTART(?!;VALUE=DATE)/.test(html))reg12.push('ics 종일 아닌 DTSTART 잔존');
}catch(e){reg12.push('fix565 검사 오류 '+e.message)}
console.log('회귀추가11(ics날짜) 위반',reg12.length,reg12.join(' | '));
const reg13=[];
try{
 // fix566 클로드 19:38 지적: 기호 버튼 aria-label·토글 칩 aria-pressed·D-day 기준 통일(KST 오늘)
 if(!html.includes("aria-pressed"))reg13.push('aria-pressed 동기화 없음');
 if(!html.includes("'↗':'새 창에서 열기'"))reg13.push('기호 버튼 aria-label 매핑 없음');
 if(!/function alioDday\(x\)\{[^}]*kstToday\(\)/.test(html))reg13.push('alioDday KST 기준 아님');
 if(!/function aoDday\(end\)\{const t=kstToday\(\)/.test(html))reg13.push('aoDday KST 기준 아님');
 // D-day 계산에 추출 기준일(ALIO_ASOF)을 쓰는 곳이 없어야 한다
 if(/D-['"]?\s*\+[^;\n]{0,60}ALIO_ASOF/.test(html))reg13.push('D-day에 추출 기준일 사용 의심');
}catch(e){reg13.push('fix566 검사 오류 '+e.message)}
console.log('회귀추가12(접근성·Dday기준) 위반',reg13.length,reg13.join(' | '));
const reg14=[];
try{
 // fix567 클로드 20:38 지적: 모든 input·select에 label/aria-label, target=_blank rel=noopener
 const fors=new Set([...html.matchAll(/<label[^>]*\bfor="([^"]+)"/g)].map(m=>m[1]));
 for(const m of html.matchAll(/<(?:input|select)\b[^>]*>/g)){
   const tag=m[0]; if(/type="(?:hidden|submit|button)"/.test(tag))continue;
   const id=(tag.match(/\bid="([^"]+)"/)||[])[1];
   if(tag.includes('aria-label=')||(id&&fors.has(id)))continue;
   // 동적 생성 체크박스(data-wk·data-tl·name=ics*)는 옆 글자와 함께 렌더됨
   if(/data-(?:wk|tl)=|name="ics/.test(tag))continue;
   reg14.push('이름 없는 컨트롤 '+(id||tag.slice(0,60)));
 }
 const blanks=[...html.matchAll(/target="_blank"(?![^>]*\brel="[^"]*noopener)/g)].length;
 if(blanks)reg14.push('rel=noopener 없는 target=_blank '+blanks+'곳');
}catch(e){reg14.push('fix567 검사 오류 '+e.message)}
console.log('회귀추가13(컨트롤이름·noopener) 위반',reg14.length,reg14.join(' | '));
const reg15=[];
try{
 // fix569 클로드 21:38 지적: 12px 미만 글자 0, 주요 결과 칸 aria-live, 건너뛰기 링크, th scope
 for(const m of html.matchAll(/font-size:\s*([\d.]+)px/g)) if(parseFloat(m[1])<12) reg15.push('12px 미만 글자 '+m[1]+'px');
 for(const id of ['homeOut','docOut','recOut','aoSummary']){
   const m=html.match(new RegExp('<div id="'+id+'"[^>]*>'));
   if(!m||!m[0].includes('aria-live=')) reg15.push(id+' aria-live 없음');
 }
 if(!html.includes('class="skip-link" href="#main"')) reg15.push('건너뛰기 링크 없음');
 if(!html.includes('<main id="main"')) reg15.push('main id 없음');
 for(const m of html.matchAll(/<th(?=[\s>])[^>]*>/g)) if(!m[0].includes('scope=')) reg15.push('scope 없는 th '+m[0].slice(0,50));
 if(html.includes("'<th'+")) reg15.push('동적 th scope 없음');
}catch(e){reg15.push('fix569 검사 오류 '+e.message)}
console.log('회귀추가14(글자12px·aria-live·건너뛰기·th scope) 위반',reg15.length,reg15.join(' | '));
const reg16=[];
try{
 // fix570 클로드 22:38 지적: input·select·textarea·table 접근 가능한 이름(label for/감싸기, aria-label, aria-labelledby, caption)
 const labelFors=new Set([...html.matchAll(/<label[^>]*for="([^"]+)"/g)].map(m=>m[1]));
 for(const m of html.matchAll(/<(input|select|textarea|table)(?=[\s>])[^>]*>/g)){
   const tag=m[0];
   if(tag.includes('aria-label=')||tag.includes('aria-labelledby=')) continue;
   const idm=tag.match(/id="([^"]+)"/);
   if(idm&&labelFors.has(idm[1])) continue;
   const pre=html.slice(Math.max(0,m.index-160),m.index);
   const li=pre.lastIndexOf('<label');
   if(li>=0&&!pre.slice(li).includes('</label>')) continue;
   if(m[1]==='table'&&html.slice(m.index,m.index+200).includes('<caption')) continue;
   reg16.push('이름 없는 '+m[1]+' '+tag.slice(0,70));
 }
}catch(e){reg16.push('fix570 검사 오류 '+e.message)}
console.log('회귀추가15(접근 가능한 이름) 위반',reg16.length,reg16.join(' | '));
const reg17=[];
try{
 // fix571 클로드 23:38 지적: 같은 규칙 글자색·배경색 쌍 대비 4.5:1 이상, button/a :focus-visible, outline none 0
 const lum=hx=>{hx=hx.slice(1);if(hx.length===3)hx=[...hx].map(c=>c+c).join('');
   const [r,g,b]=[0,2,4].map(i=>parseInt(hx.slice(i,i+2),16)/255).map(c=>c<=0.03928?c/12.92:Math.pow((c+0.055)/1.055,2.4));
   return .2126*r+.7152*g+.0722*b};
 const cr=(a,b)=>{const [x,y]=[lum(a),lum(b)].sort((m,n)=>n-m);return (x+.05)/(y+.05)};
 for(const m of html.matchAll(/\{([^}]*)\}/g)){
   const c=m[1].match(/(?:^|;)color:\s*(#[0-9a-fA-F]{3,6})/), bg=m[1].match(/background(?:-color)?:\s*(#[0-9a-fA-F]{3,6})/);
   if(c&&bg&&cr(c[1],bg[1])<4.5) reg17.push('대비 미달 '+c[1]+' on '+bg[1]+' '+cr(c[1],bg[1]).toFixed(2));
 }
 for(const bad of ['color:#888','color:#999','color:#d97706','color:#8a6d00'])
   if(html.includes(bad)) reg17.push('저대비 색 잔존 '+bad);
 if(!html.includes('button:focus-visible')||!html.includes('a:focus-visible')) reg17.push('button/a focus-visible 없음');
 if(/outline\s*:\s*(none|0)/.test(html)) reg17.push('outline none 존재');
}catch(e){reg17.push('fix571 검사 오류 '+e.message)}
console.log('회귀추가16(대비·포커스) 위반',reg17.length,reg17.join(' | '));
const reg18=[];
try{
 // fix572 클로드 00:38 지적: reduced-motion에서 smooth 끄기, 공용 스크롤 함수 밖 behavior:'smooth' 0, 제목 단계 건너뜀 0
 if(!html.includes('@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}'))reg18.push('reduced-motion CSS 없음');
 if(!html.includes('function smoothScroll(el,opts)'))reg18.push('공용 smoothScroll 없음');
 if(html.includes("behavior:'smooth'"))reg18.push("공용 함수 밖 behavior:'smooth' 잔존");
 const heads=[...html.matchAll(/<h([1-6])(?=[\s>])/g)].map(m=>+m[1]);
 for(let i=1;i<heads.length;i++) if(heads[i]-heads[i-1]>1) reg18.push('제목 단계 건너뜀 h'+heads[i-1]+'->h'+heads[i]);
}catch(e){reg18.push('fix572 검사 오류 '+e.message)}
console.log('회귀추가17(reduced-motion·제목단계) 위반',reg18.length,reg18.join(' | '));

const reg19=[];
try{
 // fix573 클로드 01:38 지적: 탭 section 이름, aria-controls 실재, aria-current 1개
 const secs=[...html.matchAll(/<section id="tab-(\w+)"([^>]*)>/g)];
 if(secs.length!==9) reg19.push('탭 section 수 '+secs.length);
 const navBtns={};
 for(const m of html.matchAll(/<button (?:type="button" )?data-tab="(\w+)"([^>]*)>([^<]*)<\/button>/g)) navBtns[m[1]]={attrs:m[2],text:m[3].trim()};
 for(const m of secs){
  const tab=m[1], attrs=m[2];
  const lab=attrs.match(/aria-labelledby="([^"]+)"/), al=attrs.match(/aria-label="([^"]+)"/);
  if(!lab&&!al) reg19.push('section 이름 없음 tab-'+tab);
  if(lab&&!html.includes('id="'+lab[1]+'"')) reg19.push('aria-labelledby 대상 없음 '+lab[1]);
  if(al&&navBtns[tab]&&al[1]!==navBtns[tab].text) reg19.push('aria-label≠내비 글자 tab-'+tab);
  const btn=navBtns[tab];
  if(!btn) reg19.push('내비 버튼 없음 '+tab);
  else if(!btn.attrs.includes('aria-controls="tab-'+tab+'"')) reg19.push('aria-controls 없음/불일치 '+tab);
 }
 const cur=(html.match(/<button (?:type="button" )?data-tab="\w+"[^>]*aria-current="page"/g)||[]).length;
 if(cur!==1) reg19.push('정적 aria-current 수 '+cur);
 if(/role="tab(list)?"/.test(html)) reg19.push('role=tab 잔존');
}catch(e){reg19.push('fix573 검사 오류 '+e.message)}
console.log('회귀추가18(section이름·aria-controls) 위반',reg19.length,reg19.join(' | '));
const reg20=[];
try{
 // fix574 클로드 02:38 지적: forced-colors에서 선택 칩·막대가 배경색만으로 구분되지 않게
 const fm=html.match(/@media \(forced-colors: active\)\{([^}]*)\}/);
 if(!fm) reg20.push('forced-colors 규칙 없음');
 else{
  const blk=html.slice(fm.index,fm.index+400);
  if(!/\.chip\.on\{background:Highlight;color:HighlightText;border-color:Highlight\}/.test(blk)) reg20.push('.chip.on Highlight 규칙 없음');
  if(!/\.bar i\{background:Highlight\}/.test(blk)) reg20.push('.bar i Highlight 규칙 없음');
  if(!/\.bar\{[^}]*border:1px solid CanvasText/.test(blk)) reg20.push('.bar CanvasText 테두리 없음');
 }
}catch(e){reg20.push('fix574 검사 오류 '+e.message)}
console.log('회귀추가19(forced-colors) 위반',reg20.length,reg20.join(' | '));
const reg21=[];
try{
 // fix576 클로드 03:38 지적: 검색 칸 enterkeyhint·spellcheck, stOrg/stContact autocomplete=off, tel/email 자동완성 0
 for(const m of html.matchAll(/<input[^>]*type="search"[^>]*>/g)){
  if(!m[0].includes('enterkeyhint=')) reg21.push('검색 enterkeyhint 없음 '+m[0].slice(0,60));
  if(!m[0].includes('spellcheck="false"')) reg21.push('검색 spellcheck 없음 '+m[0].slice(0,60));
  if(!m[0].includes('autocomplete="off"')) reg21.push('검색 autocomplete 없음 '+m[0].slice(0,60));
 }
 for(const id of ['stOrg','stContact']){
  const m=html.match(new RegExp('<input id="'+id+'"[^>]*>'));
  if(!m||!m[0].includes('autocomplete="off"')) reg21.push(id+' autocomplete=off 없음');
 }
 if(/autocomplete="(tel|email)"/.test(html)) reg21.push('tel/email 자동완성 존재');
}catch(e){reg21.push('fix576 검사 오류 '+e.message)}
console.log('회귀추가20(검색입력·자동완성) 위반',reg21.length,reg21.join(' | '));
const reg22=[];
try{
 // fix577 클로드 04:38 지적: 빈 #toast 라이브 영역을 처음 DOM에 두고, 결과 알림 경로는 하나만
 const tm=html.match(/<div id="toast"[^>]*><\/div>/);
 if(!tm) reg22.push('처음 DOM에 빈 #toast 없음');
 else{
  if(!tm[0].includes('role="status"')) reg22.push('#toast role=status 없음');
  if(!tm[0].includes('aria-live="polite"')) reg22.push('#toast aria-live 없음');
 }
 for(const id of ['expBackupMsg','expRestoreMsg']){
  const m=html.match(new RegExp('<span[^>]*id="'+id+'"[^>]*>'));
  if(!m||!m[0].includes('role="status"')) reg22.push(id+' role=status 없음');
 }
 // expBackup/expRestoreAdd는 toast를 같이 부르지 않는다(같은 결과 두 번 알림 금지)
 for(const fn of ['expBackup','expRestoreAdd']){
  const i=html.indexOf('function '+fn);
  const seg=i>=0?html.slice(i,i+2500):'';
  if(seg.includes('toast(')) reg22.push(fn+' toast 중복 알림');
 }
}catch(e){reg22.push('fix577 검사 오류 '+e.message)}
console.log('회귀추가21(toast라이브영역) 위반',reg22.length,reg22.join(' | '));
const reg23=[];
try{
 // fix578 클로드 05:38 지적: canonical 1개=og:url·쿼리 없음, favicon, og:image:alt, 공유 링크 쿼리 없음, ?v= 주소창 제거
 const can=[...html.matchAll(/<link rel="canonical" href="([^"]+)">/g)];
 if(can.length!==1) reg23.push('canonical 수 '+can.length);
 const ogu=html.match(/<meta property="og:url" content="([^"]+)">/);
 if(!ogu||(can[0]&&can[0][1]!==ogu[1])) reg23.push('canonical≠og:url');
 if(can[0]&&can[0][1].includes('?')) reg23.push('canonical 쿼리 포함');
 if(ogu&&ogu[1].includes('?v=')) reg23.push('og:url ?v= 포함');
 if(!/<link rel="icon" href="data:image\/svg\+xml,/.test(html)) reg23.push('favicon SVG data URI 없음');
 if(!html.includes('<meta property="og:image:alt"')) reg23.push('og:image:alt 없음');
 if(!html.includes('<meta property="og:locale" content="ko_KR">')) reg23.push('og:locale 없음');
 if(!html.includes("const url=location.origin+location.pathname+condHash()")) reg23.push('shareCond 쿼리 제외 구조 없음');
 const raw=fs.readFileSync(path.join(repo,'job/index.html'),'utf8'); // PAGE_VERSION 스크립트는 jsdom용 html에서 제거되므로 원본으로 검사
 if(!raw.includes("searchParams.delete('v')")||!raw.includes('history.replaceState')) reg23.push('?v= 주소창 제거 없음');
}catch(e){reg23.push('fix578 검사 오류 '+e.message)}
console.log('회귀추가22(canonical·favicon·공유쿼리) 위반',reg23.length,reg23.join(' | '));
const reg24=[];
try{
 // fix579 클로드 06:38 지적: aria-pressed는 button[data-toggle]에만, a·summary에 0, 동기화 스크립트 판정 고정
 const raw=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(!raw.includes("el.tagName==='BUTTON'&&el.hasAttribute('data-toggle')")) reg24.push('동기화 data-toggle 판정 없음');
 if(raw.includes("contains('chip'))el.setAttribute('aria-pressed'")) reg24.push('모든 chip aria-pressed 잔존');
 if(/<a[^>]*aria-pressed/.test(raw)) reg24.push('a aria-pressed 존재');
 if(/<summary[^>]*aria-expanded/.test(raw)) reg24.push('summary aria-expanded 존재');
 for(const pat of ['data-toggle data-f=','data-toggle data-v="${x}" onclick="${fn}(this)"','data-toggle data-v="${x}" onclick="toggleCert(this)"','data-toggle data-exptag=','data-toggle onclick="certFilter=','data-toggle onclick="homeAddCert('])
  if(!raw.includes(pat)) reg24.push('data-toggle 누락: '+pat);
 if((raw.match(/data-toggle data-f=/g)||[]).length!==7) reg24.push('일정 필터 data-toggle 수 다름');
}catch(e){reg24.push('fix579 검사 오류 '+e.message)}
console.log('회귀추가23(토글칩 aria-pressed) 위반',reg24.length,reg24.join(' | '));
const reg25=[];
try{
 // fix580 클로드 07:38 지적: 푸터·PAGE_VERSION·ASSET_V·version.json 동일값,
 // 데이터 파일 ?v=는 파일 내용 해시(sha256 앞 8자)와 일치해야 함.
 // 파일만 바꾸고 쿼리를 안 바꾸면 옛 캐시가 나가므로 여기서 막는다. 배포는 exit 0일 때만.
 const crypto=require('crypto');
 const raw=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const vj=JSON.parse(fs.readFileSync(path.join(repo,'version.json'),'utf8'));
 const foot=(raw.match(/id="footVer">([^<]+)</)||[])[1];
 const page=(raw.match(/PAGE_VERSION='([^']+)'/)||[])[1];
 const asset=(raw.match(/const ASSET_V='([^']+)'/)||[])[1];
 for(const [nm,val] of [['푸터',foot],['PAGE_VERSION',page],['ASSET_V',asset]])
  if(val!==vj.job)reg25.push(nm+' '+val+' != version.json '+vj.job);
 for(const f of ['data.js','alio.js','allorgs.js','allorgs_home.js','cutdata.js','trackhist.js']){
  const h=crypto.createHash('sha256').update(fs.readFileSync(path.join(repo,'job',f))).digest('hex').slice(0,8);
  const qs=[...raw.matchAll(new RegExp('(?<![A-Za-z0-9_])'+f.replace('.','\\.')+'\\?v=([A-Za-z0-9_-]+)','g'))].map(m=>m[1]);
  if(!qs.length)reg25.push(f+' ?v= 없음');
  for(const q of qs)if(q!==h)reg25.push(f+' ?v='+q+' != 내용해시 '+h);
 }
 if(/\.js\?v='\+(typeof )?ASSET_V/.test(raw))reg25.push('데이터 파일이 ASSET_V 쿼리 사용');
}catch(e){reg25.push('fix580 검사 오류 '+e.message)}
console.log('회귀추가24(버전동일·데이터해시) 위반',reg25.length,reg25.join(' | '));
// fix581: preload 주소는 실제 script 주소와 ?v=까지 동일해야 이중 다운로드가 없다. allorgs_home은 홈 해시일 때만 조건부 preload. 서비스워커 등록 금지(캐시 문제·버전 강제 새로고침 충돌).
const reg26=[];
try{
 const raw2=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 for(const f of ['data.js','alio.js']){
  const pre=(raw2.match(new RegExp('<link rel="preload" as="script" href="('+f.replace('.','\\.')+'\\?v=[A-Za-z0-9_-]+)">'))||[])[1];
  const scr=(raw2.match(new RegExp('<script src="('+f.replace('.','\\.')+'\\?v=[A-Za-z0-9_-]+)">'))||[])[1];
  if(!pre)reg26.push(f+' preload 없음'); else if(pre!==scr)reg26.push(f+' preload '+pre+' != script '+scr);
 }
 if(!/location\.hash==='#home'[\s\S]{0,200}allorgs_home\.js\?v=/.test(raw2))reg26.push('allorgs_home 조건부 preload 없음');
 if(/<link rel="preload"[^>]*allorgs_home/.test(raw2))reg26.push('allorgs_home 무조건 preload');
 if(/serviceWorker\.register/.test(raw2))reg26.push('서비스워커 등록 있음');
}catch(e){reg26.push('fix581 검사 오류 '+e.message)}
console.log('회귀추가25(preload일치·SW금지) 위반',reg26.length,reg26.join(' | '));
// fix583: theme-color는 --navy와 동일, text-size-adjust는 100%(none이면 사용자 글자 크기 변경 불가),
// viewport에 확대 금지(user-scalable=no·maximum-scale) 금지. viewport-fit=cover를 넣으면
// 상단 sticky·하단 고정·가로 좌우에 env(safe-area-inset-*)가 함께 있어야 한다(모바일 실측 전에는 cover 금지).
const reg27=[];
try{
 const raw3=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const navy=(raw3.match(/--navy:(#[0-9a-fA-F]{6})/)||[])[1];
 const tc=(raw3.match(/<meta name="theme-color" content="([^"]+)">/)||[])[1];
 if(!tc)reg27.push('theme-color 없음'); else if(tc.toLowerCase()!==String(navy).toLowerCase())reg27.push('theme-color '+tc+' != --navy '+navy);
 if(!/text-size-adjust:100%/.test(raw3))reg27.push('text-size-adjust:100% 없음');
 if(/text-size-adjust:\s*none/.test(raw3))reg27.push('text-size-adjust none 금지');
 const vp3=(raw3.match(/<meta name="viewport" content="([^"]+)">/)||[])[1]||'';
 if(/user-scalable\s*=\s*no|maximum-scale/.test(vp3))reg27.push('viewport 확대 금지 있음');
 if(/viewport-fit\s*=\s*cover/.test(vp3)){
  for(const dir of ['top','bottom','left','right'])
   if(!raw3.includes('env(safe-area-inset-'+dir))reg27.push('cover인데 safe-area-inset-'+dir+' 없음');
 }
}catch(e){reg27.push('fix583 검사 오류 '+e.message)}
console.log('회귀추가26(theme-color·글자크기·확대금지) 위반',reg27.length,reg27.join(' | '));
// fix584: 다크 배경이 없고 하드코딩 hex가 많아 color-scheme:light만 선언해 자동 다크 반전·기본 컨트롤 불일치를 막는다.
// theme-color media 변형은 실제 다크 배경이 생긴 뒤에. 하드코딩 hex는 기준값 286을 넘으면 안 되고, 줄이면 기준값도 낮춘다.
const reg28=[];
try{
 const raw4=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(!/<meta name="color-scheme" content="light">/.test(raw4))reg28.push('meta color-scheme light 없음');
 if(!/:root\{color-scheme:light;/.test(raw4))reg28.push(':root color-scheme:light 없음');
 if(/color-scheme:\s*light dark|color-scheme:\s*dark/.test(raw4))reg28.push('다크 배경 없이 dark 선언 있음');
 if(/<meta name="theme-color"[^>]*media=/.test(raw4))reg28.push('theme-color media 변형은 다크 배경 도입 후');
 const hexCount=(raw4.match(/#[0-9a-fA-F]{3,8}\b/g)||[]).length;
 if(hexCount>286)reg28.push('하드코딩 hex '+hexCount+' > 기준 286');
}catch(e){reg28.push('fix584 검사 오류 '+e.message)}
console.log('회귀추가27(color-scheme·hex상한) 위반',reg28.length,reg28.join(' | '));
// fix585: JS 꺼진 사용자에게 빈 화면 대신 안내. manifest는 모바일 실측 0/8이라 보류.
const reg29=[];
try{
 const raw5=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const ns=raw5.match(/<noscript>([\s\S]*?)<\/noscript>/gi)||[];
 if(ns.length!==1)reg29.push('noscript '+ns.length+'개 (정확히 1개 필요)');
 else if(!/자바스크립트/.test(ns[0])||ns[0].replace(/<[^>]+>/g,'').trim().length<20)reg29.push('noscript 안내 문구 비었거나 짧음');
 // fix600: manifest 보류 해제 — 단 display는 회귀추가43이 minimal-ui로 고정(standalone 금지, 모바일 실측 0/8)
}catch(e){reg29.push('fix585 검사 오류 '+e.message)}
console.log('회귀추가28(noscript) 위반',reg29.length,reg29.join(' | '));
// fix586: form이 없어도 모든 button에 type 명시(나중에 form 안에 들어가면 기본값 submit으로 새로고침 방지).
// 표 이름은 aria-label·caption 중 하나만(둘 다면 스크린리더 중복 낭독).
const reg30=[];
try{
 const raw6=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const btns6=raw6.match(/<button[^>]*>/gi)||[];
 const noType6=btns6.filter(b=>!/\btype=/.test(b));
 if(noType6.length)reg30.push('type 없는 button '+noType6.length+'개');
 const tabs6=raw6.match(/<table[^>]*>/gi)||[];
 const noName6=tabs6.filter(t=>!/aria-label=/.test(t));
 if(noName6.length)reg30.push('aria-label 없는 table '+noName6.length+'개');
 if(/<caption[\s>]/i.test(raw6))reg30.push('caption 있음 (aria-label과 중복 낭독 방지 위해 하나만)');
}catch(e){reg30.push('fix586 검사 오류 '+e.message)}
console.log('회귀추가29(button type·표 이름 하나) 위반',reg30.length,reg30.join(' | '));

// fix587: 연결 없는 label 금지. 단일 컨트롤은 label for(aria-label 중복 금지), 그룹은 .grouplabel+role=group aria-labelledby.
const reg31=[];
try{
 const raw7=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const labels7=[...raw7.matchAll(/<label([^>]*)>([\s\S]*?)<\/label>/g)];
 const un7=labels7.filter(m=>!/\bfor=/.test(m[1])&&!/<(input|select|textarea)/.test(m[2]));
 if(un7.length)reg31.push('연결 없는 label '+un7.length+'개');
 const fors7=new Set([...raw7.matchAll(/<label[^>]+for="([^"]+)"/g)].map(m=>m[1]));
 const dup7=[...raw7.matchAll(/<(?:input|select|textarea)([^>]*)>/g)].filter(m=>{const id=(m[1].match(/id="([^"]+)"/)||[])[1];return id&&fors7.has(id)&&/aria-label=/.test(m[1])});
 if(dup7.length)reg31.push('label for와 aria-label 중복 컨트롤 '+dup7.length+'개');
 for(const g of ['tracks','certs','region','expTagChips']){
   const re=new RegExp('id="'+g+'"[^>]*role="group"[^>]*aria-labelledby="[^"]+Label"');
   if(!re.test(raw7))reg31.push(g+' role=group 연결 없음');
 }
}catch(e){reg31.push('fix587 검사 오류 '+e.message)}
console.log('회귀추가30(label 연결·그룹 이름) 위반',reg31.length,reg31.join(' | '));
// fix589: 반복 링크 문구는 기관명 aria-label 필수(화면 글자로 시작), type=search 6개 전부 입력 속성 고정 (클로드 15:38 지적)
const reg32=[];
try{
 const raw8=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const anchors8=[...raw8.matchAll(/<a\b([^>]*)>(공고 보기 →|잡알리오 공고 보기|공고 원문 보기)<\/a>/g)];
 if(anchors8.length<11)reg32.push('반복 링크 템플릿 '+anchors8.length+'개 (<11, 검사 대상 축소 의심)');
 for(const m of anchors8){
   const base=m[2].replace(' →','');
   if(!m[1].includes('aria-label="'+base+' — '))reg32.push('기관명 aria-label 없는 반복 링크: '+m[2]);
 }
 const searches8=[...raw8.matchAll(/<input\b[^>]*type="search"[^>]*>/g)].map(m=>m[0]);
 if(searches8.length!==6)reg32.push('type=search '+searches8.length+'개 (!=6)');
 for(const t of searches8){
   for(const a of ['autocomplete="off"','autocapitalize="off"','spellcheck="false"','enterkeyhint='])
     if(!t.includes(a))reg32.push('search 입력 속성 누락 '+a+': '+((t.match(/id="([^"]+)"/)||[])[1]||'?'));
 }
}catch(e){reg32.push('fix589 검사 오류 '+e.message)}
console.log('회귀추가31(반복 링크 이름·search 속성) 위반',reg32.length,reg32.join(' | '));

// fix590 클로드 16:38 지적: 카드보기 aria-pressed(data-toggle+.on), 더 보기 aria-expanded, 글자변경 버튼(unkToggle)에 pressed/expanded 금지
const reg33=[];
try{
 const raw9=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(!raw9.includes('class="chip" data-toggle aria-pressed="false" onclick="toggleExamCards(this)"'))reg33.push('카드보기 버튼 data-toggle/aria-pressed 초기값 없음');
 if(!raw9.includes("btn.classList.toggle('on',showCards);btn.setAttribute('aria-pressed',showCards?'true':'false')"))reg33.push('toggleExamCards pressed 동기화 없음');
 if(raw9.includes("btn.textContent=showCards?'표로 보기'"))reg33.push('카드보기 글자 변경 잔존 (pressed와 모순)');
 if(!raw9.includes('detail-more-btn" aria-expanded="false" onclick="toggleDetailMore(this)"'))reg33.push('더 보기 aria-expanded 초기값 없음');
 if(!raw9.includes("btn.setAttribute('aria-expanded',open?'true':'false')"))reg33.push('toggleDetailMore expanded 동기화 없음');
 const unk=(raw9.match(/<button[^>]*id="unkToggle"[^>]*>/)||[''])[0];
 if(!unk)reg33.push('unkToggle 버튼 없음');
 else if(/aria-pressed|aria-expanded/.test(unk))reg33.push('unkToggle에 pressed/expanded 있음 (글자 변경과 중복)');
 const dm=(raw9.match(/<button[^>]*detail-more-btn[^>]*>/)||[''])[0];
 if(/aria-pressed/.test(dm))reg33.push('더 보기에 aria-pressed 있음');
}catch(e){reg33.push('fix590 검사 오류 '+e.message)}
console.log('회귀추가32(pressed/expanded 구분) 위반',reg33.length,reg33.join(' | '));


// fix591 클로드 17:38 지적: 새 창 링크 안내 — sr-only 정의, ↗ aria-hidden, aria-label 끝에 '(새 창)', 숨김 텍스트
const reg34=[];
try{
 const raw10=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(!/\.sr-only\{[^}]*clip:rect/.test(raw10))reg34.push('sr-only 클래스 정의 없음');
 const blanks=(raw10.match(/target="\\?_blank\\?"/g)||[]).length;
 if(blanks<40)reg34.push('target=_blank 템플릿 '+blanks+'개 (<40, 검사 대상 축소 의심)');
 for(const need of ["el.getAttribute('target')==='_blank'","data-nw","ar.setAttribute('aria-hidden','true')","lab+' (새 창)'","sr.className='sr-only'","sr.textContent=' (새 창)'"])
   if(!raw10.includes(need))reg34.push('새 창 장식 로직 누락: '+need);
}catch(e){reg34.push('fix591 검사 오류 '+e.message)}
console.log('회귀추가33(새 창 링크 안내) 위반',reg34.length,reg34.join(' | '));

// fix592 클로드 18:38 지적: href="#" 0개, 탭 이동은 실제 해시 링크(return false 없음), 동작은 linklike 버튼 type=button
const reg35=[];
try{
 const raw11=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(/href="#"/.test(raw11))reg35.push('href="#" 잔존');
 for(const h of ['href="#schedule"','href="#bbang"','href="#doc"'])
   if(!raw11.includes(h))reg35.push('해시 탭 링크 없음: '+h);
 if((raw11.match(/href="#schedule"/g)||[]).length<2)reg35.push('#schedule 링크 2개 미만');
 const ll=raw11.match(/<button type="button" class="linklike" onclick="[^"]*">/g)||[];
 if(ll.length!==3)reg35.push('linklike 버튼 '+ll.length+'개 (!=3)');
 if(!/\.linklike\{[^}]*background:none[^}]*border:0[^}]*cursor:pointer/.test(raw11))reg35.push('linklike CSS 없음');
}catch(e){reg35.push('fix592 검사 오류 '+e.message)}
console.log('회귀추가34(href# 제거·해시 링크·linklike 버튼) 위반',reg35.length,reg35.join(' | '));

// fix593 승인 7·12: 일정 데이터 2027-01-02 확정 공고 3건, 검색 표시 분모·기관 카드 해석 명시
const reg36=[];
try{
 const raw12=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 for(const need of ['한국남동발전 ICT 신입','Sh수협은행 IT·정보보호','한국주택금융공사(HF) AI인턴','일정 데이터 2027-01-02','전체 접수 중 ','직렬로 해석 · 과거 공고 이력이 있는 기관이에요. 지금 접수 중이라는 뜻이 아니에요'])
   if(!raw12.includes(need))reg36.push('fix593 문구 누락: '+need);
 if(raw12.includes('일정 데이터 2026-12-22'))reg36.push('구 일정 기준일 2026-12-22 잔존');
}catch(e){reg36.push('fix593 검사 오류 '+e.message)}
console.log('회귀추가35(일정 갱신·검색 표시) 위반',reg36.length,reg36.join(' | '));


// 미확인 해소 4차(후기 조사): review 유형 렌더·분류, checkedNoCut 188곳(미설립 67 포함), 후기 해소 기관이 checkedNoCut에 남지 않음
const reg37=[];
try{
 const raw13=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(!raw13.includes("c.type==='review'"))reg37.push('review 렌더 분기 없음');
 if(!raw13.includes('후기 확인(공고 미공개)'))reg37.push('후기 확인 구분 표기 없음');
 if(!raw13.includes("e.type==='notice'||e.type==='review'"))reg37.push('review docClass 분류 없음');
 const bh=fs.readFileSync(path.join(repo,'tools/build_home.py'),'utf8');
 if(!bh.includes("('notice', 'review')"))reg37.push('build_home review 분류 없음');
 let CUTDATA;eval(fs.readFileSync(path.join(repo,'job/cutdata.js'),'utf8').replace('const CUTDATA=','CUTDATA='));
 if(CUTDATA.checkedNoCut.length!==188)reg37.push('checkedNoCut '+CUTDATA.checkedNoCut.length+'곳 (!=188)');
 const checked=new Set(CUTDATA.checkedNoCut.map(x=>x.org));
 for(const org of ['KB국민은행','신한은행','한국보험개발원','삼성화재','신한투자증권','부산도시공사'])
   if(checked.has(org)||!CUTDATA.entries.some(e=>e.org===org))reg37.push('후기 해소 기관 미반영: '+org);
 if(!CUTDATA.entries.some(e=>e.type==='review'))reg37.push('review 항목 0건');
}catch(e){reg37.push('미확인 4차 검사 오류 '+e.message)}
console.log('회귀추가36(미확인 후기 해소·review 구분) 위반',reg37.length,reg37.join(' | '));


// fix594 Claude 19:38 검토: review 범위 밖 보류 표기, unknown 170 고정
const reg38=[];
try{
 const raw14=fs.readFileSync(path.join(repo,'job/cutdata.js'),'utf8');
 if(!raw14.includes('범위 밖·미노출 보류'))reg38.push('review 보류 표기 없음');
 let CD2;eval(raw14.replace('const CUTDATA=','CD2='));
 const rev=CD2.entries.filter(e=>e.type==='review').map(e=>e.org).sort();
 if(JSON.stringify(rev)!==JSON.stringify(['삼성화재','신한투자증권']))reg38.push('review 기관 변동: '+rev.join(','));
 let HOME2;eval(fs.readFileSync(path.join(repo,'job/allorgs_home.js'),'utf8').replace('const ALLORGS_HOME=','HOME2='));
 for(const o of rev)if(o in HOME2.docClass)reg38.push('review 기관이 354곳에 편입됨: '+o);
 const unk=Object.values(HOME2.docClass).filter(v=>v==='unknown').length;
 if(unk!==170)reg38.push('unknown '+unk+'곳 (!=170, 사유 분리 시 합계 검사로 교체할 것)');
}catch(e){reg38.push('fix594 검사 오류 '+e.message)}
console.log('회귀추가37(review 보류·unknown 고정) 위반',reg38.length,reg38.join(' | '));


// fix595 Claude 20:38 검토: nav+aria-current 유지(tablist 금지), 탭 전환 시 패널 제목 포커스
const reg39=[];
try{
 const raw15=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(/role="tab(list|panel)?"/.test(raw15))reg39.push('role=tab/tablist/tabpanel 도입됨 (nav 유지 결정 위반)');
 if((raw15.match(/aria-current="page"/g)||[]).length!==1)reg39.push('정적 aria-current="page"가 1개가 아님');
 if(!raw15.includes("b.setAttribute('aria-current','page')")||!raw15.includes("b.removeAttribute('aria-current')"))reg39.push('show() aria-current 토글 없음');
 if(!raw15.includes("querySelector('h2')")||!raw15.includes("focus({preventScroll:true})"))reg39.push('패널 제목 포커스 이동 없음');
 if(!raw15.includes("opts.restore||opts.noFocus"))reg39.push('restore·초기 로드 제외 조건 없음');
 if(!raw15.includes("show('home',{noFocus:true})"))reg39.push('초기 로드 noFocus 없음');
}catch(e){reg39.push('fix595 검사 오류 '+e.message)}
console.log('회귀추가38(nav 유지·패널 제목 포커스) 위반',reg39.length,reg39.join(' | '));

// fix597 Claude 21:38 검토: sitemap lastmod는 실제 최종 커밋일과 일치, 미래 날짜 금지, URL 9개
const reg40=[];
try{
 const {execFileSync}=require('child_process');
 const sm=fs.readFileSync(path.join(repo,'sitemap.xml'),'utf8');
 const entries=[...sm.matchAll(/<loc>([^<]+)<\/loc><lastmod>(\d{4}-\d{2}-\d{2})<\/lastmod>/g)].map(m=>({url:m[1],lastmod:m[2]}));
 if(entries.length!==9)reg40.push('sitemap URL '+entries.length+'개 (!=9)');
 const pathOf={'https://choihuiseok.github.io/history-webtoon/':'index.html','https://choihuiseok.github.io/history-webtoon/job/':'job','https://choihuiseok.github.io/history-webtoon/study/':'study','https://choihuiseok.github.io/history-webtoon/study/bigdata-practical/':'study/bigdata-practical','https://choihuiseok.github.io/history-webtoon/study/comhwal-practical/':'study/comhwal-practical','https://choihuiseok.github.io/history-webtoon/study/coding-test/':'study/coding-test','https://choihuiseok.github.io/history-webtoon/calendar/':'calendar','https://choihuiseok.github.io/history-webtoon/cert/':'cert','https://choihuiseok.github.io/history-webtoon/docpass/':'docpass'};
 const today=new Date().toLocaleDateString('en-CA',{timeZone:'Asia/Seoul'});
 for(const e of entries){
  if(e.lastmod>today)reg40.push(e.url+' lastmod 미래 '+e.lastmod);
  const gp=pathOf[e.url];
  if(!gp){reg40.push('sitemap 미등록 URL '+e.url);continue}
  const gd=execFileSync('git',['-C',repo,'log','-1','--format=%cs','--',gp],{encoding:'utf8'}).trim();
  // 작업트리에 미커밋 변경이 있으면 오늘 날짜도 허용 (커밋 전 regress 실행 대비)
  const dirty=execFileSync('git',['-C',repo,'status','--porcelain','--',gp],{encoding:'utf8'}).trim();
  if(e.lastmod!==gd&&!(dirty&&e.lastmod===today))reg40.push(e.url+' lastmod '+e.lastmod+' != git 최종 커밋일 '+gd+' (sitemap.xml 갱신 필요)');
 }
}catch(e){reg40.push('fix597 검사 오류 '+e.message)}
console.log('회귀추가39(sitemap lastmod 실측 일치) 위반',reg40.length,reg40.join(' | '));


// fix598 Claude 22:38 검토: JSON-LD는 WebSite 1개만, 허위 평점·JobPosting·개인정보 금지
const reg41=[];
try{
 const raw16=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const m=[...raw16.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
 if(m.length!==1)reg41.push('JSON-LD '+m.length+'개 (!=1)');
 else{
  const ld=JSON.parse(m[0][1]);
  if(ld['@type']!=='WebSite')reg41.push('JSON-LD @type '+ld['@type']);
  if(ld.url!=='https://choihuiseok.github.io/history-webtoon/job/')reg41.push('JSON-LD url 불일치 '+ld.url);
  for(const bad of ['aggregateRating','review','offers','author','JobPosting'])
   if(bad in ld||m[0][1].includes('"'+bad+'"'))reg41.push('JSON-LD 금지 필드 '+bad);
 }
 if(raw16.includes('"@type":"JobPosting"')||raw16.includes('"@type": "JobPosting"'))reg41.push('JobPosting 구조화 데이터 존재');
}catch(e){reg41.push('fix598 검사 오류 '+e.message)}
console.log('회귀추가40(JSON-LD WebSite·허위정보 금지) 위반',reg41.length,reg41.join(' | '));

// fix599 Claude 23:38 검토: twitter:image·alt는 og와 동일, apple-touch-icon 180x180 불투명 PNG·해시 쿼리
const reg42=[];
try{
 const raw17=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 const og=(raw17.match(/<meta property="og:image" content="([^"]+)">/)||[])[1];
 const tw=(raw17.match(/<meta name="twitter:image" content="([^"]+)">/)||[])[1];
 if(!tw||tw!==og)reg42.push('twitter:image가 og:image와 다름 '+tw);
 const ogAlt=(raw17.match(/<meta property="og:image:alt" content="([^"]+)">/)||[])[1];
 const twAlt=(raw17.match(/<meta name="twitter:image:alt" content="([^"]+)">/)||[])[1];
 if(!twAlt||twAlt!==ogAlt)reg42.push('twitter:image:alt가 og:image:alt와 다름');
 const iconPath=path.join(repo,'job/apple-touch-icon.png');
 if(!fs.existsSync(iconPath))reg42.push('apple-touch-icon.png 없음');
 else{
  const buf=fs.readFileSync(iconPath);
  if(buf.readUInt32BE(16)!==180||buf.readUInt32BE(20)!==180)reg42.push('apple-touch-icon 크기 '+buf.readUInt32BE(16)+'x'+buf.readUInt32BE(20)+' (!=180x180)');
  if(buf[25]!==2)reg42.push('apple-touch-icon color type '+buf[25]+' (2=RGB 불투명 아님, 투명 배경 금지)');
  const crypto=require('crypto');
  const hash=crypto.createHash('sha256').update(buf).digest('hex').slice(0,8);
  if(!raw17.includes('rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v='+hash+'"'))reg42.push('apple-touch-icon link·해시 쿼리 불일치 (기대 ?v='+hash+')');
 }
}catch(e){reg42.push('fix599 검사 오류 '+e.message)}
console.log('회귀추가41(twitter:image·apple-touch-icon) 위반',reg42.length,reg42.join(' | '));

// 2027-01-03 00:38 Claude 검토: 루트 404.html, job 버전·lastmod는 건드리지 않음
const reg43=[];
try{
 const p404=path.join(repo,'404.html');
 if(!fs.existsSync(p404))reg43.push('404.html 없음');
 else{
  const raw18=fs.readFileSync(p404,'utf8');
  if(!raw18.includes('<html lang="ko">'))reg43.push('404 lang=ko 없음');
  if(!raw18.includes('name="robots" content="noindex"'))reg43.push('404 noindex 없음');
  for(const href of ['/history-webtoon/job/','/history-webtoon/study/','/history-webtoon/','https://cafe.naver.com/red9fpwu'])
   if(!raw18.includes('href="'+href+'"'))reg43.push('404 링크 없음 '+href);
  if(/<script|<link[^>]+rel="(?:stylesheet|icon)"|url\(|@import|http-equiv="refresh"/.test(raw18))reg43.push('404 외부 자산·자동 리다이렉트 존재');
  if(fs.readFileSync(path.join(repo,'sitemap.xml'),'utf8').includes('404'))reg43.push('sitemap에 404 포함됨');
 }
 if(process.env.REGRESS_LIVE==='1'){
  const {execFileSync}=require('child_process');
  const out=execFileSync('curl',['-s','-w','\n%{http_code}','https://choihuiseok.github.io/history-webtoon/nonexistent-xyz/'],{encoding:'utf8',timeout:30000});
  if(!out.trimEnd().endsWith('\n404')&&!out.includes('\n404'))reg43.push('라이브 없는 주소 HTTP 404 아님');
  if(!out.includes('페이지를 찾을 수 없어요'))reg43.push('라이브 없는 주소에 커스텀 404 본문 없음');
 }
}catch(e){reg43.push('404 검사 오류 '+e.message)}
console.log('회귀추가42(커스텀 404·noindex·절대경로·라이브는 REGRESS_LIVE=1) 위반',reg43.length,reg43.join(' | '));

// fix600 Claude 01:38 검토: 매니페스트(minimal-ui·id·any/maskable 아이콘 분리), 서비스워커 없음
const reg44=[];
try{
 const raw19=fs.readFileSync(path.join(repo,'job/index.html'),'utf8');
 if(!raw19.includes('<link rel="manifest" href="manifest.webmanifest">'))reg44.push('manifest link 없음');
 const mf=JSON.parse(fs.readFileSync(path.join(repo,'job/manifest.webmanifest'),'utf8'));
 if(mf.display!=='minimal-ui')reg44.push('display '+mf.display+' (standalone 금지: 모바일 실측 0/8)');
 if(!mf.id||!mf.name||!mf.short_name||mf.start_url!=='./'||mf.scope!=='./')reg44.push('manifest id/name/start_url/scope 불량');
 if(mf.theme_color!=='#0b1f4d')reg44.push('theme_color '+mf.theme_color);
 const want=[['icon-192.png',192,'any'],['icon-512.png',512,'any'],['icon-maskable-512.png',512,'maskable']];
 if(!Array.isArray(mf.icons)||mf.icons.length!==3)reg44.push('icons 개수 '+(mf.icons||[]).length);
 for(const [src,size,purpose] of want){
  const ic=(mf.icons||[]).find(i=>i.src===src);
  if(!ic||ic.purpose!==purpose||ic.sizes!==size+'x'+size)reg44.push('icon 항목 불량 '+src);
  const fp=path.join(repo,'job',src);
  if(!fs.existsSync(fp)){reg44.push('icon 파일 없음 '+src);continue}
  const buf=fs.readFileSync(fp);
  if(buf.readUInt32BE(16)!==size||buf.readUInt32BE(20)!==size)reg44.push(src+' 크기 불일치');
  if(buf[25]!==2)reg44.push(src+' color type '+buf[25]+' (불투명 아님)');
 }
}catch(e){reg44.push('fix600 검사 오류 '+e.message)}
console.log('회귀추가43(매니페스트·minimal-ui·아이콘 분리) 위반',reg44.length,reg44.join(' | '));

process.exit(eq(counts72,BASE72)&&eq(counts24,BASE24)&&!viol.length&&!errors&&!mismatch&&!evViol.length&&!regViol.length&&!reg2.length&&!reg3.length&&!reg4.length&&!reg5.length&&!reg6.length&&!reg7.length&&!reg8.length&&!reg9.length&&!reg10.length&&!reg11.length&&!reg12.length&&!reg13.length&&!reg14.length&&!reg15.length&&!reg16.length&&!reg17.length&&!reg18.length&&!reg19.length&&!reg20.length&&!reg21.length&&!reg22.length&&!reg23.length&&!reg24.length&&!reg25.length&&!reg26.length&&!reg27.length&&!reg28.length&&!reg29.length&&!reg30.length&&!reg31.length&&!reg32.length&&!reg33.length&&!reg34.length&&!reg35.length&&!reg36.length&&!reg37.length&&!reg38.length&&!reg39.length&&!reg40.length&&!reg41.length&&!reg42.length&&!reg43.length&&!reg44.length?0:1);
