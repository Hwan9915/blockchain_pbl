"""저장된 온체인 기록 검증 (blockchain.json)
TX ID + 답변 원문(또는 파일)으로 verify() 실행.
vLLM 서버 불필요.
"""
import json
import sys
from pathlib import Path

from main import verify, sha256
from chain import SimulatedChain, CHAIN_FILE

SEP = "=" * 60
chain = SimulatedChain()


def list_tx_ids():
    if not chain._data:
        return
    print("\n  저장된 TX ID 목록:")
    for tx_id, entry in chain._data.items():
        ts = entry.get("timestamp", "?")
        model = entry.get("model", "?")
        h = entry.get("hash", "")[:16]
        print(f"    {tx_id}  (model={model}, hash={h}..., ts={ts})")


def read_answer() -> str:
    use_file = input("  답변 파일 경로 (엔터=직접 입력) > ").strip()
    if use_file:
        path = Path(use_file)
        if not path.is_file():
            print(f"  파일을 찾을 수 없습니다: {path}")
            sys.exit(1)
        return path.read_text(encoding="utf-8")

    print("  답변을 입력하세요 (빈 줄에서 종료):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines)


def run_verify(tx_id: str, answer: str):
    if tx_id not in chain._data:
        print(f"\n  ❌ TX ID 없음: {tx_id}")
        list_tx_ids()
        sys.exit(1)

    stored = chain.get(tx_id)
    computed = sha256(answer)

    print(f"\n{SEP}")
    print("  저장 기록 검증")
    print(SEP)
    print(f"  TX ID       : {tx_id}")
    print(f"  저장된 해시 : {stored['hash']}")
    print(f"  계산된 해시 : {computed}")
    print(f"  온체인 데이터:")
    print(json.dumps(stored, indent=2, ensure_ascii=False))

    ok = verify(answer, tx_id)
    print(f"\n  결과  : {'✅ VALID — 위변조 없음' if ok else '❌ INVALID — 해시 불일치'}")
    print(SEP)


def main():
    print(SEP)
    print("  온체인 저장 기록 검증")
    print(SEP)
    print(f"  체인 파일: {CHAIN_FILE}")

    list_tx_ids()

    tx_id = input("\n  TX ID > ").strip()
    if not tx_id:
        print("  TX ID가 비어 있습니다.")
        return

    answer = read_answer()
    if not answer:
        print("  답변이 비어 있습니다.")
        return

    run_verify(tx_id, answer)


if __name__ == "__main__":
    main()
