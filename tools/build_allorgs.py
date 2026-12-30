#!/usr/bin/env python3
"""알리오 추출 JSON -> job/allorgs.js (전 공공기관 탭 집계).
fix228: 자격증 사전 전수 추출, 가점/서류 신호, 부담 등급(계산값), 직렬 분리 표시.
지원자 수·경쟁률·커트라인은 원자료에 없어 확률은 만들지 않는다. API 키 없음.
사용법: python3 tools/build_allorgs.py [추출 JSON 폴더 ...]"""
import json, glob, os, sys, collections, re, statistics
import datetime
ASOF=os.environ.get("ALIO_ASOF") or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y-%m-%d"); RECENT_FROM="2024"
DEFAULT_DIRS=["~/workspace/browser_downloads/sess-293769866","~/workspace/browser_downloads/sess-3299396769","~/workspace/alio_extract"]
MANUAL_CERTS=[
"정보처리기사","정보처리산업기사","정보처리기능사","정보보안기사","정보보안산업기사","정보통신기사","정보통신산업기사",
"SQLD","SQLP","ADsP","ADP","DAP","DAsP","빅데이터분석기사","CISA","CISSP","CCNA","CCNP","CCIE","AICE",
"리눅스마스터","네트워크관리사","정보관리기술사","컴퓨터시스템응용기술사","정보통신기술사","사무자동화산업기사",
"컴퓨터활용능력1급","컴퓨터활용능력2급","컴퓨터활용능력","워드프로세서","MOS","GTQ","ITQ","TOPCIT","CPPG","ISMS",
"데이터분석전문가","데이터분석준전문가","SQL개발자","SQL전문가","전자계산기조직응용기사","정보기기운용기능사",
"공인회계사","AICPA","KICPA","세무사","보험계리사","CFA","FRM","CDCS","투자자산운용사","금융투자분석사",
"재무위험관리사","신용분석사","여신심사역","외환전문역","펀드투자권유자문인력","증권투자권유자문인력",
"파생상품투자권유자문인력","재경관리사","전산세무","전산회계","전산회계운용사","회계관리","손해사정사",
"변호사","변리사","노무사","감정평가사","법무사","공인중개사","주택관리사","주거복지사","행정사",
"한국사능력검정","KBS한국어능력시험","TOEIC","TOEFL","TEPS","OPIc","OPIC","JPT","HSK","운전면허","자동차운전면허",
"사회복지사1급","사회복지사2급","사회복지사","요양보호사","간호사","간호조무사","의사","치과의사","한의사","약사",
"물리치료사","작업치료사","방사선사","임상병리사","치과위생사","영양사","보건의료정보관리사","임상심리사",
"청소년지도사","청소년상담사","직업상담사","장애인재활상담사","보육교사","유치원교사","교원자격증","평생교육사",
"한국어교원","수어통역사","점역교정사","정신건강전문요원",
"종자기사","종자산업기사","종자기능사","시설원예기사","시설원예산업기사","농화학기술사","토양환경기사","토양환경기술사",
"식물보호기사","식물보호산업기사","유기농업기사","유기농업산업기사","유기농업기능사","축산기사","축산산업기사","축산기능사",
"수산양식기사","수산양식산업기사","수산양식기능사","어로산업기사","해양조사산업기사","해양환경기사","산림기사","산림산업기사","산림기능사",
"임업종묘기사","임업종묘기능사","조경기사","조경산업기사","조경기능사","화훼장식기사","화훼장식기능사","원예기능사",
"토목기사","토목산업기사","토목구조기술사","측량및지형공간정보기사","측량및지형공간정보산업기사","지적기사","지적산업기사",
"건축기사","건축산업기사","건축설비기사","건축설비산업기사","실내건축기사","실내건축산업기사","건설안전기사","건설안전산업기사",
"전기기사","전기산업기사","전기기능사","전기공사기사","전기공사산업기사","전기기능장","일반기계기사","기계설계기사","기계설계산업기사",
"공조냉동기계기사","공조냉동기계산업기사","공조냉동기계기능사","에너지관리기사","에너지관리산업기사","에너지관리기능사",
"가스기사","가스산업기사","가스기능사","소방설비기사","소방설비산업기사","소방안전관리자","산업안전기사","산업안전산업기사",
"대기환경기사","대기환경산업기사","수질환경기사","수질환경산업기사","폐기물처리기사","폐기물처리산업기사","소음진동기사","소음진동산업기사",
"화학분석기사","화공기사","화공산업기사","위험물산업기사","위험물기능사","승강기기사","승강기산업기사","승강기능사",
"용접기사","용접산업기사","용접기능사","자동차정비기사","자동차정비산업기사","자동차정비기능사","철도차량기사","철도차량산업기사",
"항공기사","항공산업기사","항공정비사","선박기관사","항해사","기관사","조리사","조리기능사","제과기능사","제빵기능사",
"미용사","이용사","피부미용사","네일미용사","메이크업미용사","장례지도사","경비지도사","사회조사분석사","환경측정분석사",
"기상기사","기상감정기사","방재기사","재난관리사","수자원개발기술사","상하수도기술사","교통기사","교통산업기사","도시계획기사",
"광산보안기사","광해방지기사","자원관리기술사","금속재료기사","금속재료산업기사","재료조직평가산업기사","섬유기사","섬유산업기사",
"의류기사","인쇄기사","인쇄산업기사","전자출판기능사","사진기능사","영사기능사","무선설비기사","무선설비산업기사","방송통신기사","방송통신산업기사",
"전파전자통신기사","전파전자통신산업기사","정보통신운영기능사","통신기기기능사","통신선로기능사","전자기사","전자산업기사","전자기능사",
"반도체설계기사","반도체설계산업기사","로봇기구개발기사","로봇소프트웨어개발기사","로봇하드웨어개발기사","3D프린터운용기능사",
"PMP"]

