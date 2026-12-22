#!/usr/bin/env python3
"""study/data.js 빌드: 기존 05번 40문항 + data-src/subjectN.json 병합, 검증 리포트 출력."""
import json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "data-src"
EXISTING_MD = Path.home() / "workspace/goals/ai/hidden_files/products/05_정보처리기사_필기_자체제작_40문항.md"

SUBJECTS = [
    ("소프트웨어 설계", ["요구사항 확인", "화면 설계", "애플리케이션 설계", "인터페이스 설계"]),
    ("소프트웨어 개발", ["데이터 입출력 구현", "통합 구현", "제품 소프트웨어 패키징", "애플리케이션 테스트 관리", "인터페이스 구현"]),
    ("데이터베이스 구축", ["SQL 응용", "SQL 활용", "데이터베이스 프로그래밍"]),
    ("프로그래밍 언어 활용", ["서버 프로그램 구현", "프로그래밍 언어 활용", "응용 SW 기초 기술 활용"]),
    ("정보시스템 구축관리", ["소프트웨어 개발 방법론 활용", "IT 프로젝트 정보시스템 구축관리", "소프트웨어 개발 보안 구축", "시스템 보안 구축"]),
]

UNIT_MAP = {
    1:"요구사항 확인",2:"요구사항 확인",3:"애플리케이션 설계",4:"애플리케이션 설계",5:"요구사항 확인",6:"애플리케이션 설계",7:"화면 설계",8:"요구사항 확인",
    9:"데이터 입출력 구현",10:"데이터 입출력 구현",11:"애플리케이션 테스트 관리",12:"제품 소프트웨어 패키징",13:"데이터 입출력 구현",14:"통합 구현",15:"데이터 입출력 구현",16:"애플리케이션 테스트 관리",
    17:"SQL 응용",18:"SQL 응용",19:"SQL 활용",20:"데이터베이스 프로그래밍",21:"SQL 응용",22:"SQL 활용",23:"SQL 활용",24:"SQL 응용",
    25:"프로그래밍 언어 활용",26:"프로그래밍 언어 활용",27:"응용 SW 기초 기술 활용",28:"응용 SW 기초 기술 활용",29:"프로그래밍 언어 활용",30:"프로그래밍 언어 활용",31:"응용 SW 기초 기술 활용",32:"프로그래밍 언어 활용",
    33:"IT 프로젝트 정보시스템 구축관리",34:"소프트웨어 개발 보안 구축",35:"소프트웨어 개발 보안 구축",36:"IT 프로젝트 정보시스템 구축관리",37:"시스템 보안 구축",38:"IT 프로젝트 정보시스템 구축관리",39:"소프트웨어 개발 방법론 활용",40:"IT 프로젝트 정보시스템 구축관리",
}

def parse_existing():
    text = EXISTING_MD.read_text(encoding="utf-8")
    blocks = re.split(r"\n### (\d+)\. ", text)[1:]
    out = {i: [] for i in range(1, 6)}
    for i in range(0, len(blocks), 2):
        num = int(blocks[i]); body = blocks[i+1]
        lines = [l.strip() for l in body.strip().splitlines() if l.strip()]
        q = lines[0]
        opts = []
        for mark in "①②③④":
            m = [l for l in lines if l.startswith(mark)]
            opts.append(m[0][1:].strip() if m else "")
        ans_m = re.search(r"\*\*정답: ([①②③④])\*\*", body)
        exp_m = re.search(r"해설: (.+)", body)
        if not (ans_m and all(opts)):
            print(f"기존 {num}번 파싱 실패", file=sys.stderr); continue
        subj = (num - 1) // 8 + 1
        # 기존 문항 정답이 ②에 몰려 있어 보기 순서를 회전해 정답 위치를 분산한다(내용 불변)
        ans = "①②③④".index(ans_m.group(1))
        target = (num - 1) % 4
        shift = (target - ans) % 4
        opts = opts[-shift:] + opts[:-shift] if shift else opts
        out[subj].append({
            "unit": UNIT_MAP[num], "level": "중", "q": q, "options": opts,
            "answer": target,
            "explain": exp_m.group(1).strip() if exp_m else "",
            "src": "기존자료(05번)",
        })
    return out

def main():
    existing = parse_existing()
    subjects = []
    total = new_total = exist_total = 0
    problems = []
    seen_q = set()
    for si, (name, units) in enumerate(SUBJECTS, 1):
        qs = list(existing[si])
        exist_total += len(qs)
        f = SRC / f"subject{si}.json"
        if f.exists():
            new = json.loads(f.read_text(encoding="utf-8"))
            for q in new:
                q.setdefault("src", "기출 변형 자체 제작")
            qs += new
            new_total += len(new)
        # 검증
        for idx, q in enumerate(qs):
            q["id"] = f"jc-s{si}-{idx+1}"
            if q["unit"] not in units:
                problems.append(f"{q['id']} 단원 오류: {q['unit']}")
            if len(q.get("options", [])) != 4 or len(set(q["options"])) != 4:
                problems.append(f"{q['id']} 보기 오류")
            if q.get("answer") not in (0, 1, 2, 3):
                problems.append(f"{q['id']} 정답 오류")
            if not q.get("explain"):
                problems.append(f"{q['id']} 해설 없음")
            key = re.sub(r"\s+", "", q["q"])[:80]
            if key in seen_q:
                problems.append(f"{q['id']} 중복 의심: {q['q'][:40]}")
            seen_q.add(key)
        total += len(qs)
        subjects.append({"name": name, "units": units, "questions": qs})
        print(f"{si}과목 {name}: {len(qs)}문항 (기존 {len(existing[si])} + 신규 {len(qs)-len(existing[si])}) "
              f"단원별 {dict(Counter(q['unit'] for q in qs))} 정답분포 {dict(sorted(Counter(q['answer'] for q in qs).items()))} "
              f"난이도 {dict(Counter(q['level'] for q in qs))}")
    data = {
        "certs": [
            {"id": "jeongcheogi", "name": "정보처리기사", "status": "예시 운영 중", "target": 500, "subjects": subjects},
            {"id": "bigdata", "name": "빅데이터분석기사", "status": "확장 예정", "target": 500, "subjects": []},
            {"id": "infosec", "name": "정보보안기사", "status": "확장 예정", "target": 500, "subjects": []},
            {"id": "sqld", "name": "SQLD", "status": "확장 예정", "target": 500, "subjects": []},
            {"id": "adsp", "name": "ADsP", "status": "확장 예정", "target": 500, "subjects": []},
            {"id": "korean-history", "name": "한국사능력검정", "status": "확장 예정", "target": 500, "subjects": []},
        ],
        "notice": "기출 출제 개념·유형을 기반으로 수치·사례·보기를 바꾼 변형 자체 제작 문항입니다. 실제 기출문항이 아닙니다.",
        "basis": "큐넷 출제기준(2026년까지 필기 5과목×20문항)과 최근 기출 빈출 개념을 기준으로 과목당 100문항씩 배분했습니다.",
    }
    (ROOT / "data.js").write_text("window.STUDY_DATA=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"총 {total}문항 (기존 {exist_total} + 신규 {new_total}), 목표 500 대비 {total}/500")
    if problems:
        print("문제:", *problems, sep="\n- ")
    else:
        print("구조 검증 통과: 단원·보기4개·정답·해설·중복 이상 없음")

if __name__ == "__main__":
    main()
