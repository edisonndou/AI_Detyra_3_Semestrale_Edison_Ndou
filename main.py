"""Mat të dy algoritmet dhe ruan rezultatet pranë programit."""
import csv
import platform
from pathlib import Path
from time import perf_counter_ns

import chess

from kerkimi import FEN, evaluate, search


def measure(board: chess.Board, depth: int, pruning: bool) -> tuple:
    start = perf_counter_ns()
    result = search(board, depth, evaluate, pruning=pruning)
    ms = (perf_counter_ns() - start) / 1_000_000
    name = "Alpha-Beta" if pruning else "MiniMax"
    return (depth, name, result.nodes, f"{ms:.6f}", board.san(result.pv[0]),
            result.score, board.variation_san(result.pv))


def main() -> None:
    board = chess.Board(FEN)
    print("  a b c d e f g h")
    for rank, row in enumerate(str(board).splitlines()):
        print(8 - rank, row, 8 - rank)
    print("  a b c d e f g h")
    print(platform.python_version(), platform.system(), chess.__version__)
    rows = [("Radha", "Thellesia", "Algoritmi", "Nyjet", "Koha_ms", "Levizja", "Piket_cp", "PV")]
    for color, label in [(chess.WHITE, "Bardhe"), (chess.BLACK, "Zeze")]:
        board.turn = color
        print(board.fen())
        for depth in range(1, 5):
            full = measure(board, depth, False)
            cut = measure(board, depth, True)
            if full[4:] != cut[4:]:
                raise RuntimeError(f"Mospërputhje në kërkim: {full} / {cut}")
            for row in (full, cut):
                print(label, *row, flush=True)
                rows.append((label, *row))
            print(f"Reduktimi i nyjeve {100*(1-cut[2]/full[2]):.2f}%  "
                  f"Raporti i kohëve {float(full[3])/float(cut[3]):.2f}x")

    with Path(__file__).with_name("rezultatet.csv").open("w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)


if __name__ == "__main__":
    main()