# fix348: 사전 확장 — 공고에 아직 안 나온 표준 자격증도 입력·검색할 수 있게 등록(등장 0건으로 표시, 가점 확인 아님)
EXTRA_CERTS=[
"건축사","공인노무사","관세사","보험중개사","손해평가사","가맹거래사","유통관리사","물류관리사","검수사","검량사","도선사","수의사","안경사","위생사","보건교육사","언어재활사","응급구조사","치과기공사","의지보조기기사","정보시스템감리사","개인정보관리사","SW자산관리사","데이터아키텍처전문가","TOEIC Speaking","TOEIC Writing","IELTS","JLPT","G-TELP","FLEX","SNULT","전산세무1급","전산세무2급","전산회계1급","전산회계2급","FAT","TAT","ERP정보관리사","세무회계","기업회계","자산관리사","은행FP","보험심사역","국제금융역","신용위험분석사","원가분석사",
"건축구조기술사","건축시공기술사","건축기계설비기술사","건축전기설비기술사","토목시공기술사","도로및공항기술사","철도기술사","항만및해안기술사","측량및지형공간정보기술사","조경기술사","기계기술사","차량기술사","산업기계설비기술사","금형기술사","용접기술사","전기응용기술사","발송배전기술사","전자응용기술사","화공기술사","금속기술사","재료기술사","섬유기술사","의류기술사","식품기술사","축산기술사","산림기술사","해양기술사","대기관리기술사","수질관리기술사","폐기물처리기술사","소음진동기술사","산업위생관리기술사","소방기술사","가스기술사","비파괴검사기술사","품질관리기술사","공장관리기술사","포장기술사","인쇄기술사","전자계산기기술사","정보통신기술사","토질및기초기술사","건설기계기술사","공조냉동기계기술사","원자력발전기술사","방사선관리기술사","지질및지반기술사","광해방지기술사","교통기술사","도시계획기술사","수자원개발기술사","상하수도기술사","농화학기술사","토양환경기술사","자원관리기술사",
"품질경영기사","산업위생관리기사","인간공학기사","비파괴검사기사","식품기사","식품산업기사","건축사예비시험","건설기계설비기사","건설기계설비산업기사","궤도장비정비기사","자동차정비산업기사","자동차검사기사","항공교통관제사","운항관리사","항공기관기술사","조선기사","조선산업기사","해양공학기사","해양자원개발기사","잠수산업기사","광산보안산업기사","화약류관리기사","화약류관리산업기사","기상예보기술사","일반기계산업기사","기계설계산업기사","컴퓨터응용가공산업기사","정밀측정산업기사","금형산업기사","판금제관산업기사","배관산업기사","냉동공조산업기사","생산자동화산업기사","메카트로닉스산업기사","전기철도기사","전기철도산업기사","철도신호기사","철도신호산업기사","철도운송산업기사","철도차량산업기사","철도토목산업기사","철도전기신호산업기사","전자계산기기사","전자계산기산업기사","전자계산기조직응용산업기사","반도체장비유지보수기능사","전자기기기능사","전자캐드기능사","정보기기운용산업기사","통신설비기능장","무선설비기능사","방송통신기능사","전파전자통신기능사","항공무선통신사","육상무선통신사","제한무선통신사","아마추어무선기사",
"직업상담사1급","직업상담사2급","사회조사분석사1급","사회조사분석사2급","소비자전문상담사1급","소비자전문상담사2급","컨벤션기획사","국제회의기획사","관광통역안내사","국내여행안내사","호텔경영사","호텔관리사","호텔서비스사","조주기능사","한식조리기능사","양식조리기능사","일식조리기능사","중식조리기능사","복어조리기능사","제과기능장","제빵기능장","떡제조기능사","식품가공기능사","수산식품가공기사","수산제조기사","어업생산관리기사","수산양식기술사","어로기술사","해양조사기술사","측량기능사","지적기능사","지도제작기능사","항공사진측량기능사","도화기능사","전산응용토목제도기능사","전산응용건축제도기능사","건축도장기능사","실내건축기능사","조적기능사","미장기능사","타일기능사","방수기능사","철근기능사","콘크리트기능사","비계기능사","건축목공기능사","거푸집기능사","금속재창호기능사","유리시공기능사","플라스틱창호기능사","온수온돌기능사","배관기능사","공조냉동기계기능사","에너지관리기능사","가스기능사","위험물기능사","소방설비기능사","산업안전지도사","산업보건지도사","건설안전지도사","전기안전기술사","기계안전기술사","화공안전기술사","인간공학기술사",
"환경기능사","대기환경기능사","수질환경기능사","폐기물처리기능사","소음진동기능사","자연생태복원기사","자연생태복원산업기사","생물분류기사","환경위해관리기사","온실가스관리기사","온실가스관리산업기사","신재생에너지발전설비기사","신재생에너지발전설비산업기사","태양광발전설비기능사","풍력발전설비기능사","수력발전설비기능사","연료전지발전설비기능사","바이오에너지발전설비기능사","지열발전설비기능사","해양에너지발전설비기능사","폐기물에너지발전설비기능사","수소연료전지발전설비기능사",
"임상병리사","방사선사","물리치료사","작업치료사","치과위생사","영양사","간호사","간호조무사","보건의료정보관리사","임상심리사1급","임상심리사2급","정신건강임상심리사","정신건강간호사","정신건강사회복지사","청소년지도사1급","청소년지도사2급","청소년지도사3급","청소년상담사1급","청소년상담사2급","청소년상담사3급","평생교육사1급","평생교육사2급","평생교육사3급","보육교사1급","보육교사2급","보육교사3급","유치원정교사","초등학교정교사","중등학교정교사","특수학교정교사","사서교사","보건교사","영양교사","전문상담교사","한국어교원1급","한국어교원2급","한국어교원3급","수어통역사","점역교정사","장애인재활상담사","재활상담사","언어재활사1급","언어재활사2급",
"종자기술사","시설원예기술사","식물보호기술사","유기농업기술사","축산기술사","낙농기술사","가금기술사","양돈기술사","한우기술사","사료기술사","동물보건사","동물미용사","반려동물행동지도사","말조련사","장제사","경주마관리사","농기계운전기능사","농기계정비기능사","농업기계기사","농업기계산업기사","원예기능사","화훼장식기능사","조경기능사","산림기능사","임업종묘기능사","목재가공기능사","펄프제지기능사","가구제작기능사","공예기능사","도자기공예기능사","귀금속가공기능사","보석감정사","시계수리기능사","안경조제기능사","광학기능사","사진기능사","영사기능사","인쇄기능사","전자출판기능사","출판기능사","제책기능사",
]

