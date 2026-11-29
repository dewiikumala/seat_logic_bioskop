"""
rules.py — Rule Engine (TASK A).

Satu mesin aturan ini dipakai bersama oleh:
  * Player Mode  -> evaluate_player_answer() / first_failed_rule()
  * AI Solver    -> partial_rules_valid() / first_failed_rule(partial=True)
  * Pengujian    -> count_solutions()

Hasil evaluasi satu aturan memakai tiga nilai:
    True  = aturan terpenuhi
    False = aturan dilanggar
    DEFER = (None) belum bisa dinilai karena ada orang yang belum ditempatkan
"""

from game.board import is_valid_seat, seat_to_pos, free_seats, pos_to_seat

DEFER = None

FEEDBACK_BENAR = "Selamat, jawaban kamu benar!"
FEEDBACK_SALAH = "Jawaban salah. Aturan nomor {n} tidak terpenuhi. Silahkan coba lagi"


# ----------------------------------------------------------------------
# Nama orang yang dirujuk setiap jenis aturan (posisi 1.. dalam tuple)
# ----------------------------------------------------------------------
def _people_in(rule):
    """Daftar nama orang (A, B, X, Y, ...) yang harus sudah punya kursi."""
    kind = rule[0]
    if kind in ("offset", "same_row", "same_col", "column_right_of",
                "one_empty_between", "front_not_adjacent"):
        return [rule[1], rule[2]]
    if kind in ("column_equal", "row_at_least", "no_one_behind"):
        return [rule[1]]
    if kind in ("between_vertical", "equal_row_distance"):
        return [rule[1], rule[2], rule[3]]
    raise ValueError(f"Jenis aturan tidak dikenal: {kind!r}")


