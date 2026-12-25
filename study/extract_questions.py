#!/usr/bin/env python3
"""ADsP 원고(MD)와 SQLD 단원 PDF에서 자체 제작 문항을 추출해 data-src/*.json 생성.
사용: python3 extract_questions.py [adsp원고디렉터리] [sqld PDF디렉터리]
기본 경로는 로컬 제작 폴더이며, 추출 결과 JSON이 저장소에 커밋되므로
사이트 빌드(build_data.py)는 이 스크립트 없이도 동작한다."""
import re, glob, json, os, subprocess, sys
from pathlib import Path
CIRC = '①②③④'
ROOT = Path(__file__).parent
ADSP_DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/workspace/goals/ai/hidden_files/adsp_400p_20261223')
SQLD_DIR = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser('~/workspace/goals/ai/hidden_files/sqld_bundle_20261223')

def parse_adsp():
    units = []
    for f in sorted(glob.glob(os.path.join(ADSP_DIR, 'ADsP_U*_Merged_Student_Manuscript_20261224_KO.md'))):
        lines = Path(f).read_text(encoding='utf-8').splitlines()
        title = re.sub(r'^#\s*', '', lines[0]).strip()
        secs, cur = [], None
        for line in lines:
            m = re.match(r'^(#{2,4})\s+(.*)$', line)
            if m:
                cur = {'head': m.group(2).strip(), 'lines': []}; secs.append(cur)
            elif cur is not None:
                cur['lines'].append(line)
        qs = {}
        for s in secs:
            m = re.match(r'(U\d\d-Q\d\d)(?:\s*·|\s*\[|$)', s['head'])
            if m and '해설' not in s['head']:
                lm = re.search(r'난이도\s*([하중상])|\[([하중상])\]', s['head'])
                body = '\n'.join(s['lines']).strip()
                parts = re.split(r'(?m)^\s*-?\s*([①②③④])\s*', body)
                opts = []
                if len(parts) >= 9:
                    for i in range(1, 9, 2):
                        txt = re.split(r'\n\s*\*\*풀이 공간|\n\s*검토 전 답', parts[i+1])[0]
                        opts.append(re.sub(r'\s+', ' ', txt).strip())
                qs[m.group(1)] = {'id': 'adsp-' + m.group(1).lower(), 'unit': title,
                                  'level': (lm.group(1) or lm.group(2)) if lm else '중',
                                  'q': parts[0].strip(), 'options': opts}
            m2 = re.match(r'(U\d\d-Q\d\d)\s*기본\s*해설', s['head'])
            if m2 and m2.group(1) in qs:
                body = '\n'.join(s['lines']).strip()
                am = re.search(r'정답[:\s]*\*?\*?\s*([①②③④])', body)
                if am:
                    qs[m2.group(1)]['answer'] = CIRC.index(am.group(1))
                    qs[m2.group(1)]['explain'] = re.sub(r'\n{3,}', '\n\n', body)
        units.append({'unit': title, 'questions': list(qs.values())})
    return units

def parse_sqld():
    units = []
    for f in sorted(glob.glob(os.path.join(SQLD_DIR, '1*.pdf'))):
        if '합본' in f:
            continue
        txt = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout
        name = os.path.basename(f)[:-4]
        unit = name[4:].replace('_', ' ')
        ctx = ''
        cm = re.search(r'공통 예시 데이터(.*?)(?:자체제작 학습자료|\f)', txt, re.S)
        if cm:
            ctx = re.sub(r'\n{3,}', '\n\n', cm.group(1)).strip()
            ctx = '\n'.join(l.rstrip() for l in ctx.splitlines())
        qpat = re.compile(r'^\s*(Q\d\d) · 독립연습 · 난이도 ([하중상]) · (.+)$', re.M)
        epat = re.compile(r'^\s*(Q\d\d) 해설 · 정답 ([①②③④])\s*$', re.M)
        matches, ematches = list(qpat.finditer(txt)), list(epat.finditer(txt))
        explains = {}
        for i, m in enumerate(ematches):
            end = ematches[i+1].start() if i+1 < len(ematches) else len(txt)
            body = re.split(r'자체제작 학습자료|아래 문서는', txt[m.end():end])[0]
            body = re.sub(r'[ \t]+', ' ', re.sub(r'\n\s*\n+', '\n', body)).strip()
            explains[m.group(1)] = (CIRC.index(m.group(2)), body)
        qs = []
        for i, m in enumerate(matches):
            end = matches[i+1].start() if i+1 < len(matches) else ematches[0].start()
            body = re.split(r'내 판단과 근거', txt[m.end():end])[0]
            body = re.sub(r'자체제작 학습자료.*?\n|SQLD · 단원완결.*?\n', '', body).replace('\f', '\n')
            parts = re.split(r'(?m)^\s*([①②③④])\s*', body)
            if len(parts) < 9 or m.group(1) not in explains:
                continue
            ans, exp = explains[m.group(1)]
            qs.append({'id': f"sqld-{name[:3]}-{m.group(1).lower()}", 'unit': unit, 'level': m.group(2),
                       'q': re.sub(r'\n{3,}', '\n\n', parts[0]).strip(),
                       'options': [re.sub(r'\s+', ' ', parts[j+1]).strip() for j in range(1, 9, 2)],
                       'answer': ans, 'explain': exp})
        units.append({'unit': unit, 'context': ctx, 'questions': qs})
    return units

if __name__ == '__main__':
    adsp, sqld = parse_adsp(), parse_sqld()
    (ROOT / 'data-src' / 'adsp.json').write_text(json.dumps(adsp, ensure_ascii=False, indent=1), encoding='utf-8')
    (ROOT / 'data-src' / 'sqld.json').write_text(json.dumps(sqld, ensure_ascii=False, indent=1), encoding='utf-8')
    print('ADsP', sum(len(u['questions']) for u in adsp), '문항 /', len(adsp), '단원')
    print('SQLD', sum(len(u['questions']) for u in sqld), '문항 /', len(sqld), '단원')