NORMALIZE={"한국공인회계사":"공인회계사","회계사":"공인회계사","한국사능력검정시험":"한국사능력검정",
"한국사능력검정자격증":"한국사능력검정","컴퓨터활용능력자격증":"컴퓨터활용능력","자동차운전면허증":"운전면허",
"운전면허증":"운전면허","정보처리기사자격증":"정보처리기사"}
STOP={"산업기사","기사","기능사","기술사","기술자격","기술자격증","기사자격","기사자격증","자격증","자격","공통자격",
"공통응시자격","공통지원자격","응시자격","지원자격","기본자격","필요자격","세부자격","인정자격","임용자격","수급자격",
"체류자격","조종자격","건강보험자격","정보사무분야자격증","고급자격증","의자격증","상담사","중개사","의료기사","면허",
"전문가","지도사","관리사","분석사","평가사","운용사","설계사","조사원","기능장","자격증소지자","관련자격증","국가자격증",
"민간자격증","전문자격증","기타자격증","해당자격증","보유자격증","취득자격증","직무관련자격증","분야자격증","OA자격증","IT자격증","증·면허","면허증","자격면허"}
SUFFIX=r"(?:산업기사|기능사|기술사|기사|기능장|관리사|상담사|지도사|평가사|분석사|운용사|설계사|중개사|행정사|세무사|회계사|변리사|노무사|법무사|감정사|면허)"
CERT_PAT=re.compile(r"([가-힣][가-힣A-Za-z0-9·\-]{1,17}?"+SUFFIX+r")(?:\s?([123]급))?")
PREFIX_TRIM=["및","또는","등","관련","해당","보유","취득","소지","자격","우대","가점","국가","공인","민간","전문","기타",
"분야","직무","채용","지원","응시","필수","우대사항","소지자","보유자","취득자","이상","이하","전공","학과","졸업","경력",
"공통","개별","일반","특별","사회형평","취업지원","장애인","보훈","저소득","지역인재","청년","고졸","대졸"]
TRACK_KEYWORDS={
"농림어업":["농업","농림","축산","수산","어업","임업","원예","종자","식물","조경"],
"건설":["토목","건축","건설","측량","지적","도시계획","교통"],
"전기.전자":["전기","전자","전력","송배전"],"기계":["기계","설비","자동차","철도차량","항공","선박"],
"환경.에너지.안전":["환경","에너지","안전","소방","가스","위험물","방재"],
"보건.의료":["보건","의료","간호","약사","임상","물리치료","작업치료","방사선","영양"],
"사회복지.종교":["사회복지","복지","상담","청소년","요양","보육"],
"문화.예술.디자인.방송":["문화","예술","디자인","방송","영상","공연","전시"],
"정보통신":["정보통신","전산","IT","정보보안","데이터","소프트웨어","네트워크"],
"경영.회계.사무":["사무","행정","경영","회계","총무","인사","기획"],
"금융.보험":["금융","보험","은행","증권","신용","여신","외환"],
"운전.운송":["운전","운송","물류","배송"],"음식서비스":["조리","음식","제과","제빵","식품"],
"법률.경찰.소방.교도.국방":["법률","법무","경찰","소방","교도","국방","경비"],
"교육.자연.사회과학":["교육","교사","교원","연구","조사"],"연구":["연구","연구원","실험"],
"화학":["화학","화공","분석"],"재료":["재료","금속","용접"],"영업판매":["영업","판매","마케팅"],
"섬유.의복":["섬유","의류","패션"],"인쇄.목재.가구.공예":["인쇄","목재","가구","공예","출판"],
"경비.청소":["경비","청소","시설관리"],"사업관리":["사업관리","사업","프로젝트"]}
def split(v): return [x.strip() for x in str(v or "").split(",") if x.strip()]
def clean_cert(name):
    name=name.strip(" ·-()[]{}<>\"'")
    for junk in ("기술자격법상","의자격증소지자또는","자격증소지자또는","소지자또는","보건직-","보건직","시설분야-","안전분야-","정보보안-","요건-","급-","국내","국제공인"):
        if name.startswith(junk) and len(name)>len(junk)+2: name=name[len(junk):]
    changed=True
    while changed:
        changed=False
        for p in PREFIX_TRIM:
            if name.startswith(p) and len(name)>len(p)+2:
                name=name[len(p):];changed=True
    return NORMALIZE.get(name,name)
