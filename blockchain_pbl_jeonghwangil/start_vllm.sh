#!/bin/bash
# Qwen3-8B vLLM 서버 시작 (OpenAI-compatible API, port 8000)
# 더 큰 모델을 쓰려면 MODEL을 바꿔주세요.
#   예) Qwen/Qwen3-14B, Qwen/Qwen3-32B

MODEL="/data1/hgjeong/.model/Qwen3-VL-8B-Instruct"
PORT=8000

echo "vLLM 서버 시작: $MODEL → http://localhost:$PORT"

conda run -n mcp_qwen3_5 python -m vllm.entrypoints.openai.api_server \
    --model "$MODEL" \
    --port "$PORT" \
    --trust-remote-code
