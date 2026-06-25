# 추론 로그 온체인 기록기

AI 답변을 SHA-256 해시로 `blockchain.json`에 기록하고 위변조를 검증하는 PoC.  
모델: `/data1/hgjeong/.model/Qwen3-VL-8B-Instruct` (vLLM)

**검증:** 체인에는 해시만 저장 → `sha256(답변 원문)` 과 비교. 답변 원문은 로컬에 따로 보관.

---

## 파일

| 파일 | 용도 | vLLM |
|------|------|------|
| `demo.py` | 질문 → 추론 → 기록 → 검증 | 필요 |
| `demo_qual.py` | 저장된 TX ID + 답변으로 검증 | 불필요 |
| `main.py` | `record`, `verify`, `infer` | — |
| `start_vllm.sh` | vLLM 서버 (port 8000) | — |

---

## 준비

```bash
conda activate mcp    # base 아님 — openai 없으면 에러
pip install -r requirements.txt
```

- 가중치: `start_vllm.sh` → `MODEL` 경로  
- API명: `main.py` → `MODEL = "Qwen3-VL-8B-Instruct"` (서버 `id` 와 동일)

---

## 1. 기록 (`demo.py`)

**터미널 1**
```bash
cd /data1/hgjeong/blockchain_pbl/blockchain_pbl && bash start_vllm.sh
```

**터미널 2**
```bash
conda activate mcp
cd /data1/hgjeong/blockchain_pbl/blockchain_pbl
python demo.py
```

**입력**
```
  질문을 입력하세요 > 안녕
```

**기록 후 메모:** 출력된 **TX ID**, **답변 원문** (나중 검증용)

---

## 2. 검증 (`demo_qual.py`)

```bash
conda activate mcp && python demo_qual.py
```

**입력 예시 (직접)**
```
  TX ID > 383e629bc232756e
  답변 파일 경로 (엔터=직접 입력) >          ← 엔터
  답변을 입력하세요 (빈 줄에서 종료):
안녕하세요! 😊  
어떻게 지내고 계세요?  
무엇을 도와드릴까요?
                                            ← 빈 줄로 종료
```

**입력 예시 (파일)**
```
  TX ID > 383e629bc232756e
  답변 파일 경로 (엔터=직접 입력) > answer.txt
```

- ✅ `VALID` — 해시 일치  
- ❌ `INVALID` — 답변·공백·줄바꿈이 demo 출력과 다름

---

## `blockchain.json` 예시

```json
{
  "383e629bc232756e": {
    "hash": "4f49de5c...",
    "prompt_hash": "e8f817f3...",
    "timestamp": 1779996971,
    "model": "Qwen3-VL-8B-Instruct"
  }
}
```

---

## 오류

| 메시지 | 해결 |
|--------|------|
| `No module named 'openai'` | `conda activate mcp` |
| `model ... does not exist` | `main.py` `MODEL` ↔ `curl localhost:8000/v1/models` |
| `INVALID` (demo_qual) | 답변을 demo 출력과 동일하게 |

---

## 한계

해시만 온체인 저장 · JSON 시뮬레이션 · 답변 원문 분실 시 검증 불가
