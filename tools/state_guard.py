#!/usr/bin/env python3
"""shared/STATE.md 덮어쓰기 방지 가드 (2026-12-25 승인).

사고 이력: STATE.md가 2,075,292바이트에서 1,333바이트로 덮어써진 뒤 복구됨.
2중 가드:
 1) shared/STATE_HEAD.json 에 STATE.md의 바이트 수·SHA256·첫 줄을 기록하고,
    갱신 전에 현재 파일이 HEAD와 일치하는지 검사한다. 불일치하면 중단한다.
 2) 새 내용은 파일 맨 위에 덧붙이는(prepend) 방식으로만 넣고, 기존 본문이
    그대로 뒤에 남는지 검사한다. 본문이 줄어드는 쓰기는 거부한다.
추가로 .githooks/pre-commit 이 커밋 시점에 같은 검사를 반복한다.

사용법:
  python3 tools/state_guard.py init            # 현재 STATE.md로 HEAD 생성/갱신
  python3 tools/state_guard.py check           # HEAD와 현재 파일 대조
  python3 tools/state_guard.py prepend 파일.md # 파일 내용을 맨 위에 추가 + HEAD 갱신
  echo "내용" | python3 tools/state_guard.py prepend -
"""
import hashlib, json, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "shared" / "STATE.md"
HEAD = ROOT / "shared" / "STATE_HEAD.json"
KST = timezone(timedelta(hours=9))

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def head_record(data: bytes) -> dict:
    first = data.decode("utf-8", "replace").splitlines()[0] if data else ""
    return {
        "bytes": len(data),
        "sha256": digest(data),
        "first_line": first[:200],
        "updated_kst": datetime.now(KST).isoformat(timespec="seconds"),
    }

def write_head(data: bytes) -> None:
    HEAD.write_text(json.dumps(head_record(data), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def check() -> bytes:
    data = STATE.read_bytes()
    if not HEAD.exists():
        sys.exit("STATE_HEAD.json이 없습니다. 먼저 init을 실행하세요.")
    rec = json.loads(HEAD.read_text(encoding="utf-8"))
    if rec.get("bytes") != len(data) or rec.get("sha256") != digest(data):
        sys.exit(
            "가드 중단: STATE.md가 STATE_HEAD.json과 다릅니다.\n"
            f"  HEAD 기록: {rec.get('bytes')}바이트 sha256={str(rec.get('sha256'))[:16]}…\n"
            f"  현재 파일: {len(data)}바이트 sha256={digest(data)[:16]}…\n"
            "다른 작업이 먼저 갱신했거나 파일이 덮어써졌을 수 있습니다. "
            "내용을 확인한 뒤 의도한 변경이면 init으로 HEAD를 다시 맞추세요."
        )
    return data

def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "init":
        data = STATE.read_bytes()
        write_head(data)
        print(f"HEAD 갱신: {len(data)}바이트 sha256={digest(data)[:16]}…")
    elif cmd == "check":
        data = check()
        print(f"검사 통과: {len(data)}바이트, HEAD와 일치")
    elif cmd == "prepend":
        if len(sys.argv) < 3:
            sys.exit("prepend할 파일 경로(또는 -)가 필요합니다.")
        old = check()
        new_text = sys.stdin.read() if sys.argv[2] == "-" else Path(sys.argv[2]).read_text(encoding="utf-8")
        if not new_text.strip():
            sys.exit("가드 중단: 추가할 내용이 비어 있습니다.")
        if not new_text.endswith("\n"):
            new_text += "\n"
        merged = new_text.encode("utf-8") + b"\n" + old
        # 2중 가드: 기존 본문이 그대로 뒤에 남는지, 크기가 줄지 않는지 검사
        if not merged.endswith(old) or len(merged) <= len(old):
            sys.exit("가드 중단: 기존 본문 보존 검사 실패. 쓰지 않았습니다.")
        STATE.write_bytes(merged)
        write_head(merged)
        print(f"추가 완료: {len(old)} → {len(merged)}바이트, HEAD 갱신")
    else:
        sys.exit(f"알 수 없는 명령: {cmd}")

if __name__ == "__main__":
    main()