# ----------------------------------------------------------------------
# Evaluasi SATU aturan
# ----------------------------------------------------------------------
def evaluate_rule(rule, positions):
    """
    rule      : satu tuple dari puzzle["checks"].
    positions : dict {nama: kursi}, gabungan Known State + penempatan X/Y.
    Return    : True / False / DEFER.
    """
    kind = rule[0]

    # Belum bisa dinilai bila ada orang yang belum duduk.
    if any(name not in positions for name in _people_in(rule)):
        return DEFER

    a = seat_to_pos(positions[rule[1]])          # (baris, kolom) subjek

    if kind == "offset":
        # a == b + (delta_baris, delta_kolom)
        b = seat_to_pos(positions[rule[2]])
        return a == (b[0] + rule[3], b[1] + rule[4])

    if kind == "same_row":                       # sebaris, tak harus berdampingan
        return a[0] == seat_to_pos(positions[rule[2]])[0]

    if kind == "same_col":                       # sekolom, tak harus berdampingan
        return a[1] == seat_to_pos(positions[rule[2]])[1]

    if kind == "column_right_of":                # kolom a di kanan kolom b
        return a[1] > seat_to_pos(positions[rule[2]])[1]

    if kind == "column_equal":                   # kolom a == angka tertentu
        return a[1] == rule[2]

    if kind == "between_vertical":
        # a berada di antara b dan c, ketiganya satu kolom
        b = seat_to_pos(positions[rule[2]])
        c = seat_to_pos(positions[rule[3]])
        return a[1] == b[1] == c[1] and min(b[0], c[0]) < a[0] < max(b[0], c[0])

    if kind == "one_empty_between":
        # satu baris, jarak kolom tepat 2, dan kursi tengahnya KOSONG
        b = seat_to_pos(positions[rule[2]])
        if a[0] != b[0] or abs(a[1] - b[1]) != 2:
            return False
        middle = pos_to_seat(a[0], (a[1] + b[1]) // 2)
        return middle not in positions.values()

    if kind == "no_one_behind":
        # tidak ada orang lain di kolom yang sama pada baris lebih belakang
        for name, seat in positions.items():
            if name == rule[1]:
                continue
            r, c = seat_to_pos(seat)
            if c == a[1] and r > a[0]:
                return False
        return True

    if kind == "front_not_adjacent":
        # a sekolom dengan b, lebih depan, tetapi BUKAN tepat satu baris di depan
        b = seat_to_pos(positions[rule[2]])
        return a[1] == b[1] and a[0] < b[0] - 1

    if kind == "row_at_least":                   # baris a >= nomor baris minimum
        return a[0] >= rule[2]

    if kind == "equal_row_distance":
        # |baris a - baris b| == |baris a - baris c|
        b = seat_to_pos(positions[rule[2]])
        c = seat_to_pos(positions[rule[3]])
        return abs(a[0] - b[0]) == abs(a[0] - c[0])

    raise ValueError(f"Jenis aturan tidak dikenal: {kind!r}")


# ----------------------------------------------------------------------
# Evaluasi SEMUA aturan satu soal
# ----------------------------------------------------------------------
def first_failed_rule(puzzle, assignment, partial=False):
    """
    Nomor (mulai 1) aturan pertama yang gagal, atau None bila tidak ada.

    partial=True  : aturan DEFER dilewati (dipakai DFS untuk pruning).
    partial=False : aturan DEFER dianggap gagal (jawaban harus lengkap).
    """
    positions = {**puzzle["known"], **assignment}
    for i, rule in enumerate(puzzle["checks"], start=1):
        state = evaluate_rule(rule, positions)
        if state is DEFER:
            if partial:
                continue
            return i
        if state is False:
            return i
    return None


def failed_rules(puzzle, assignment, partial=False):
    """Seperti first_failed_rule tetapi mengembalikan SEMUA nomor yang gagal."""
    positions = {**puzzle["known"], **assignment}
    result = []
    for i, rule in enumerate(puzzle["checks"], start=1):
        state = evaluate_rule(rule, positions)
        if state is False or (state is DEFER and not partial):
            result.append(i)
    return result


def partial_rules_valid(puzzle, assignment):
    """Dipakai DFS: True bila penempatan parsial belum melanggar aturan apa pun."""
    return first_failed_rule(puzzle, assignment, partial=True) is None


def all_rules_pass(puzzle, assignment):
    """Goal test: X dan Y terisi dan semua aturan benar."""
    return first_failed_rule(puzzle, assignment, partial=False) is None


# ----------------------------------------------------------------------
# Validasi dasar penempatan (batas grid, tabrakan kursi)
# ----------------------------------------------------------------------
def placement_error(puzzle, assignment):
    """
    Cek syarat dasar sebelum aturan dinilai.
    Return pesan error (str) atau None bila penempatan sah.
    """
    for name in ("X", "Y"):
        seat = assignment.get(name)
        if seat is None:
            continue
        if not is_valid_seat(seat):
            return f"Kursi {name} ({seat!r}) berada di luar denah."
        if seat in puzzle["known"].values():
            return f"Kursi {seat} sudah ditempati Known State."
    if assignment.get("X") and assignment.get("X") == assignment.get("Y"):
        return "X dan Y tidak boleh menempati kursi yang sama."
    return None


# ----------------------------------------------------------------------
# Player Mode
# ----------------------------------------------------------------------
def evaluate_player_answer(puzzle, user_x, user_y):
    """
    Return (benar: bool, pesan: str) dengan format feedback final.
    Bila lebih dari satu aturan dilanggar, hanya nomor pertama yang dilaporkan.
    """
    assignment = {"X": user_x, "Y": user_y}
    error = placement_error(puzzle, assignment)
    if error:
        return False, error
    failed = first_failed_rule(puzzle, assignment)
    if failed is None:
        return True, FEEDBACK_BENAR
    return False, FEEDBACK_SALAH.format(n=failed)


# ----------------------------------------------------------------------
# Pengujian: hitung semua solusi dengan enumerasi penuh (tanpa DFS)
# ----------------------------------------------------------------------
def count_solutions(puzzle):
    """
    Uji keunikan: coba SEMUA pasangan (X, Y) berbeda dari kursi kosong dan
    kembalikan daftar pasangan yang memenuhi semua aturan.
    Sengaja tidak memakai DFS agar menjadi pembanding independen bagi dfs.py.
    """
    free = free_seats(puzzle["known"])
    found = []
    for x in free:
        for y in free:
            if x != y and all_rules_pass(puzzle, {"X": x, "Y": y}):
                found.append({"X": x, "Y": y})
    return found
