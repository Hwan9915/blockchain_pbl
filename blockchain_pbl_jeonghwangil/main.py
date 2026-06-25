"""추론 로그 온체인 기록기
[질문 입력] → [추론 실행] → [해시 생성] → [온체인 기록] → [검증]

vLLM 서버를 먼저 실행하세요: bash start_vllm.sh
"""
import hashlib
import time
from openai import OpenAI
from chain import SimulatedChain

# ── 설정 ──────────────────────────────────────────────────────────────────────
VLLM_BASE_URL = "http://localhost:8000/v1"
MODEL = "Qwen3-VL-8B-Instruct"  # vLLM --served-model-name 과 일치해야 함

client = OpenAI(base_url=VLLM_BASE_URL, api_key="dummy")
chain = SimulatedChain()


# ── 핵심 함수 ──────────────────────────────────────────────────────────────────
def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def infer(prompt: str) -> str:
    """Qwen3를 vLLM으로 서빙해 추론. thinking 모드 비활성화."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        extra_body={"chat_template_kwargs": {"enable_thinking": False}},
    )
    return response.choices[0].message.content


def record(prompt: str) -> tuple[str, str]:
    """추론 후 온체인 기록. (tx_id, answer) 반환."""
    answer = infer(prompt)
    entry = {
        "hash": sha256(answer),
        "prompt_hash": sha256(prompt),
        "timestamp": int(time.time()),
        "model": MODEL,
    }
    tx_id = chain.store(entry)
    return tx_id, answer


def verify(answer: str, tx_id: str) -> bool:
    """저장된 해시와 비교하여 위변조 여부 확인."""
    stored = chain.get(tx_id)
    return stored["hash"] == sha256(answer)
