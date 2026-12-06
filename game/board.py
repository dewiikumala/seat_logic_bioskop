"""
board.py — Representasi denah bioskop 5x4.

Baris  : A-E  -> A paling dekat layar (depan), E paling belakang.
Kolom  : 1-4  -> 1 paling kiri, 4 paling kanan.
Kursi  : "<huruf baris><nomor kolom>", contoh "B2".
"""

ROW_LABELS = "ABCDE"
N_ROWS = len(ROW_LABELS)
N_COLS = 4
COLS = tuple(range(1, N_COLS + 1))

ALL_SEATS = tuple(r + str(c) for r in ROW_LABELS for c in COLS)


def is_valid_seat(seat):
    return (
        isinstance(seat, str)
        and len(seat) == 2
        and seat[0] in ROW_LABELS
        and seat[1].isdigit()
        and 1 <= int(seat[1]) <= N_COLS
    )


def seat_to_pos(seat):
    if not is_valid_seat(seat):
        raise ValueError(f"Kursi tidak valid: {seat!r}")
    return ROW_LABELS.index(seat[0]) + 1, int(seat[1])


def pos_to_seat(row, col):
    if not (1 <= row <= N_ROWS and 1 <= col <= N_COLS):
        raise ValueError(f"Posisi di luar grid: ({row}, {col})")
    return ROW_LABELS[row - 1] + str(col)


def in_grid(row, col):
    return 1 <= row <= N_ROWS and 1 <= col <= N_COLS


def free_seats(known):
    taken = set(known.values())
    return [s for s in ALL_SEATS if s not in taken]
