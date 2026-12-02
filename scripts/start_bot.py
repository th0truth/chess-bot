from pathlib import Path
import argparse
import asyncio
import sys


ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"


for p in (ROOT_DIR, SRC_DIR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))


from src.browser import run_driver
from src.constants import GAME_MODES
from src.engine import ENGINES


def options():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-e", "--engine", required=True,
        choices=ENGINES, type=str,
        help=f"Chess engine to use ({', '.join(ENGINES)})"
    )

    parser.add_argument(
        "-m", "--mode", choices=GAME_MODES,
        default="online", type=str,
        help="Game mode to play (default: %(default)s)"
    )

    return parser.parse_args()


async def main():
    args = options()

    await run_driver(
        args.engine, args.mode
    )


if __name__ == "__main__":
    asyncio.run(main())
