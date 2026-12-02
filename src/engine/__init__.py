from typing import Dict

from config import settings

from .stockfish_engine import Stockfish
from .maia3_engine import Maia3

from .base import ChessEngine


ENGINES: Dict[str, type[ChessEngine]] = {
    "stockfish": (Stockfish, settings.STOCKFISH_ENGINE_PATH),
    "maia3": (Maia3, settings.MAIA3_ENGINE_PATH)
}


def create_engine(name: str) -> ChessEngine:
    try:
        engine, path = ENGINES[name]

        return engine(path)
    except KeyError as e:
        raise ValueError(f"Unknown engine: {name!r}") from e


__all__ = [
    "ChessEngine", "Stockfish", "Maia3", "create_engine"
]
