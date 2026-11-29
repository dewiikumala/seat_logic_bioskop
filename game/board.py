"""
board.py — Representasi denah bioskop 5x4 (TASK A).

Konvensi (sesuai dokumen desain):
  * Baris  : A-E  -> A paling dekat layar (depan), E paling belakang.
  * Kolom  : 1-4  -> 1 paling kiri, 4 paling kanan.
  * Kursi  : string "<huruf baris><nomor kolom>", contoh "B2".
  * Koordinat internal: tuple (row, col) dengan row 1-5 dan col 1-4.
"""

ROW_LABELS = "ABCDE"
N_ROWS = len(ROW_LABELS)      # 5
N_COLS = 4
COLS = tuple(range(1, N_COLS + 1))

# Urutan baku (row-major: A1, A2, A3, A4, B1, ...). Dipakai DFS agar
# jejak pencarian selalu sama setiap dijalankan.
ALL_SEATS = tuple(r + str(c) for r in ROW_LABELS for c in COLS)


def is_valid_seat(seat):
    """True jika `seat` berupa kursi yang ada di denah (mis. 'C3')."""
    return (
        isinstance(seat, str)
        and len(seat) == 2
        and seat[0] in ROW_LABELS
        and seat[1].isdigit()
        and 1 <= int(seat[1]) <= N_COLS
    )


def seat_to_pos(seat):
    """'B2' -> (2, 2). Melempar ValueError bila kursi tidak valid."""
    if not is_valid_seat(seat):
        raise ValueError(f"Kursi tidak valid: {seat!r}")
    return ROW_LABELS.index(seat[0]) + 1, int(seat[1])


def pos_to_seat(row, col):
    """(2, 2) -> 'B2'. Melempar ValueError bila di luar grid."""
    if not (1 <= row <= N_ROWS and 1 <= col <= N_COLS):
        raise ValueError(f"Posisi di luar grid: ({row}, {col})")
    return ROW_LABELS[row - 1] + str(col)


def in_grid(row, col):
    """True jika (row, col) berada di dalam denah 5x4."""
    return 1 <= row <= N_ROWS and 1 <= col <= N_COLS


def free_seats(known):
    """
    Domain variabel X dan Y: semua kursi yang belum ditempati Known State,
    dengan urutan row-major.  `known` = dict {"A": "B2", ...}.
    """
    taken = set(known.values())
    return [s for s in ALL_SEATS if s not in taken]


def render_board(known, assignment=None):
    """
    Gambar denah dalam teks (berguna untuk debug / CLI).
    Known State ditulis dengan huruf namanya, X/Y bila sudah ditempatkan,
    kursi kosong ditulis '.'.
    """
    assignment = assignment or {}
    who = {seat: name for name, seat in {**known, **assignment}.items()}
    lines = ["      [ L A Y A R ]", "    " + "  ".join(str(c) for c in COLS)]
    for r in ROW_LABELS:
        cells = "  ".join(who.get(r + str(c), ".") for c in COLS)
        lines.append(f"{r}   {cells}")
    return "\n".join(lines)
