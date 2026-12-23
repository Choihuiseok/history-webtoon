import json,glob,os,re,datetime
ASOF=os.environ.get('ALIO_ASOF') or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d')
rows=[]
for _d in ('~/workspace/browser_downloads/sess-293769866','~/workspace/browser_downloads/sess-3299396769','~/workspace/alio_extract'):
 for f in glob.glob(os.path.expanduser(_d+'/*.json')):
  try:d=json.load(open(f))
  except:continue
  if isinstance(d,dict) and isinstance(d.get('result'),list):rows+=d['result']
by={r.get('recrutPblntSn'):r for r in rows}
mapped={'한국자산관리공사':'한국자산관리공사','신용보증기금':'신용보증기금','IBK기업은행':'중소기업은행','한국산업은행':'한국산업은행','한국수출입은행':'한국수출입은행','예금보험공사':'예금보험공사','기술보증기금':'기술보증기금','서민금융진흥원':'서민금융진흥원','주택금융공사':'한국주택금융공사','주택도시보증공사':'주택도시보증공사','우체국금융개발원':'(재)우체국금융개발원','한국투자공사':'한국투자공사','신용보증재단중앙회':'신용보증재단중앙회','한국조폐공사':'한국조폐공사'}
def kind(r):
    t=r['recrutPbancTtl'];codes=set(str(r.get('hireTypeLst') or '').split(','))
    # 고용형태 코드 실측: R1010 정규직, R1030 무기계약, R1040 계약직, R1060 청년인턴(체험형), R1070 채용형인턴
    if 'R1060' in codes and 'R1010' not in codes:return '체험형 인턴'
    if '체험형' in t or '청년인턴' in t:return '체험형 인턴'
    if 'R1070' in codes and 'R1010' not in codes:return '채용형 인턴'
    if re.search(r'계약직|기간제|대체|경력|전문직|개방형|준정규|단시간|장애인|보훈|고졸|별정|임원',t):return '그 외'
    if 'R1010' in codes and r.get('recrutSeNm')=='신입':return '정규직 신입'
    if 'R1010' in codes and r.get('recrutSeNm')=='신입+경력':return '정규직 신입+경력'
    if 'R1010' in codes and r.get('recrutSeNm')=='경력':return '정규직 경력'
    if re.search(r'신입|공개채용|정규직|신규채용|일반직|행원',t):return '구분 미확인'
    return '그 외'
def norm(t):
    t=re.sub(r'\(?(정정|재공고|수정|연장)\)?','',t)
    return re.sub(r'\s+','',t)
out={}
for site,alio in mapped.items():
    rs=[r for r in by.values() if r.get('instNm')==alio]
    rs.sort(key=lambda r:(str(r.get('pbancBgngYmd')),r['recrutPblntSn']),reverse=True)
    picked=[];seen=set()
    for r in rs:
        n=norm(r['recrutPbancTtl'])
        if n in seen:continue
        seen.add(n)
        picked.append({'sn':r['recrutPblntSn'],'title':r['recrutPbancTtl'],'kind':kind(r),'begin':r['pbancBgngYmd'],'end':r['pbancEndYmd'],'nope':r.get('recrutNope'),**({'itNote':'IT·정보보호직무 보조 1명 포함 (원문 확인 2026-12-23)'} if r['recrutPblntSn']==308007 else {})})
        if len(picked)>=6:break
    out[site]={'alioName':alio,'recent':picked}
missing=['금융감독원','한국거래소','한국은행','신용회복위원회','한국예탁결제원','금융결제원','한국신용정보원']
js='// 알리오 채용정보 API 추출본(2021~2026)에서 금융공기업 21곳 중 14곳의 최근 공고만 추림. 추출 기준일 '+ASOF+'. 진행 중 여부는 공고 종료일과 오늘 날짜로 브라우저에서 계산한다.\nconst ALIO_ASOF="'+ASOF+'";\nconst ALIO_MISSING='+json.dumps(missing,ensure_ascii=False)+';\nconst ALIO='+json.dumps(out,ensure_ascii=False)+';\n'
open(os.path.expanduser('~/workspace/webtoon-site/job/alio.js'),'w').write(js)
for k,v in out.items():print(k,[(x['kind'],x['begin'],x['end'],x['title'][:30]) for x in v['recent'][:3]])
print('bytes',len(js.encode()))

# --- ALIO_HIST: 정규직(R1010)+신입 포함 공고의 연도·회차별 최초 시작일 (fix82) ---
import re as _re
_excl=_re.compile(r'업무지원직|별정직|전문인력|수시채용|상담직|사무직원|업무직원|보훈|특성화고|고졸|변호사|석·박사|회계사|장애인|자활|경력직원|준정규|체험형|일반직원')
hist={}
for site,alio in mapped.items():
    rs=[r for r in by.values() if r['instNm']==alio and ('R1010' in str(r.get('hireTypeLst') or '').split(',') or 'R1070' in str(r.get('hireTypeLst') or '').split(',')) and str(r.get('recrutSeNm') or '').startswith('신입') and not _excl.search(r['recrutPbancTtl'].replace('고졸전형 채용형인턴','채용형인턴'))]
    per={}
    for r in sorted(rs,key=lambda r:r['pbancBgngYmd']):
        y,m=r['pbancBgngYmd'][:4],int(r['pbancBgngYmd'][4:6])
        kind='정규직' if 'R1010' in str(r.get('hireTypeLst') or '').split(',') else '채용형 인턴'
        key=(kind,y,'상' if m<=6 else '하')
        if key not in per: per[key]={'y':y,'h':key[2],'d':r['pbancBgngYmd'],'sn':r['recrutPblntSn'],'t':r['recrutPbancTtl'].strip(),'kind':kind}
    hist[site]=sorted(per.values(),key=lambda x:x['d'])
checked=['한국자산관리공사','신용보증기금','IBK기업은행','한국조폐공사','주택도시보증공사','한국산업은행']
_ap=os.path.expanduser('~/workspace/webtoon-site/job/alio.js')
_lines=[l for l in open(_ap).read().splitlines(True) if not l.startswith('const ALIO_HIST')]
open(_ap,'w').writelines(_lines)
with open(_ap,'a') as f:
    f.write('const ALIO_HIST='+json.dumps(hist,ensure_ascii=False)+';\n')
    f.write('const ALIO_HIST_CHECKED='+json.dumps(checked,ensure_ascii=False)+';\n')
for k,v in hist.items(): print(k,[(x['y'],x['h'],x['d'][4:]) for x in v])
