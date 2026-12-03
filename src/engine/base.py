from typing import Optional, Dict, Any
from abc import ABC

import chess
import chess.engine

from logger import get_logger 


logger = get_logger(__name__)


class ChessEngine(ABC):
    def __init__(self, path: Optional[str] = None): 
        self._engine: Optional[chess.engine.UciProtocol] = None
        self._transport = None
        self.path = path
        
        self._name = type(self).__name__


    async def __aenter__(self):
        if not self.path:
            raise ValueError(
                f"{self._name} is not configured."
            )

        if not self._engine:
            self._transport, self._engine = await chess.engine.popen_uci(
                self.path
            )

        logger.info(f"{self._name} connected.")

        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self._engine:
            await self._engine.quit()
            self._engine = None

    async def _reconnect(self):
        if not self._engine:
            await self.__aenter__()

    async def get_best_move(
        self, fen: str, time_limit: float = 0.2, *, chess960: bool = False
    ) -> Optional[Dict[str, Any]]:
        try:
            board = chess.Board(fen, chess960=chess960)
        except ValueError as e:
            logger.warning(f"Invalid FEN {fen}: {e}")

            return
         
        time_limit = chess.engine.Limit(time_limit)

        if not board.is_valid():
            status = board.status()

            if status & chess.STATUS_OPPOSITE_CHECK:
                board.turn = not board.turn

        try:
            result = await self._engine.play(board, time_limit)
        except chess.engine.EngineError as e:
            logger.warning(
                f"{self._name} process terminated: {e} - reconnecting..."
            )

            await self._reconnect()

            return
        except (chess.engine.EngineError, BrokenPipeError, OSError) as e:
            logger.warning(
                f"{self._name} communication error: {e} - reconnecting..."
            )

            await self._reconnect()
   
            return
        
        best_move_uci = result.move.uci()
        
        return {
            "move": best_move_uci,
            "from_square": best_move_uci[:2],
            "to_square": best_move_uci[2:4]
            }