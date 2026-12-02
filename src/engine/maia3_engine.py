from config import settings

from .base import ChessEngine


class Maia3(ChessEngine):
    def __init__(self, path):
        super().__init__(path)