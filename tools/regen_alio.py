#!/usr/bin/env python3
"""알리오 데이터 재생성: 추출 JSON(기존 2개 폴더 + ~/workspace/alio_extract) -> job/allorgs.js + job/alio.js,
문법 검사, version.json fix 번호 증가, 커밋·푸시, 라이브 반영 확인.
API 키는 이 스크립트에 없다. 새 공고 추출은 cron 에이전트가 브라우저(저장된 알리오 로그인)로
opendata.alio.go.kr 채용 API를 호출해 ~/workspace/alio_extract/*.json 에 저장한 뒤 이 스크립트를 실행한다.
사용법: python3 tools/regen_alio.py [--no-push]"""
import json, os, re, subprocess, sys, time, urllib.request, datetime
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def run(cmd, **kw):
    print('+', ' '.join(cmd)); r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, **kw)
    print((r.stdout or '')[-2000:]); 
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(f'실패: {cmd} rc={r.returncode}')
    return r.stdout
os.makedirs(os.path.expanduser('~/workspace/alio_extract'), exist_ok=True)
run([sys.executable, 'tools/build_allorgs.py'])
run([sys.executable, 'tools/build_alio.py'])
run([sys.executable, 'tools/build_home.py'])
run([sys.executable, 'tools/build_home.py'])
for f in ('job/allorgs.js', 'job/alio.js', 'job/allorgs_home.js'):
    run(['node', '--check', f])
# 데이터 요약
head = open(os.path.join(REPO, 'job/allorgs.js'), encoding='utf-8').read(400)
print(head[:300])
if '--no-push' in sys.argv:
    print('no-push 모드 종료'); raise SystemExit(0)
# 변경 없으면 커밋 생략 (기준일만 같고 내용 동일할 때)
diff = subprocess.run(['git', 'diff', '--name-only', '--', 'job/allorgs.js', 'job/alio.js'],
                      cwd=REPO, capture_output=True, text=True).stdout.strip()
# version bump
vp = os.path.join(REPO, 'version.json'); v = json.load(open(vp))
m = re.match(r'(\d{4}-\d{2}-\d{2})-fix(\d+)', v.get('job', ''))
today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d')
n = int(m.group(2)) + 1 if m else 1
v['job'] = f'{today}-fix{n}'
open(vp, 'w').write(json.dumps(v, ensure_ascii=False) + '\n')
_ip = os.path.join(REPO, 'job/index.html'); _html = open(_ip, encoding='utf-8').read()
_html = re.sub(r"PAGE_VERSION='[^']+'", "PAGE_VERSION='" + v['job'] + "'", _html)
_html = re.sub(r'id="footVer">[^<]+', 'id="footVer">' + v['job'], _html)
_html = re.sub(r"ASSET_V='[^']+'", "ASSET_V='" + v['job'] + "'", _html)
# fix580: 데이터 파일 쿼리는 내용 해시(sha256 앞 8자). 재생성한 파일만 해시를 갱신해
# 바뀐 파일은 새로 받고, 안 바뀐 파일은 캐시를 그대로 쓴다 (regress96 회귀추가24가 강제).
import hashlib as _hl
for _f in ('alio.js', 'allorgs.js', 'allorgs_home.js'):
    _h = _hl.sha256(open(os.path.join(REPO, 'job', _f), 'rb').read()).hexdigest()[:8]
    _html = re.sub(re.escape(_f) + r"\?v=[A-Za-z0-9_-]+", _f + '?v=' + _h, _html)
open(_ip, 'w', encoding='utf-8').write(_html)
print('version ->', v['job'], 'data diff:', diff or '(없음)')
run(['git', 'add', 'job/allorgs.js', 'job/alio.js', 'job/allorgs_home.js', 'version.json',
     'job/index.html', 'tools/build_allorgs.py', 'tools/build_alio.py', 'tools/build_home.py', 'tools/regen_alio.py'])
st = subprocess.run(['git', 'diff', '--cached', '--name-only'], cwd=REPO, capture_output=True, text=True).stdout.strip()
if not st:
    print('커밋할 변경 없음'); raise SystemExit(0)
run(['git', 'commit', '-m', f'job fix{n}: 알리오 자동 재생성 (기준일 {today}, allorgs+alio 재빌드)'])
run(['git', 'push'])
# 라이브 확인 (최대 ~3분)
url = 'https://choihuiseok.github.io/history-webtoon/version.json'
for i in range(18):
    try:
        with urllib.request.urlopen(url + f'?t={int(time.time())}', timeout=15) as r:
            live = json.load(r)
        print('live', live)
        lm = re.search(r'fix(\d+)', live.get('job', ''))
        if lm and int(lm.group(1)) >= n:
            print('라이브 반영 확인:', live['job'], '(내 fix', n, '포함)'); break
    except Exception as e:
        print('live check err', e)
    time.sleep(10)
else:
    print('라이브 전파 미확인 (푸시는 완료, GitHub Pages 지연 가능)'); raise SystemExit(2)
