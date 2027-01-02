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
    ("데이터베이스 구축", ["SQL 응용", "SQL 활용", "논리 데이터베이스 설계", "물리 데이터베이스 설계", "데이터 전환"]),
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
        extra3 = SRC / f"extra3_subject{si}.json"
        if extra3.exists():
            qs += json.loads(extra3.read_text(encoding="utf-8"))
        extra4 = SRC / f"extra4_subject{si}.json"
        if extra4.exists():
            qs += json.loads(extra4.read_text(encoding="utf-8"))
        extra5 = SRC / f"extra5_subject{si}.json"
        if extra5.exists():
            qs += json.loads(extra5.read_text(encoding="utf-8"))
        extra6 = SRC / f"extra6_subject{si}.json"
        if extra6.exists():
            qs += json.loads(extra6.read_text(encoding="utf-8"))
        extra7 = SRC / f"extra7_subject{si}.json"
        if extra7.exists():
            qs += json.loads(extra7.read_text(encoding="utf-8"))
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
    for adsp_extra_name in ("extra7_adsp.json", "extra8_adsp.json", "extra24_adsp.json", "extra26_adsp.json", "extra34_adsp.json", "extra41_adsp.json", "extra46_adsp.json", "extra54_adsp.json", "extra60_adsp.json", "extra65_adsp.json", "extra66_adsp.json", "extra76_adsp.json", "extra77_adsp.json", "extra85_adsp.json", "extra91_adsp.json", "extra96_adsp.json"):
        adsp_extra = SRC / adsp_extra_name
        if adsp_extra.exists():
            by_unit = {u["unit"]: u for u in adsp_units}
            for q in json.loads(adsp_extra.read_text(encoding="utf-8")):
                if q["unit"] in by_unit:
                    by_unit[q["unit"]]["questions"].append(q)
                else:
                    problems.append(f"ADsP {q['id']} 단원 오류: {q['unit']}")
    adsp_subjects = []
    for gname, idxs in ADSP_GROUPS:
        qs = [q for i in idxs for q in adsp_units[i]["questions"]]
        validate(qs, "ADsP", problems, seen_id, seen_q)
        adsp_subjects.append({"name": gname, "units": [adsp_units[i]["unit"] for i in idxs], "questions": qs})
    print(f"ADsP 필기: {sum(len(s['questions']) for s in adsp_subjects)}문항")

    sqld_units = json.loads((SRC / "sqld.json").read_text(encoding="utf-8"))
    sqld_modeling = json.loads((SRC / "sqld_modeling.json").read_text(encoding="utf-8"))
    for sqld_extra_name in ("extra29_sqld.json", "extra37_sqld.json", "extra41_sqld.json", "extra47_sqld.json", "extra54_sqld.json", "extra60_sqld.json", "extra65_sqld.json", "extra66_sqld.json", "extra76_sqld.json", "extra77_sqld.json", "extra85_sqld.json", "extra91_sqld.json", "extra96_sqld.json"):
        sqld_extra = SRC / sqld_extra_name
        if not sqld_extra.exists():
            continue
        modeling_units = {u for s in sqld_modeling for u in s["units"]}
        sql_unit_map = {u["unit"]: u for u in sqld_units}
        for q in json.loads(sqld_extra.read_text(encoding="utf-8")):
            if q["unit"] in modeling_units:
                sqld_modeling[0]["questions"].append(q)
            elif q["unit"] in sql_unit_map:
                sql_unit_map[q["unit"]]["questions"].append(q)
            else:
                problems.append(f"SQLD {q['id']} 단원 오류: {q['unit']}")
    sqld_qs = [q for u in sqld_units for q in u["questions"]]
    validate(sqld_qs, "SQLD", problems, seen_id, seen_q)
    for s in sqld_modeling:
        validate(s["questions"], "SQLD모델링", problems, seen_id, seen_q)
    sqld_subjects = sqld_modeling + [{"name": "SQL 기본 및 활용", "units": [u["unit"] for u in sqld_units],
                      "contexts": {u["unit"]: u.get("context", "") for u in sqld_units},
                      "questions": sqld_qs}]
    print(f"SQLD 필기: 모델링 {sum(len(s['questions']) for s in sqld_modeling)} + SQL {len(sqld_qs)}문항")

    # 과목 배열 형식(data-src/<파일>.json = [{name,units,questions}]) 자격증
    def load_subjects(fname, label, extra_fnames=None):
        subs = json.loads((SRC / fname).read_text(encoding="utf-8"))
        for extra_fname in (extra_fnames or []):
            if not (SRC / extra_fname).exists():
                continue
            unit_to_sub = {u: s for s in subs for u in s["units"]}
            for q in json.loads((SRC / extra_fname).read_text(encoding="utf-8")):
                if q["unit"] in unit_to_sub:
                    unit_to_sub[q["unit"]]["questions"].append(q)
                else:
                    problems.append(f"{label} {q['id']} 단원 오류: {q['unit']}")
        for s in subs:
            for q in s["questions"]:
                if q["unit"] not in s["units"]:
                    problems.append(f"{label} {q['id']} 단원 오류: {q['unit']}")
            validate(s["questions"], label, problems, seen_id, seen_q)
        print(f"{label} 필기: {sum(len(s['questions']) for s in subs)}문항")
        return subs

    bigdata_subjects = load_subjects("bigdata.json", "빅데이터분석기사",
                                     ["extra7_bigdata.json", "extra8_bigdata.json", "extra9_bigdata.json", "extra19_bigdata.json", "extra20_bigdata.json", "extra25_bigdata.json", "extra29_bigdata.json", "extra36_bigdata.json", "extra42_bigdata.json", "extra48_bigdata.json", "extra53_bigdata.json", "extra59_bigdata.json", "extra65_bigdata.json", "extra71_bigdata.json", "extra75_bigdata.json", "extra79_bigdata.json", "extra83_bigdata.json", "extra89_bigdata.json", "extra94_bigdata.json", "extra99_bigdata.json"])
    infosec_subjects = load_subjects("infosec.json", "정보보안기사",
                                     ["extra7_infosec.json", "extra8_infosec.json", "extra9_infosec.json", "extra19_infosec.json", "extra20_infosec.json", "extra26_infosec.json", "extra27_infosec.json", "extra38_infosec.json", "extra43_infosec.json", "extra50_infosec.json", "extra57_infosec.json", "extra63_infosec.json", "extra68_infosec.json", "extra72_infosec.json", "extra76_infosec.json", "extra81_infosec.json", "extra87_infosec.json", "extra92_infosec.json", "extra97_infosec.json"])
    history_subjects = load_subjects("history.json", "한국사능력검정",
                                     ["extra7_history.json", "extra8_history.json", "extra9_history.json", "extra10_history.json", "extra21_history.json", "extra26_history.json", "extra33_history.json", "extra39_history.json", "extra44_history.json", "extra53_history.json", "extra59_history.json", "extra63_history.json", "extra65_history.json", "extra72_history.json", "extra76_history.json", "extra82_history.json", "extra88_history.json", "extra93_history.json", "extra98_history.json"])

    # 문항 보유 확장 자격증: data-src/<id>_new.json (subject 필드로 과목 구분, id는 순서대로 부여)
    def load_flat(cid, name, subs, note=None):
        raw = json.loads((SRC / f"{cid}_new.json").read_text(encoding="utf-8"))
        for batch in ("extra7", "extra8", "extra9", "extra10", "extra11", "extra12", "extra13", "extra14", "extra15", "extra16", "extra17", "extra18", "extra19", "extra20", "extra21", "extra22", "extra23", "extra24", "extra26", "extra28", "extra30", "extra31", "extra32", "extra35", "extra36", "extra37", "extra38", "extra39", "extra40", "extra42", "extra43", "extra44", "extra45", "extra46", "extra47", "extra48", "extra49", "extra50", "extra51", "extra52", "extra53", "extra54", "extra55", "extra56", "extra57", "extra58", "extra61", "extra62", "extra64", "extra65", "extra67", "extra68", "extra69", "extra70", "extra71", "extra73", "extra74", "extra75", "extra76", "extra77", "extra78", "extra79", "extra80", "extra81", "extra82", "extra83", "extra84", "extra85", "extra86", "extra87", "extra88", "extra89", "extra90", "extra92", "extra93", "extra94", "extra95", "extra97", "extra98", "extra99"):
            extra_flat = SRC / f"{batch}_{cid}.json"
            if extra_flat.exists():
                raw += json.loads(extra_flat.read_text(encoding="utf-8"))
        subjects_out = []
        for sname in subs:
            qs = []
            for i, q in enumerate(raw):
                if q["subject"] != sname:
                    continue
                q2 = {k: v for k, v in q.items() if k != "subject"}
                q2["src"] = "자체 창작 연습문제 (2026-12-26)"
                q2["id"] = f"{cid}-{i + 1}"
                qs.append(q2)
            validate(qs, name, problems, seen_id, seen_q)
            subjects_out.append({"name": sname, "units": [sname], "questions": qs})
        print(f"{name} 필기: {len(raw)}문항")
        cert = {"id": cid, "name": name, "subjects": subjects_out, "practical": []}
        if note:
            cert["note"] = note
        return cert

    expanded = [
        load_flat("comhwal1", "컴퓨터활용능력 1급", ["컴퓨터 일반", "스프레드시트 일반", "데이터베이스 일반"]),
        load_flat("linux2", "리눅스마스터 2급", ["리눅스 일반", "리눅스 운영 및 관리", "리눅스 활용"]),
        load_flat("network2", "네트워크관리사 2급", ["TCP/IP", "네트워크 일반", "NOS", "네트워크 운용기기"]),
        load_flat("dasp", "DAsP", ["전사아키텍처 이해", "데이터 요건 분석", "데이터 표준화", "데이터 모델링"],
                  note="실제 시험은 데이터 모델링이 50문항 중 20문항(40%)입니다. 과목별 연습 수량은 실제 출제 비중과 다를 수 있습니다."),
        load_flat("programming-gineung", "프로그래밍기능사", ["프로그래밍 언어", "응용SW 기초기술", "SQL 활용", "정보시스템 기초기술"]),
        load_flat("adp", "ADP", ["데이터 이해", "데이터 처리 기술 이해", "데이터 분석 기획", "데이터 분석", "데이터 시각화"],
                  note="필기 객관식 연습 문항입니다. 실제 시험은 데이터 분석이 객관식 80문항 중 40문항(50%)입니다. 실기(분석 작업형) 대비 문항은 준비 중입니다."),
        load_flat("sqlp", "SQLP", ["데이터 모델링의 이해", "SQL 기본 및 활용", "SQL 고급 활용 및 튜닝"],
                  note="필기 객관식 연습 문항입니다. 실제 시험은 SQL 고급 활용 및 튜닝이 70문항 중 40문항입니다. 실기(SQL 작성형) 대비 문항은 준비 중입니다."),
    ]

    # 확장 로드맵: 문항 0, 과목 구조만 표시 (없는 문항을 있는 것처럼 표기 금지)
    # DAsP 실제 과목: 전사아키텍처 이해/데이터 요건 분석/데이터 표준화/데이터 모델링 (2026-12-27 정정)
    # 정보처리기능사는 2026년부터 프로그래밍기능사로 종목명·범위 변경되어 하나로 통합 (2026-12-27)
    roadmap = []

    data = {
        "certs": [
            {"id": "jeongcheogi", "name": "정보처리기사", "target": 5000,
             "note": "2027년부터 필기 4과목 80문항·2시간 (2026년까지 5과목 100문항). 화면에서 2027 기준/2026 기준을 바꿔 볼 수 있습니다.",
             "subjects": subjects, "practical": practical},
            {"id": "bigdata", "name": "빅데이터분석기사", "subjects": bigdata_subjects, "practical": [],
             "note": "필기 4과목 각 20문항 실제 시험 비중을 반영해 자체 제작했습니다. 실기는 별도 연습 페이지에서 코드 실행으로 연습하세요."},
            {"id": "infosec", "name": "정보보안기사", "subjects": infosec_subjects, "practical": [],
             "note": "필기 5과목 각 20문항 실제 시험 비중을 반영해 자체 제작했습니다. 법령·표준 문항은 2026-12-30 확인 기준이며, 2027년 새 출제기준 항목을 일부 포함합니다. 실기(필답형)는 준비 중입니다."},
            {"id": "adsp", "name": "ADsP", "subjects": adsp_subjects, "practical": []},
            {"id": "sqld", "name": "SQLD", "subjects": sqld_subjects, "practical": []},
            {"id": "korean-history", "name": "한국사능력검정", "subjects": history_subjects, "practical": [],
             "note": "심화 시대별 출제 비중 경향을 반영한 자체 제작 문항입니다. 실제 시험은 5지선다이며, 여기서는 4지선다로 연습합니다."},
        ] + expanded + [
            {"id": cid, "name": name, "status": "준비 중 · 문항 0개",
             "subjects": [{"name": s, "units": [s], "questions": []} for s in subs],
             "practical": [], "roadmap": True}
            for cid, name, subs in roadmap
        ],
        "notice": "전부 자체 제작 문항입니다. 실제 기출문항을 복사하지 않았습니다. 최근 기출의 출제 경향·단원 비중·함정 유형을 분석해 구성에 반영했습니다.",
        "basis": "정보처리기사는 2027 기준 4과목 구조로 재배치해 표시합니다 (기존 5과목 문항 삭제 없음, 삭제 단원은 참고 표시). 현재 보유 문항 수만 표기하며 실기 문항은 별도로 셉니다. 준비 중 자격증은 문항이 0개입니다.",
    }
    (ROOT / "data.js").write_text(
        "window.STUDY_DATA=" + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")
    if problems:
        print("문제:", *problems, sep="\n- ")
        raise SystemExit(1)
    print("구조 검증 통과: id 중복·보기 4개·정답 범위·해설·중복 문항 이상 없음")

if __name__ == "__main__":
    main()
