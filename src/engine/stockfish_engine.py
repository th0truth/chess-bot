from .base import ChessEngine 


class Stockfish(ChessEngine):
    def __init__(self, path):
        super().__init__(path)
