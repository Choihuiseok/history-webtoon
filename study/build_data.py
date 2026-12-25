#!/usr/bin/env python3
"""study/data.js 빌드.

- 정보처리기사 필기: data-src/subject1~5.json(기존 500) + extra_written.json(추가 자체 제작)
  목표는 과목당 1,000문항(총 5,000). 현재 수량을 그대로 표기한다.
- 정보처리기사 실기: data-src/practical.json (코드 빈칸·단답·서술, 자기 채점)
- ADsP: data-src/adsp.json (원고에서 추출, extract_questions.py)
- SQLD: data-src/sqld.json (단원 PDF에서 추출, 공통 예시 데이터 context 포함)
전부 자체 제작 문항이며 기출 복사본이 아니다.
"""
import json, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "data-src"

SUBJECTS = [
    ("소프트웨어 설계", ["요구사항 확인", "화면 설계", "애플리케이션 설계", "인터페이스 설계"]),
    ("소프트웨어 개발", ["데이터 입출력 구현", "통합 구현", "제품 소프트웨어 패키징", "애플리케이션 테스트 관리", "인터페이스 구현"]),
    ("데이터베이스 구축", ["SQL 응용", "SQL 활용", "논리 데이터베이스 설계", "물리 데이터베이스 설계"]),
    ("프로그래밍 언어 활용", ["서버 프로그램 구현", "프로그래밍 언어 활용", "응용 SW 기초 기술 활용"]),
    ("정보시스템 구축관리", ["소프트웨어 개발 방법론 활용", "IT 프로젝트 정보시스템 구축관리", "소프트웨어 개발 보안 구축", "시스템 보안 구축"]),
]
ADSP_GROUPS = [("데이터 이해", [0]), ("데이터 분석 기획", [1]),
               ("데이터 분석", [2, 3, 4, 5, 6, 7]), ("모의·종합", [8, 9, 10, 11])]

def validate(qs, label, problems, seen_id, seen_q):
    for q in qs:
        if q["id"] in seen_id:
            problems.append(f"{label} {q['id']} id 중복")
        seen_id.add(q["id"])
        if len(q.get("options", [])) != 4 or len(set(q["options"])) != 4:
            problems.append(f"{label} {q['id']} 보기 오류")
        if q.get("answer") not in (0, 1, 2, 3):
            problems.append(f"{label} {q['id']} 정답 범위 오류")
        if not q.get("explain") or not q.get("q"):
            problems.append(f"{label} {q['id']} 문항/해설 없음")
        key = re.sub(r"\s+", "", q["q"])
        if key in seen_q:
            problems.append(f"{label} {q['id']} 중복 의심")
        seen_q.add(key)

def main():
    problems, seen_id, seen_q = [], set(), set()
    extra = json.loads((SRC / "extra_written.json").read_text(encoding="utf-8"))
    subjects = []
    for si, (name, units) in enumerate(SUBJECTS, 1):
        qs = json.loads((SRC / f"subject{si}.json").read_text(encoding="utf-8")) + extra[si - 1]
        extra2 = SRC / f"extra2_subject{si}.json"
        if extra2.exists():
            qs += json.loads(extra2.read_text(encoding="utf-8"))
        for q in qs:
            if q["unit"] not in units:
                problems.append(f"정처기 {si}과목 {q['id']} 단원 오류: {q['unit']}")
        validate(qs, f"정처기{si}과목", problems, seen_id, seen_q)
        subjects.append({"name": name, "units": units, "target": 1000, "questions": qs})
        print(f"정보처리기사 {si}과목 {name}: {len(qs)}/1000문항 정답분포 {dict(sorted(Counter(q['answer'] for q in qs).items()))}")

    practical_qs = json.loads((SRC / "practical.json").read_text(encoding="utf-8"))
    pextra = SRC / "practical_extra.json"
    if pextra.exists():
        practical_qs += json.loads(pextra.read_text(encoding="utf-8"))
    for q in practical_qs:
        if q["id"] in seen_id:
            problems.append(f"실기 {q['id']} id 중복")
        seen_id.add(q["id"])
        if not q.get("answerText") or not q.get("explain"):
            problems.append(f"실기 {q['id']} 모범답안/해설 없음")
    practical = [{"name": t, "units": [t], "questions": [dict(q, unit=t) for q in practical_qs if q["type"] == t]}
                 for t in ["코드 빈칸", "단답", "서술"]]
    print(f"정보처리기사 실기: {len(practical_qs)}문항 (별도 집계)")

    adsp_units = json.loads((SRC / "adsp.json").read_text(encoding="utf-8"))
    adsp_subjects = []
    for gname, idxs in ADSP_GROUPS:
        qs = [q for i in idxs for q in adsp_units[i]["questions"]]
        validate(qs, "ADsP", problems, seen_id, seen_q)
        adsp_subjects.append({"name": gname, "units": [adsp_units[i]["unit"] for i in idxs], "questions": qs})
    print(f"ADsP 필기: {sum(len(s['questions']) for s in adsp_subjects)}문항")

    sqld_units = json.loads((SRC / "sqld.json").read_text(encoding="utf-8"))
    sqld_qs = [q for u in sqld_units for q in u["questions"]]
    validate(sqld_qs, "SQLD", problems, seen_id, seen_q)
    sqld_subjects = [{"name": "SQL 기본 및 활용", "units": [u["unit"] for u in sqld_units],
                      "contexts": {u["unit"]: u.get("context", "") for u in sqld_units},
                      "questions": sqld_qs}]
    print(f"SQLD 필기: {len(sqld_qs)}문항")

    data = {
        "certs": [
            {"id": "jeongcheogi", "name": "정보처리기사", "target": 5000,
             "subjects": subjects, "practical": practical},
            {"id": "adsp", "name": "ADsP", "subjects": adsp_subjects, "practical": []},
            {"id": "sqld", "name": "SQLD", "subjects": sqld_subjects, "practical": []},
            {"id": "bigdata", "name": "빅데이터분석기사", "status": "준비 중", "subjects": [], "practical": []},
            {"id": "infosec", "name": "정보보안기사", "status": "준비 중", "subjects": [], "practical": []},
            {"id": "korean-history", "name": "한국사능력검정", "status": "준비 중", "subjects": [], "practical": []},
        ],
        "notice": "전부 자체 제작 문항입니다. 실제 기출문항을 복사하지 않았습니다.",
        "basis": "정보처리기사는 과목당 1,000문항(총 5,000)이 목표이며, 현재 보유 문항 수만 표기합니다. 실기 문항은 별도로 셉니다.",
    }
    (ROOT / "data.js").write_text(
        "window.STUDY_DATA=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
    if problems:
        print("문제:", *problems, sep="\n- ")
        raise SystemExit(1)
    print("구조 검증 통과: id 중복·보기 4개·정답 범위·해설·중복 문항 이상 없음")

if __name__ == "__main__":
    main()
