"""맞은 예시 / 틀린 예시 데모
- 맞은 예시: 원본 답변으로 검증 → ✅ VALID
- 틀린 예시: 조작된 답변으로 검증 → ❌ INVALID (위변조 탐지)
"""
import json
from main import record, verify, sha256, chain, MODEL

SEP = "=" * 60


def print_entry(tx_id: str):
    entry = chain.get(tx_id)
    print(json.dumps(entry, indent=2, ensure_ascii=False))


def demo_correct(tx_id: str, answer: str):
    """맞은 예시: 원본 답변으로 검증."""
    print(f"\n{SEP}")
    print("✅  맞은 예시 — 원본 답변으로 검증")
    print(SEP)
    print(f"  답변  : {answer}")
    print(f"  해시  : {sha256(answer)}")
    result = verify(answer, tx_id)
    print(f"  결과  : {'✅ VALID — 위변조 없음' if result else '❌ INVALID'}")


def demo_tampered(tx_id: str, answer: str):
    """틀린 예시: 조작된 답변으로 검증."""
    tampered = answer + " ← [공격자가 내용을 바꿨습니다]"
    print(f"\n{SEP}")
    print("❌  틀린 예시 — 조작된 답변으로 검증")
    print(SEP)
    print(f"  원본  : {answer}")
    print(f"  조작  : {tampered}")
    print(f"  원본 해시  : {sha256(answer)}")
    print(f"  조작 해시  : {sha256(tampered)}")
    result = verify(tampered, tx_id)
    print(f"  결과  : {'✅ VALID' if result else '❌ INVALID — 위변조 탐지!'}")


def main():
    print(SEP)
    print("  추론 로그 온체인 기록기 (Qwen3 + vLLM)")
    print(SEP)

    # 01 질문 입력
    print("\n[01] 질문 입력")
    prompt = input("  질문을 입력하세요 > ").strip()
    if not prompt:
        print("  질문이 비어 있습니다. 종료합니다.")
        return

    # 02 추론 실행
    print(f"\n[02] 추론 실행 중... ({MODEL})")
    tx_id, answer = record(prompt)

    # 03 해시 생성 (record() 내부에서 완료)
    print(f"[03] 해시 생성 완료 : {sha256(answer)[:32]}...")

    # 04 온체인 기록
    print(f"\n[04] 온체인 기록 완료")
    print(f"  TX ID : {tx_id}")
    print("  저장된 온체인 데이터:")
    print_entry(tx_id)

    # 05 검증
    print("\n[05] 검증")
    demo_correct(tx_id, answer)
    demo_tampered(tx_id, answer)

    print(f"\n{SEP}")
    print("  원본 체인 파일: blockchain.json")
    print(SEP)


if __name__ == "__main__":
    main()
