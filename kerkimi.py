"""Kërkimi për fundlojën e Detyrës 3, deri në katër gjysmëlëvizje."""
from collections.abc import Callable
from dataclasses import dataclass

import chess

FEN = "8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1"
VALUES = (0, 100, 320, 330, 500, 900, 0)
MATE = 100_000
LIMIT = MATE + 1


def side_score(board: chess.Board, color: chess.Color) -> int:
    king = board.king(color)
    if king is None:
        raise ValueError("Mungon mbreti.")
    own = board.occupied_co[color]
    shield = chess.BB_KING_ATTACKS[king] & board.pawns & own
    score = 12 * shield.bit_count()
    control = 0
    for square in chess.scan_forward(own):
        piece = board.piece_type_at(square)
        score += VALUES[piece]
        if piece == chess.PAWN:
            rank = chess.square_rank(square)
            score += 8 * (rank - 1 if color else 6 - rank)
        control |= board.attacks_mask(square)
    if control & board.kings & board.occupied_co[not color]:
        score += 35
    return score + 4 * (control & chess.BB_CENTER).bit_count()


def evaluate(board: chess.Board) -> int:
    return side_score(board, chess.WHITE) - side_score(board, chess.BLACK)


@dataclass(frozen=True)
class Result:
    score: int
    nodes: int = 1
    pv: tuple[chess.Move, ...] = ()


def search(board: chess.Board, depth: int, evaluate_leaf: Callable[[chess.Board], int],
           *, pruning: bool) -> Result:
    if not 1 <= depth <= 4 or not board.is_valid():
        raise ValueError("Kërkohet pozicion i vlefshëm dhe thellësi 1–4.")

    def visit(remaining: int, alpha: int, beta: int) -> Result:
        maximizing = board.turn == chess.WHITE
        if board.is_insufficient_material():
            return Result(0)
        if not any(board.generate_legal_moves()):
            if not board.is_check():
                return Result(0)
            value = MATE - (depth - remaining)
            return Result(-value if maximizing else value)
        if remaining == 0:
            return Result(evaluate_leaf(board))

        nodes = 1
        best = -LIMIT if maximizing else LIMIT
        line = ()
        # Kapjet kanë përparësi në të dy algoritmet. Barazimet ruajnë lëvizjen e parë.
        for move in sorted(board.legal_moves, key=board.is_capture, reverse=True):
            board.push(move)
            try:
                child = visit(remaining - 1, alpha, beta)
            finally:
                board.pop()
            nodes += child.nodes
            if (child.score > best if maximizing else child.score < best):
                best = child.score
                line = (move,) + child.pv

            # MiniMax i plotë shqyrton çdo degë. Vetëm Alpha-Beta përdor kufijtë.
            if pruning:
                if maximizing:
                    alpha = max(alpha, best)
                else:
                    beta = min(beta, best)
                if alpha >= beta:
                    break
        return Result(best, nodes, line)

    return visit(depth, -LIMIT, LIMIT)
