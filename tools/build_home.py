#!/usr/bin/env python3
"""홈 전용 축약 데이터 job/allorgs_home.js 생성 (fix365, Claude 02:38 검토 7번).
홈 첫 로드가 allorgs.js(741KB)+cutdata.js(87KB)를 바로 받지 않게, 홈 렌더에 필요한
필드만 추린다. 전 공공기관 탭을 열 때만 전체 allorgs.js를 불러온다.
org 필드 유지: 0이름 1공고수 8접수중 10지역 11신호 12자격증 13직렬인원 14빵꾸 15직렬빵꾸.
docClass는 cutdata+DOC 규칙을 빌드 시점에 기관별로 계산해 넣는다(홈에서 cutdata 불필요).
사용: python3 tools/build_home.py  (build_allorgs.py 실행 뒤)"""
import json, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load_const(path, name):
    code = ("const fs=require('fs');eval(fs.readFileSync(process.argv[1],'utf8')"
            ".replace('const %s','globalThis.%s'));"
            "process.stdout.write(JSON.stringify(globalThis.%s))") % (name, name, name)
    r = subprocess.run(['node', '-e', code, os.path.join(REPO, path)],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('load fail ' + path + ': ' + r.stderr[-500:])
    return json.loads(r.stdout)
A = load_const('job/allorgs.js', 'ALLORGS')
C = load_const('job/cutdata.js', 'CUTDATA')
# DOC type은 index.html 인라인 데이터라 여기서 못 읽는다. 금융 21곳 중 서류전형 없음/적부인 곳은
# aoDocClass가 DOC를 먼저 보므로, 홈 축약본에는 cutdata 기준 분류만 넣고 화면 쪽에서 DOC를 우선한다.
def doc_class(name):
    es = [e for e in C['entries'] if e.get('org') == name]
    if any(e.get('type') == 'passfail' for e in es):
        return 'passfail'
    if any(not e.get('type') and e.get('cut') is not None for e in es):
        return 'cut'
    if any(e.get('type') in ('notice', 'review') for e in es):
        return 'cut'
    if es:
        return 'spec'
    return 'unknown'
KEEP = (0, 1, 8, 10, 11, 12, 13, 14, 15)
orgs = []
for o in A['orgs']:
    t = [None] * 16
    for i in KEEP:
        t[i] = o[i]
    # fix503: 직렬 행의 정규 신입 최근 공고 목록(8번째 칸)은 홈 축약본에서 뺀다(용량).
    # 일정 카드에서 필요할 때 전체 allorgs.js를 늦게 불러와 채운다.
    if t[15]:
        t[15] = [row[:7] for row in t[15]]
    orgs.append(t)
payload = {'asof': A['asof'], 'total': A['total'], 'orgCount': A['orgCount'],
           'open': A['open'], 'orgs': orgs, 'certs': A['certs'],
           'ncsTypes': A['ncsTypes'], 'stats': A['stats'],
           'docClass': {o[0]: doc_class(o[0]) for o in A['orgs']}}
out = os.path.join(REPO, 'job', 'allorgs_home.js')
with open(out, 'w', encoding='utf-8') as fh:
    fh.write('// 홈 전용 축약 집계 (tools/build_home.py 생성, 기준일 ' + A['asof'] + '). 전체 데이터는 allorgs.js — 전 공공기관 탭에서만 불러온다.\n')
    fh.write('const ALLORGS_HOME=' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('wrote', out, os.path.getsize(out), 'bytes')