def extract_certs(r):
    pref=str(r.get("prefCn") or ""); aply=str(r.get("aplyQlfcCn") or "")
    ncs=split(r.get("ncsCdNmLst")); found={}
    def note(name,seg):
        if "·" in name:  # 복합 표기(한식·양식조리기능사 등)는 종목별로 나눠 센다
            parts=[x for x in name.split("·") if x]
            if len(parts)>1:
                m=re.search(SUFFIX+r"$",parts[-1]); suf=m.group(0) if m else ""
                for part in parts:
                    note(part if re.search(SUFFIX+r"$",part) else part+suf,seg)
                return
        name=clean_cert(name)
        if len(name)<3 or name in STOP: return
        e=found.setdefault(name,{"pct":None,"tracks":set(),"separable":False})
        pcts=[float(x) for x in re.findall(r"(\d+(?:\.\d+)?)\s*%",seg)]
        pcts=[p for p in pcts if 0<p<=30]
        if pcts: e["pct"]=max(e["pct"] or 0,max(pcts))
        for track,kws in TRACK_KEYWORDS.items():
            if any(kw in seg for kw in kws):
                e["tracks"].add(track);e["separable"]=True
        if len(ncs)==1:
            e["tracks"].add(ncs[0]);e["separable"]=True
    for text in (pref,aply):
        for seg in re.split(r"[\n\r]+",text):
            if not seg.strip(): continue
            for m in CERT_PAT.finditer(seg): note(m.group(1)+(m.group(2) or ""),seg)
            for mc in MANUAL_CERTS:
                if mc in seg: note(mc,seg)
    return found
def parse_mult(text):
    if not text: return None
    m=re.search(r"서류[^\n]{0,60}?(\d+(?:\.\d+)?)\s*배수",text)
    if m:
        v=float(m.group(1))
        if 1<=v<=100: return v
    return None  # 서류 배수로 특정 불가하면 만들지 않는다
def burden_score(nope,mult,cert_signal,doc_stage,hire,regions,freq):
    parts={}
    if nope is not None: parts["채용인원"]=-2 if nope>=50 else -1 if nope>=20 else 2 if nope<=3 else 1 if nope<=9 else 0
    if mult is not None: parts["서류배수"]=-2 if mult>=20 else -1 if mult>=10 else 2 if mult<=3 else 1 if mult<=5 else 0
    parts["자격장벽"]=1 if cert_signal else 0
    parts["서류전형"]=1 if doc_stage else 0
    hire=hire or ""
    parts["고용형태"]=-2 if "체험형" in hire else -1 if ("비정규" in hire or "채용형" in hire) else 1 if "정규직" in hire else 0
    regs=set(regions or []); parts["지역"]=1 if regs and regs<={"서울","경기","인천"} else 0
    if freq is not None: parts["공고빈도"]=-1 if freq>=50 else 0
    score=sum(parts.values()); grade=0 if score<=2 else 2 if score>=5 else 1
    return score,grade,parts
