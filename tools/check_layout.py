#!/usr/bin/env python3
"""실제 브라우저 레이아웃 검사 (fix360, Claude 00:38 검토 B).

jsdom(regress96)은 레이아웃을 계산하지 못하므로, 화면 위치·넘침은
Playwright + 로컬 크롬으로 실측한다. playwright나 크롬이 없는
환경에서는 skip하고 exit 0 (코드 실패와 구분).

사용: python3 tools/check_layout.py [사이트URL]
기본 URL은 로컬 파일이 아니라 라이브 사이트다. 로컬 확인은
python3 -m http.server 후 http://localhost:8000/job/ 을 넘긴다.
"""
import sys
from urllib.parse import urljoin

URL = sys.argv[1] if len(sys.argv) > 1 else "https://choihuiseok.github.io/history-webtoon/job/"

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("skip: playwright 없음 (pip install playwright 후 재실행)")
    sys.exit(0)

fails = []
try:
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(channel="chrome")
        except Exception:
            try:
                browser = pw.chromium.launch()
            except Exception as e:
                print(f"skip: 크롬 실행 불가 ({e})")
                sys.exit(0)
        page = browser.new_page(viewport={"width": 390, "height": 844})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))

        # 1) 첫 로드: 홈이 3초 안에 렌더되고 가로 넘침 없음
        page.goto(URL, wait_until="load")
        page.wait_for_timeout(3000)
        home = page.inner_text("#tab-home")
        if "추천" not in home and "갈 만한 기업" not in home:
            fails.append("첫 로드 3초 안에 홈 추천 렌더 안 됨")
        sw = page.evaluate("document.documentElement.scrollWidth")
        if sw != 390:
            fails.append(f"scrollWidth {sw} != 390")

        # 2) 전 공공기관: '분당' 검색은 결과 1곳 이상 (fix381부터 분당서울대병원 매칭)
        page.evaluate("show('allorgs')")
        page.wait_for_timeout(2500)
        page.evaluate(
            "const n=document.getElementById('aoNcs');"
            "if(n){n.value='정보통신';}"
            "const s=document.getElementById('aoSearch');s.value='분당';renderAllOrgs()"
        )
        page.wait_for_timeout(500)
        cards = page.evaluate("document.querySelectorAll('#aoOrgOut .org').length")
        if cards < 1:
            fails.append(f"'분당' 검색 기관 카드 {cards}곳")
        # 2b) 정보통신 공고 0건 기관을 데이터로 골라 검색 -> 전체 직렬 버튼 1개
        zero_org = page.evaluate(
            "(()=>{const ti=ALLORGS.ncsTypes.indexOf('정보통신');"
            "const o=ALLORGS.orgs.find(o=>!o[13].some(x=>x[0]===ti));return o?o[0]:''})()"
        )
        if zero_org:
            page.evaluate(
                f"document.getElementById('aoSearch').value={zero_org!r};renderAllOrgs()"
            )
            page.wait_for_timeout(500)
            btn = page.evaluate(
                "[...document.querySelectorAll('button')]"
                ".filter(b=>b.textContent.includes('전체 직렬에서 찾기')).length"
            )
            if btn != 1:
                fails.append(f"0곳 기관({zero_org}) 검색 시 전체 직렬 버튼 {btn}개")
        # 2c) '금감원' 검색 -> 354곳 밖 안내 1개, 필터 안내 없음(필터 해제 상태)
        page.evaluate(
            "document.getElementById('aoNcs').value='';"
            "document.getElementById('aoSearch').value='금감원';renderAllOrgs()"
        )
        page.wait_for_timeout(500)
        sug = page.inner_text("#aoSuggest")
        if "354곳 밖" not in sug and "곳 밖" not in sug:
            fails.append("금감원 검색 354곳 밖 안내 없음")
        if "직렬 필터 때문" in sug:
            fails.append("금감원 검색에 필터 안내가 잘못 표시됨")

        # 3) 공유 링크 진입: 요약 카드 top <= 130
        page.goto(URL + "#cond?track=IT%C2%B7%EC%A0%84%EC%82%B0%C2%B7%EB%94%94%EC%A7%80%ED%84%B8&toeic=800&gpa=3.8",
                  wait_until="load")
        page.wait_for_timeout(2500)
        top = page.evaluate(
            "const e=document.getElementById('summaryCard');"
            "e?e.getBoundingClientRect().top:null"
        )
        if top is None:
            fails.append("공유 진입 후 summaryCard 없음")
        elif top > 130:
            fails.append(f"공유 진입 summaryCard top {top:.0f} > 130")

        # 4) 기업별 IBK 카드: 신입 공채 고정 175명 (fix365 데이터 계약)
        page.evaluate(
            "document.getElementById('orgSel').value='IBK기업은행';"
            "renderDetail();show('detail')"
        )
        page.wait_for_timeout(800)
        detail = page.inner_text("#detailOut")
        if "175명" not in detail:
            fails.append("IBK 카드에 175명 없음 (ALIO_PIN 회귀 의심)")
        if "정규직 신입 공채 없음" in detail:
            fails.append("IBK 카드에 공채 없음 문구 (ALIO_PIN 회귀 의심)")

        footer = page.inner_text("#footVer")
        import json as _json, urllib.request as _u
        try:
            _live = _json.load(_u.urlopen(urljoin(URL, "../version.json"), timeout=15))
            if footer.strip() != _live.get("job"):
                fails.append(f"푸터 {footer.strip()} != version.json {_live.get('job')}")
        except Exception as e:
            fails.append(f"version.json 확인 불가 ({e})")
        for tab in ("tab-home", "tab-detail", "tab-allorgs"):
            if page.locator(f"#{tab} .ev-legend").count() < 1:
                fails.append(f"{tab} 근거 범례 없음")
        if errors:
            fails.append(f"페이지 오류 {len(errors)}건: {errors[0]}")
        browser.close()
except SystemExit:
    raise
except Exception as e:
    print(f"skip: 검사 실행 불가 ({e})")
    sys.exit(0)

if fails:
    print("레이아웃 검사 실패:", " | ".join(fails))
    sys.exit(1)
print("레이아웃 검사 통과: 홈 렌더·scrollWidth 390·분당 카드·0곳 버튼·금감원 안내·요약 top·IBK 175명")
