GET_GAME_OVER_JS = r"""
.game-over-modal-shell-container,
.game-over-dialog-component,
.board-dialog-component
"""

GET_ACTIVE_TURN_JS = r"""
    () => {
        const MOVE_SELECTOR = [
            "vertical-move-list .node",
            ".move-list-component .node",
            "wc-move-list .node",
            "[data-ply]",
        ].join(", ");

        const moveNodes = document.querySelectorAll(MOVE_SELECTOR);
        if (moveNodes.length > 0) {
            return moveNodes.length % 2 === 0 ? "w" : "b";
        }

        const highlightEls = document.querySelectorAll("wc-chess-board .highlight");
        if (highlightEls.length < 2) {
            return "w";
        }

        const SQUARE_RE = /^square-\d{2}$/;
        const PIECE_RE = /^[wb][pnbrqk]$/;
        const getSquareClass = (el) =>
            Array.from(el.classList).find((cls) => SQUARE_RE.test(cls));

        const highlightedSquares = new Set(
            Array.from(highlightEls, getSquareClass).filter(Boolean)
        );

        for (const piece of document.querySelectorAll("wc-chess-board .piece")) {
            const sqClass = getSquareClass(piece);
            if (!sqClass || !highlightedSquares.has(sqClass)) continue;

            const pieceType = Array.from(piece.classList).find((cls) =>
                PIECE_RE.test(cls)
            );
            if (pieceType) {
                // Next turn belongs to the opposite color of the piece that just moved
                return pieceType[0] === "w" ? "b" : "w";
            }
        }

        return "w";
    }
"""

GET_RAW_PIECES_JS = r"""
    () => {
        const PIECE_RE = /^[wb][pnbrqk]$/;
        const SQUARE_RE = /^square-\d{2}$/;

        const pieces = [];

        for (const el of document.querySelectorAll("wc-chess-board .piece")) {
            const classes = Array.from(el.classList);
            const piece = classes.find((cls) => PIECE_RE.test(cls));
            const squareClass = classes.find((cls) => SQUARE_RE.test(cls));

            if (!piece || !squareClass) continue;

            pieces.push({
                piece,
                square: squareClass.replace("square-", ""),
            });
        }

        return pieces;
    }
"""