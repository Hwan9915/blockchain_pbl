"""Simulated on-chain storage (JSON 파일 기반).
실제 Polygon 연동으로 교체하려면 SimulatedChain을 web3.py 기반 클래스로 swap.
"""
import json
import hashlib
from pathlib import Path

CHAIN_FILE = Path(__file__).parent / "blockchain.json"


class SimulatedChain:
    def __init__(self):
        self._data: dict = json.loads(CHAIN_FILE.read_text()) if CHAIN_FILE.exists() else {}

    def store(self, entry: dict) -> str:
        """엔트리를 저장하고 tx_id 반환."""
        tx_id = hashlib.sha256(json.dumps(entry, sort_keys=True).encode()).hexdigest()[:16]
        self._data[tx_id] = entry
        CHAIN_FILE.write_text(json.dumps(self._data, indent=2, ensure_ascii=False))
        return tx_id

    def get(self, tx_id: str) -> dict:
        return self._data[tx_id]
