#!/usr/bin/env bash
# Restart the Ollama server with the settings the SR-Eval runs expect.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p logs
pkill -x ollama || true
sleep 3
OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 nohup ollama serve > logs/ollama.log 2>&1 &
for _ in $(seq 60); do
    curl -sf localhost:11434/api/version > /dev/null && { echo "ollama ready (flash attention, q8_0 KV cache), log: logs/ollama.log"; exit 0; }
    sleep 1
done
echo "ollama did not start, see logs/ollama.log" >&2
exit 1
