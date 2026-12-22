#!/usr/bin/env python3
"""study/data.js 빌드: data-src/subjectN.json(과목별 100문항) 병합, 검증 리포트 출력.

2026-12-22 ChatGPT 전수 검증본 반영: 검수 500문항, 수정 130문항
(치명적 10 / 수정 필요 104 / 경미 16), 확인된 잔여 오류 0건.
data-src/subjectN.json은 검증본(subjectN_verified.json) 그대로이며
기존 40문항 수정분도 포함하므로, 원본 MD에서 다시 만들지 않는다.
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


def main():
    subjects = []
    total = 0
    problems = []
    seen_q = set()
    seen_id = set()
    for si, (name, units) in enumerate(SUBJECTS, 1):
        qs = json.loads((SRC / f"subject{si}.json").read_text(encoding="utf-8"))
        for idx, q in enumerate(qs):
            if q.get("id") != f"jc-s{si}-{idx + 1}":
                problems.append(f"{si}과목 {idx + 1}번 id 오류: {q.get('id')}")
            if q["id"] in seen_id:
                problems.append(f"{q['id']} id 중복")
            seen_id.add(q["id"])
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
        print(f"{si}과목 {name}: {len(qs)}문항 "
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
    (ROOT / "data.js").write_text(
        "window.STUDY_DATA=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"총 {total}문항, 목표 500 대비 {total}/500")
    if problems:
        print("문제:", *problems, sep="\n- ")
        raise SystemExit(1)
    print("구조 검증 통과: 단원·보기4개·정답·해설·중복 이상 없음")


if __name__ == "__main__":
    main()
