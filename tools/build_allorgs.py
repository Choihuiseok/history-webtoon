#!/usr/bin/env python3
"""알리오 채용정보 API 추출 JSON들을 합쳐 job/allorgs.js(전 공공기관 탭용 compact 집계)를 만든다.

사용법: python3 tools/build_allorgs.py [추출 JSON 폴더 ...]
기본 폴더는 2026-12-23 기준 추출본이 있는 두 세션 폴더다.
중복은 recrutPblntSn 기준으로 제거한다. API 키는 이 스크립트에 넣지 않는다.
"""
import json, glob, os, sys, collections

ASOF = "2026-12-23"
DEFAULT_DIRS = [
    "~/workspace/browser_downloads/sess-293769866",
    "~/workspace/browser_downloads/sess-3299396769",
]

def split(v):
    return [x.strip() for x in str(v or "").split(",") if x.strip()]

def main():
    dirs = sys.argv[1:] or DEFAULT_DIRS
    files = []
    for d in dirs:
        files += sorted(glob.glob(os.path.join(os.path.expanduser(d), "*.json")))
    seen = {}
    dup = 0
    for f in files:
        with open(f, encoding="utf-8") as fh:
            data = json.load(fh)
        for r in data.get("result", []):
            sn = str(r.get("recrutPblntSn"))
            if sn in seen:
                dup += 1
            else:
                seen[sn] = r
    rows = list(seen.values())
    years = collections.Counter(str(r.get("pbancBgngYmd"))[:4] for r in rows)

    orgs = {}
    for r in rows:
        name = r.get("instNm") or "(기관명 없음)"
        o = orgs.setdefault(name, {
            "name": name, "count": 0, "nope": 0,
            "years": collections.Counter(), "regions": collections.Counter(),
            "ncs": collections.Counter(), "hire": set(), "se": set(), "rows": [],
        })
        o["count"] += 1
        nope = str(r.get("recrutNope") or "")
        if nope.isdigit():
            o["nope"] += int(nope)
        o["years"][str(r.get("pbancBgngYmd"))[:4]] += 1
        for v in split(r.get("workRgnNmLst")):
            o["regions"][v] += 1
        for v in split(r.get("ncsCdNmLst")):
            o["ncs"][v] += 1
        o["hire"].update(split(r.get("hireTypeNmLst")))
        o["se"].update(split(r.get("recrutSeNm")))
        o["rows"].append(r)

    def posting(r):
        nope = str(r.get("recrutNope") or "")
        return [
            int(r["recrutPblntSn"]), r.get("recrutPbancTtl") or "",
            str(r.get("pbancBgngYmd") or ""), str(r.get("pbancEndYmd") or ""),
            int(nope) if nope.isdigit() else 0,
            r.get("workRgnNmLst") or "", r.get("hireTypeNmLst") or "",
            r.get("recrutSeNm") or "", r.get("ncsCdNmLst") or "",
        ]

    today = ASOF.replace("-", "")
    org_list = []
    open_list = []
    for o in orgs.values():
        recent = sorted(o["rows"], key=lambda r: (str(r.get("pbancBgngYmd")), str(r.get("recrutPblntSn"))), reverse=True)[:3]
        open_rows = [r for r in o["rows"] if str(r.get("pbancBgngYmd")) <= today <= str(r.get("pbancEndYmd"))]
        for r in open_rows:
            open_list.append([o["name"]] + posting(r))
        org_list.append([
            o["name"], o["count"], o["nope"],
            [o["years"].get(str(y), 0) for y in range(2021, 2027)],
            [k for k, _ in o["regions"].most_common(3)],
            [k for k, _ in o["ncs"].most_common(3)],
            sorted(o["hire"]), sorted(o["se"]),
            len(open_rows),
            [posting(r) for r in recent],
            sorted(o["regions"].keys()),
        ])
    org_list.sort(key=lambda x: (-x[8], -x[1], x[0]))
    open_list.sort(key=lambda x: (x[4], x[0]))

    regions = collections.Counter()
    for r in rows:
        for v in split(r.get("workRgnNmLst")):
            regions[v] += 1
    payload = {
        "asof": ASOF, "total": len(rows), "orgCount": len(org_list),
        "years": {y: years[y] for y in sorted(years)},
        "regions": [k for k, _ in regions.most_common()],
        "hireTypes": ["정규직", "무기계약직", "비정규직", "청년인턴(채용형)", "청년인턴(체험형)"],
        "seTypes": ["신입", "신입+경력", "경력", "외국인 전형"],
        "open": open_list, "orgs": org_list,
    }
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "job", "allorgs.js")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("// 전 공공기관 집계: 알리오 채용정보 API 추출본(2021~2026) 중복 제거 후 기관별 집계 + 기준일 접수 중 공고.\n")
        fh.write("// 생성: tools/build_allorgs.py · 기준일 " + ASOF + " · 경쟁률·서류 배점 등 원자료에 없는 수치는 포함하지 않는다.\n")
        fh.write("const ALLORGS=" + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print(f"files={len(files)} unique={len(rows)} dup_removed={dup} orgs={len(org_list)} open={len(open_list)}")
    print("years=", dict(sorted(years.items())))
    print("wrote", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
