from browser.driver import ChessDriver
from engine import create_engine

from constants import Chess

from config import settings


def _get_mode_url(name: str):
    match name:
        case "competitive":
            url = Chess.COMPETITIVE
        case "computer":
            url = Chess.COMPUTER
        case "online":
            url = Chess.ONLINE
        case _:
            raise ValueError(f"Unknown mode: {name}")

    return url


async def run_driver(engine: str, mode: str):
    driver = ChessDriver(
        create_engine(engine), settings.CHESS_PROFILE_DIR
    )

    await driver.run(
        url=_get_mode_url(mode)
    )
