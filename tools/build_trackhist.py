#!/usr/bin/env python3
"""job/trackhist.js 생성: 일정 탭 기관만 추린 직렬별 정규 신입 공채 이력.

allorgs.js(1.4MB)를 일정 탭에서 통째로 받지 않기 위한 작은 파일이다.
원본은 job/allorgs.js의 orgs[][15] (직렬 행)이며, build_allorgs.py로
allorgs.js를 재생성한 뒤 이 스크립트를 다시 돌려야 한다.
행 형식: [ncsIdx, 직렬 전체 이력 건수, 정규 신입 건수, 공고 시작 월[], 최근 목록[[시작일,공고명,잡알리오번호]]]
일정 기관 중 알리오 집계에 없는 기관은 null로 남긴다(없는 것을 있는 것처럼 세지 않기 위해).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JOB = ROOT / "job"

# 일정 표시명 -> 알리오 기관명 (index.html AO_FIN의 역방향 + 캠코)
ALIAS = {
    "IBK기업은행": "중소기업은행",
    "주택금융공사": "한국주택금융공사",
    "우체국금융개발원": "(재)우체국금융개발원",
    "한국자산관리공사(캠코)": "한국자산관리공사",
}


def main() -> None:
    html = (JOB / "index.html").read_text(encoding="utf-8")
    names = re.findall(r'\{n:"([^"]+)"', html)
    src = (JOB / "allorgs.js").read_text(encoding="utf-8")
    data = json.loads(src[src.index("const ALLORGS=") + 14 :].strip().rstrip(";"))
    by_name = {o[0]: o for o in data["orgs"]}
    orgs = {}
    for name in names:
        org = by_name.get(ALIAS.get(name, name))
        if org is None:
            orgs[name] = None
        else:
            orgs[name] = [[t[0], t[4], t[5], t[6], t[7]] for t in (org[15] or [])]
    out = {"asof": data["asof"], "ncsTypes": data["ncsTypes"], "orgs": orgs}
    text = (
        "// 일정 탭 전용 직렬별 정규 신입 공채 이력 (allorgs.js에서 일정 기관만 추림)\n"
        f"// 생성: tools/build_trackhist.py · 기준일 {data['asof']} · null은 알리오 집계에 없는 기관\n"
        "const TRACKHIST=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n"
    )
    (JOB / "trackhist.js").write_text(text, encoding="utf-8")
    found = sum(1 for v in orgs.values() if v is not None)
    print(f"trackhist.js {len(text.encode())} bytes, 일정 기관 {len(orgs)}곳 중 알리오 집계 있음 {found}곳")


if __name__ == "__main__":
    main()
