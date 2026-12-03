from typing import List, Dict

from browser.js import GET_RAW_PIECES_JS

from patchright.async_api import Page


class BoardParser:
    PIECE_MAP = {
        "wp": "P", "wn": "N", "wb": "B", "wr": "R", "wq": "Q", "wk": "K",
        "bp": "p", "bn": "n", "bb": "b", "br": "r", "bq": "q", "bk": "k"
    }

    @classmethod
    async def extract_fen(
        cls, page: Page, active_turn: str
    ):
        raw_pieces = await cls._extract_raw_pieces(page)

        board = [
            ["" for _ in range(8)]
            for _ in range(8)
        ]

        for item in raw_pieces:
            piece_code = item["piece"]
            square = item["square"]

            col = int(square[0]) - 1
            row = 8 - int(square[1])

            fen_char = cls.PIECE_MAP.get(piece_code)

            if fen_char:
                board[row][col] = fen_char

        fen_rows = []

        for row in board:
            empty = 0
            row_str = ""

            for cell in row:
                if cell == "":
                    empty += 1
                else:
                    if empty > 0:
                        row_str += str(empty)
                        empty = 0

                    row_str += cell

            if empty > 0:
                row_str += str(empty)

            fen_rows.append(row_str)        

        fen = f"{'/'.join(fen_rows)} {active_turn} KQkq - 0 1"

        return fen

    @staticmethod
    async def _extract_raw_pieces(page: Page) -> List[Dict[str, str]]:
        return await page.evaluate(GET_RAW_PIECES_JS)