def main():
    dirs=sys.argv[1:] or DEFAULT_DIRS; files=[]
    for d in dirs: files+=sorted(glob.glob(os.path.join(os.path.expanduser(d),"*.json")))
    seen,dup={},0
    for f in files:
        with open(f,encoding="utf-8") as fh: data=json.load(fh)
        for r in data.get("result",[]):
            sn=str(r.get("recrutPblntSn"))
            if sn in seen: dup+=1
            else: seen[sn]=r
    rows=list(seen.values())
    years=collections.Counter(str(r.get("pbancBgngYmd"))[:4] for r in rows)
    for r in rows:
        pref=str(r.get("prefCn") or ""); scr=str(r.get("scrnprcdrMthdExpln") or "")
        r["_certs"]=extract_certs(r)
        r["_gajeom"]="가점" in pref or "가산" in pref
        r["_certword"]="자격증" in pref
        r["_certpresent"]=bool(r["_certs"])
        r["_scoreword"]=bool(re.search(r"\d+\s*(점|%)",pref))
        r["_doc"]="서류전형" in scr or "서류심사" in scr or "서류평가" in scr
        r["_mult"]=parse_mult(scr)
        nope=str(r.get("recrutNope") or ""); r["_nope"]=int(nope) if nope.isdigit() else None
    cert_docs=collections.Counter(); cert_orgs=collections.defaultdict(set)
    for r in rows:
        for name in r["_certs"]:
            cert_docs[name]+=1; cert_orgs[name].add(r.get("instNm"))
    _all_names=set(cert_docs)|set(MANUAL_CERTS)|set(EXTRA_CERTS)
    dict_names=sorted(_all_names,key=lambda n:(-cert_docs.get(n,0),n))
    cert_idx={n:i for i,n in enumerate(dict_names)}
    certs_payload=[[n,cert_docs.get(n,0),len(cert_orgs.get(n,()))] for n in dict_names]
    postings_with_cert=sum(1 for r in rows if r["_certs"])
    cert_mentions=sum(len(r["_certs"]) for r in rows)
    separable=sum(1 for r in rows for e in r["_certs"].values() if e["separable"])
    ncs_types=sorted({v for r in rows for v in split(r.get("ncsCdNmLst"))})
    ncs_idx={n:i for i,n in enumerate(ncs_types)}
    ncs_stats=[]
    for t in ncs_types:
        tr=[r for r in rows if t in split(r.get("ncsCdNmLst"))]
        ncs_stats.append([t,len({r.get("instNm") for r in tr}),len(tr),
                          sum(1 for r in tr if r["_gajeom"]),sum(1 for r in tr if r["_certs"])])
    orgs={}
    for r in rows:
        name=r.get("instNm") or "(기관명 없음)"
        o=orgs.setdefault(name,{"name":name,"count":0,"nope":0,"years":collections.Counter(),
            "regions":collections.Counter(),"ncs":collections.Counter(),"hire":set(),"se":set(),"rows":[]})
        o["count"]+=1
        if r["_nope"]: o["nope"]+=r["_nope"]
        o["years"][str(r.get("pbancBgngYmd"))[:4]]+=1
        for v in split(r.get("workRgnNmLst")): o["regions"][v]+=1
        for v in split(r.get("ncsCdNmLst")): o["ncs"][v]+=1
        o["hire"].update(split(r.get("hireTypeNmLst"))); o["se"].update(split(r.get("recrutSeNm")))
        o["rows"].append(r)
    def posting(r,freq):
        score,grade,_=burden_score(r["_nope"],r["_mult"],bool(r["_certs"]) or r["_certword"],r["_doc"],
                                   r.get("hireTypeNmLst"),split(r.get("workRgnNmLst")),freq)
        flags=(1 if r["_gajeom"] else 0)|(2 if r["_certword"] else 0)|(4 if r["_scoreword"] else 0)|(8 if r["_doc"] else 0)
        certs=sorted([[cert_idx[n],e["pct"]] for n,e in r["_certs"].items() if n in cert_idx],key=lambda x:x[0])[:20]
        return [int(r["recrutPblntSn"]),r.get("recrutPbancTtl") or "",str(r.get("pbancBgngYmd") or ""),
                str(r.get("pbancEndYmd") or ""),r["_nope"] or 0,r.get("workRgnNmLst") or "",
                r.get("hireTypeNmLst") or "",r.get("recrutSeNm") or "",r.get("ncsCdNmLst") or "",
                grade,score,flags,r["_mult"],certs]
    today=ASOF.replace("-",""); org_list=[]; open_list=[]; grade_dist=collections.Counter()
    for o in orgs.values():
        recent_rows=[r for r in o["rows"] if str(r.get("pbancBgngYmd"))[:4]>=RECENT_FROM] or o["rows"]
        n_recent=len(recent_rows)
        def rate(key): return round(100*sum(1 for r in recent_rows if r[key])/n_recent) if n_recent else 0
        mults=[r["_mult"] for r in recent_rows if r["_mult"]]
        rep_mult=round(statistics.median(mults),1) if mults else None
        nopes=[r["_nope"] for r in recent_rows if r["_nope"]]
        avg_nope=round(statistics.median(nopes)) if nopes else None
        freq=round(o["count"]/6,1); cert_rate=rate("_certpresent")
        score,grade,parts=burden_score(avg_nope,rep_mult,cert_rate>=30,rate("_doc")>=50,
            "정규직" if "정규직" in o["hire"] else "",[k for k,_ in o["regions"].most_common(3)],freq)
        grade_dist[grade]+=1
        cert_agg={}
        for r in recent_rows:
            for name,e in r["_certs"].items():
                if name not in cert_idx: continue
                a=cert_agg.setdefault(name,{"n":0,"pct":None,"sep":0,"tracks":set(),"trackN":collections.Counter()})
                a["n"]+=1
                if e["pct"]: a["pct"]=max(a["pct"] or 0,e["pct"])
                if e["separable"]:
                    a["sep"]=1; a["tracks"].update(t for t in e["tracks"] if t in ncs_idx); a["trackN"].update(t for t in e["tracks"] if t in ncs_idx)
        cert_entries=sorted([[cert_idx[n],a["n"],a["pct"],a["sep"],
                              sorted(ncs_idx[t] for t in a["tracks"])[:4],
                              sorted([[ncs_idx[k],v] for k,v in a["trackN"].items()],key=lambda x:-x[1])[:6]] for n,a in cert_agg.items()],
                            key=lambda x:-x[1])[:60]
        signals=[rate("_gajeom"),cert_rate,rate("_scoreword"),rate("_doc"),rep_mult,grade,score,n_recent]
        recent=sorted(o["rows"],key=lambda r:(str(r.get("pbancBgngYmd")),str(r.get("recrutPblntSn"))),reverse=True)[:3]
        open_rows=[r for r in o["rows"] if str(r.get("pbancBgngYmd"))<=today<=str(r.get("pbancEndYmd"))]
        for r in open_rows: open_list.append([o["name"]]+posting(r,freq))
        org_list.append([o["name"],o["count"],o["nope"],[o["years"].get(str(y),0) for y in range(2021,2027)],
            [k for k,_ in o["regions"].most_common(3)],[k for k,_ in o["ncs"].most_common(3)],
            sorted(o["hire"]),sorted(o["se"]),len(open_rows),[posting(r,freq) for r in recent],
            sorted(o["regions"].keys()),signals,cert_entries,
            [[ncs_idx[k],v] for k,v in o["ncs"].most_common()]])
    org_list.sort(key=lambda x:(-x[8],-x[1],x[0])); open_list.sort(key=lambda x:(x[4],x[0]))
    # ===== 빵꾸 방향성 모델 (기관 단위 + 기관×직렬) + 2026 백테스트 =====
    # 특징: 채용인원 추세, 공고 빈도, 월 계절성 집중, 서류배수, 자격장벽, 일정 겹침(월 집중도), 비수도권, 인턴 비중
    month_all=collections.Counter(str(r.get("pbancBgngYmd"))[4:6] for r in rows)
    total_months=sum(month_all.values()) or 1
    RELOC={"한국은행":"세종(시기·범위 협의)","예금보험공사":"세종","서민금융진흥원":"세종","신용회복위원회":"세종",
           "농협중앙회":"전북","한국투자공사":"전북","수협중앙회":"전남광주","새마을금고중앙회":"대구",
           "우체국금융개발원":"경북","서울보증보험":"부산","한국벤처투자":"대전",
           "한국산업은행":"서울 잔류","한국수출입은행":"서울 잔류","IBK기업은행":"서울 잔류",
           "금융감독원":"서울 잔류","한국무역보험공사":"서울 잔류"}
    def bbang_features(rs, train_end):
        tr=[r for r in rs if str(r.get("pbancBgngYmd"))[:4]<=train_end]
        if len(tr)<3: return None
        yrs=sorted({str(r.get("pbancBgngYmd"))[:4] for r in tr})
        mid=yrs[len(yrs)//2] if len(yrs)>1 else yrs[0]
        early=[r for r in tr if str(r.get("pbancBgngYmd"))[:4]<mid] or tr
        late=[r for r in tr if str(r.get("pbancBgngYmd"))[:4]>=mid] or tr
        def nope_per_year(x):
            ys=max(1,len({str(r.get("pbancBgngYmd"))[:4] for r in x}))
            return sum(r["_nope"] or 0 for r in x)/ys
        trend=(nope_per_year(late)+1)/(nope_per_year(early)+1)
        months=collections.Counter(str(r.get("pbancBgngYmd"))[4:6] for r in tr)
        top_month,top_n=months.most_common(1)[0]
        season=top_n/len(tr)
        overlap=month_all[top_month]/total_months
        mults=[r["_mult"] for r in tr if r["_mult"]]
        mult=statistics.median(mults) if mults else None
        cert_bar=sum(1 for r in tr if r["_certpresent"])/len(tr)
        intern=sum(1 for r in tr if "인턴" in str(r.get("hireTypeNmLst") or ""))/len(tr)
        noncap=sum(1 for r in tr if not (set(split(r.get("workRgnNmLst")))<= {"서울","경기","인천"}))/len(tr)
        freq=len(tr)/max(1,len(yrs))
        parts={}
        parts["인원추세"]=2 if trend>=1.5 else 1 if trend>=1.15 else -2 if trend<=0.6 else -1 if trend<=0.85 else 0
        parts["공고빈도"]=2 if freq>=50 else 1 if freq>=20 else -1 if freq<3 else 0
        parts["서류배수"]=(2 if mult>=20 else 1 if mult>=10 else -1 if mult<=3 else 0) if mult else 0
        parts["자격장벽"]=-1 if cert_bar>=0.6 else 1 if cert_bar<=0.2 else 0
        parts["일정겹침"]=-1 if overlap>=0.13 else 1 if overlap<=0.06 else 0
        parts["비수도권"]=1 if noncap>=0.7 else 0
        parts["인턴비중"]=1 if intern>=0.3 else 0
        parts["계절성"]=1 if season>=0.35 else 0
        score=sum(parts.values())
        direction=1 if trend>=1.15 else -1 if trend<=0.85 else 0
        return {"score":score,"parts":parts,"topMonth":int(top_month),"trend":round(trend,2),
                "direction":direction,"freq":round(freq,1),"n":len(tr)}
    # 백테스트: 2021~2025 특징 -> 2026 실제 기회(채용인원 합계 상위 1/3) 적중
    bt=[]
    for o in orgs.values():
        f=bbang_features(o["rows"],"2025")
        if not f: continue
        actual_nope=sum(r["_nope"] or 0 for r in o["rows"] if str(r.get("pbancBgngYmd"))[:4]=="2026")
        actual_n=sum(1 for r in o["rows"] if str(r.get("pbancBgngYmd"))[:4]=="2026")
        bt.append((o["name"],f["score"],actual_nope,actual_n))
    bt_sorted=sorted(bt,key=lambda x:-x[2])
    cutoff=bt_sorted[len(bt_sorted)//3][2] if bt_sorted else 0
    for i,(name,score,an,ac) in enumerate(bt):
        pass
    pos=[x for x in bt if x[2]>=cutoff and x[2]>0]; neg=[x for x in bt if not (x[2]>=cutoff and x[2]>0)]
    # AUC (순위 기반)
    wins=0; ties=0
    neg_scores=sorted(x[1] for x in neg)
    import bisect
    for x in pos:
        lo=bisect.bisect_left(neg_scores,x[1]); hi=bisect.bisect_right(neg_scores,x[1])
        wins+=lo; ties+=hi-lo
    auc=round((wins+0.5*ties)/(len(pos)*len(neg)),3) if pos and neg else None
    top50=sorted(bt,key=lambda x:-x[1])[:50]
    prec50=round(sum(1 for x in top50 if x[2]>=cutoff and x[2]>0)/max(1,len(top50)),3)
    base_rate=round(len(pos)/max(1,len(bt)),3)
    backtest={"trainYears":"2021-2025","testYear":"2026","orgs":len(bt),"auc":auc,
              "precisionAt50":prec50,"baseRate":base_rate,"cutoffNope":cutoff}
    # 기관별 2027 방향 점수 + 기관×직렬
    bbang_by_org={}
    for o in orgs.values():
        f=bbang_features(o["rows"],"2026")
        if f:
            f["reloc"]=RELOC.get(o["name"],"")
            bbang_by_org[o["name"]]=f
    for org in org_list:
        f=bbang_by_org.get(org[0])
        org.append([f["score"],f["topMonth"],f["direction"],f["trend"],f["reloc"],
                    [f["parts"][k] for k in ["인원추세","공고빈도","서류배수","자격장벽","일정겹침","비수도권","인턴비중","계절성"]]]
                   if f else None)
        # 기관×직렬 (공고 5건 이상 직렬만, 최대 6개)
        track_rows=[]
        o=orgs[org[0]]
        for t,cnt in o["ncs"].most_common(6):
            if cnt<5: continue
            rs=[r for r in o["rows"] if t in split(r.get("ncsCdNmLst"))]
            tf=bbang_features(rs,"2026")
            if tf:
                # fix502: 정규 신입만 따로 센 이력 (topMonth는 체험형·경력 포함 전체 이력 최빈 월이라
                # '직렬 기준 다음 공고 예상'으로 쓰면 기관 전체 예상과 모순된다)
                rn=[r for r in rs if "정규직" in split(r.get("hireTypeNmLst"))
                    and str(r.get("recrutSeNm") or "") in ("신입","신입+경력")]
                rn_months=sorted({int(str(r.get("pbancBgngYmd"))[4:6]) for r in rn
                                  if str(r.get("pbancBgngYmd"))[4:6].isdigit()})
                # fix503: 정규 신입 이력 건수를 사용자가 직접 대조할 수 있게 최근 6건
                # (공고 시작일·공고명·잡알리오 번호)을 함께 싣는다. 홈 축약본에서는 뺀다.
                rn_detail=[[str(r.get("pbancBgngYmd") or ""),r.get("recrutPbancTtl") or "",
                            int(r["recrutPblntSn"])]
                           for r in sorted(rn,key=lambda r:str(r.get("pbancBgngYmd")),reverse=True)[:6]]
                track_rows.append([ncs_idx[t],tf["score"],tf["topMonth"],tf["direction"],cnt,
                                   len(rn),rn_months,rn_detail])
        org.append(track_rows)
        # 최근 정규·신입 공고 1건 (전체 이력 기준, fix346)
        new_rows=[r for r in o["rows"] if ("정규직" in str(r.get("hireTypeNmLst") or "")
                  or "채용형" in str(r.get("hireTypeNmLst") or ""))
                  and str(r.get("recrutSeNm") or "") in ("신입","신입+경력")
                  and not re.search(r"기간제|대체인력|단기계약|계약직|체험형|휴직|위촉|보훈|장애|제한경쟁|고졸",str(r.get("recrutPbancTtl") or ""))]
        if new_rows:
            # 같은 해: 신입 우선, 그다음 인원 많은 공고 (fix349)
            nr=max(new_rows,key=lambda r:(str(r.get("pbancBgngYmd"))[:4],
                   1 if str(r.get("recrutSeNm"))=="신입" else 0,
                   r["_nope"] or 0,str(r.get("pbancBgngYmd"))))
            org.append([str(nr.get("pbancBgngYmd") or ""),nr.get("recrutPbancTtl") or "",nr.get("recrutSeNm") or ""])
        else:
            org.append(None)
        # 정규직 신입 직렬별 공고 수 (fix383: 직렬 필터 좁히기용)
        regnew=collections.Counter()
        for r in o["rows"]:
            if "정규직" in split(r.get("hireTypeNmLst")) and str(r.get("recrutSeNm") or "") in ("신입","신입+경력"):
                for v in split(r.get("ncsCdNmLst")): regnew[v]+=1
        org.append([[ncs_idx[k],v] for k,v in regnew.most_common() if k in ncs_idx])
    regions=collections.Counter()
    for r in rows:
        for v in split(r.get("workRgnNmLst")): regions[v]+=1
    payload={"asof":ASOF,"total":len(rows),"orgCount":len(org_list),
        "years":{y:years[y] for y in sorted(years)},"regions":[k for k,_ in regions.most_common()],
        "hireTypes":["정규직","무기계약직","비정규직","청년인턴(채용형)","청년인턴(체험형)"],
        "seTypes":["신입","신입+경력","경력","외국인 전형"],"open":open_list,"orgs":org_list,
        "certs":certs_payload,"ncsTypes":ncs_types,"ncsStats":ncs_stats,
        "stats":{"certDict":len(dict_names),"certDictWithPostings":sum(1 for n in dict_names if cert_docs.get(n,0)>0),"certDictZero":sum(1 for n in dict_names if cert_docs.get(n,0)==0),"postingsWithCert":postings_with_cert,
            "certMentions":cert_mentions,"separableMentions":separable,
            "gajeomPostings":sum(1 for r in rows if r["_gajeom"]),
            "certwordPostings":sum(1 for r in rows if r["_certword"]),
            "certPresentPostings":sum(1 for r in rows if r["_certpresent"]),
            "scorewordPostings":sum(1 for r in rows if r["_scoreword"]),
            "docPostings":sum(1 for r in rows if r["_doc"]),
            "multPostings":sum(1 for r in rows if r["_mult"]),
            "gradeDist":[grade_dist[0],grade_dist[1],grade_dist[2]],
            "orgsWithGajeom":sum(1 for o in org_list if o[11][0]>0),
            "orgsWithCert":sum(1 for o in org_list if o[12]),"recentFrom":RECENT_FROM},
        "backtest":backtest}
    out=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"job","allorgs.js")
    with open(out,"w",encoding="utf-8") as fh:
        fh.write("// 전 공공기관 집계: 알리오 채용정보 API 추출본(2021~2026) 중복 제거 후 기관별 집계 + 기준일 접수 중 공고.\n")
        fh.write("// 생성: tools/build_allorgs.py · 기준일 "+ASOF+" · 가점/자격증 신호는 우대 문구 텍스트 파싱(계산값), 경쟁률·확률은 원자료에 없어 포함하지 않는다.\n")
        fh.write("const ALLORGS="+json.dumps(payload,ensure_ascii=False,separators=(",",":"))+";\n")
    print(f"files={len(files)} unique={len(rows)} dup_removed={dup} orgs={len(org_list)} open={len(open_list)}")
    print("years=",dict(sorted(years.items())))
    print("stats=",json.dumps(payload["stats"],ensure_ascii=False))
    print("top certs=",certs_payload[:15]); print("ncsStats=",ncs_stats)
    print("wrote",out,os.path.getsize(out),"bytes")
if __name__=="__main__": main()
