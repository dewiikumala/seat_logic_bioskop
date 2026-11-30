"""
algorithm/dfs.py — DFS + Backtracking Solver (TASK B).

Algoritma utama AI untuk mencari posisi X dan Y pada denah bioskop 5x4.

Alur pencarian:
  1. Variabel yang dicari: X terlebih dahulu, kemudian Y (urutan baku).
  2. Domain tiap variabel: semua kursi kosong (free_seats), urutan row-major
     (A1, A2, …, E4) agar jejak pencarian selalu deterministik.
  3. Setiap kandidat di-TRY → aturan parsial dievaluasi (Constraint Pruning).
     - Jika ada aturan yang sudah dilanggar → REJECT + cabang dipangkas.
     - Jika semua aturan parsial lolos → lanjut ke variabel berikutnya.
  4. Saat X dan Y sudah terisi → evaluasi semua aturan (goal test).
     - Lolos → SOLUTION; pencarian berhenti (First Solution).
     - Gagal  → REJECT.
  5. Jika tidak ada kandidat yang lolos di level tertentu → BACKTRACK.

Log event:
  TRY       — mulai mencoba kandidat
  REJECT    — kandidat ditolak (aturan dilanggar)
  BACKTRACK — semua kandidat di level ini gagal, naik ke level atas
  SOLUTION  — solusi ditemukan

Statistik yang dikumpulkan oleh SearchStatistics (utils/statistics.py):
  nodes_visited      — total node yang dikunjungi (TRY)
  candidates_checked — total kandidat yang diperiksa constraint-nya
  rejections         — total REJECT
  backtracks         — total BACKTRACK
  search_time_ms     — durasi pencarian (ms)
"""

import time
from typing import Optional
from game.board import free_seats, is_valid_seat
from game.rules import partial_rules_valid, all_rules_pass, first_failed_rule
from utils.statistics import SearchStatistics


# Urutan variabel yang dicari — X selalu sebelum Y.
VARIABLES = ("X", "Y")


def solve(puzzle: dict, stats: Optional[SearchStatistics] = None) -> Optional[dict]:
    """
    Jalankan DFS + Backtracking untuk puzzle yang diberikan.

    Parameters
    ----------
    puzzle : dict
        Satu soal dari PUZZLES (berisi 'known', 'checks', dll.)
    stats  : SearchStatistics | None
        Objek statistik yang akan diisi selama pencarian.
        Bila None, statistik tetap dikumpulkan secara internal tetapi
        tidak dikembalikan ke pemanggil.

    Returns
    -------
    dict | None
        {'X': kursi, 'Y': kursi} bila solusi ditemukan, None bila tidak ada.
    """
    if stats is None:
        stats = SearchStatistics()

    # Domain awal: semua kursi kosong, urutan row-major deterministik.
    domain = free_seats(puzzle["known"])

    # Log pencarian (list of dict) — diisi selama DFS berlangsung.
    search_log: list[dict] = []

    stats.start_timer()
    result = _dfs(puzzle, assignment={}, domain=domain,
                  var_index=0, stats=stats, log=search_log)
    stats.stop_timer()

    # Simpan log ke objek statistik agar bisa ditampilkan UI.
    stats.search_log = search_log

    return result


# ---------------------------------------------------------------------------
# Implementasi rekursif DFS
# ---------------------------------------------------------------------------

def _dfs(puzzle: dict,
         assignment: dict,
         domain: list,
         var_index: int,
         stats: SearchStatistics,
         log: list) -> Optional[dict]:
    """
    Rekursi DFS.

    Parameters
    ----------
    puzzle     : soal aktif
    assignment : penempatan yang sudah diputuskan {nama: kursi}
    domain     : daftar kursi yang masih tersedia (belum dipakai)
    var_index  : indeks ke VARIABLES — 0 = mencari X, 1 = mencari Y
    stats      : objek statistik
    log        : daftar event pencarian
    """

    # Semua variabel sudah ditentukan — goal test final.
    if var_index == len(VARIABLES):
        if all_rules_pass(puzzle, assignment):
            failed = None
        else:
            failed = first_failed_rule(puzzle, assignment)

        if failed is None:
            log.append({
                "event":      "SOLUTION",
                "assignment": dict(assignment),
                "message":    f"Solusi ditemukan: X={assignment.get('X')}, Y={assignment.get('Y')}",
            })
            return dict(assignment)
        else:
            # Seharusnya tidak tercapai karena pruning sudah menolak lebih awal,
            # tetapi ditangani sebagai REJECT defensif.
            stats.increment_rejections()
            log.append({
                "event":       "REJECT",
                "assignment":  dict(assignment),
                "failed_rule": failed,
                "message":     f"REJECT (goal) — aturan {failed} dilanggar.",
            })
            return None

    var = VARIABLES[var_index]

    # Kandidat untuk variabel ini: semua kursi di domain yang belum terpakai.
    taken = set(assignment.values())
    candidates = [s for s in domain if s not in taken]

    for seat in candidates:
        # -------------------------------------------------------------------
        # TRY
        # -------------------------------------------------------------------
        stats.increment_nodes_visited()
        stats.increment_candidates_checked()

        trial = {**assignment, var: seat}
        log.append({
            "event":      "TRY",
            "variable":   var,
            "seat":       seat,
            "assignment": dict(trial),
            "message":    f"TRY {var}={seat} | penempatan sementara: {trial}",
        })

        # -------------------------------------------------------------------
        # Constraint Pruning (parsial): tolak cabang yang sudah melanggar aturan.
        # -------------------------------------------------------------------
        if not partial_rules_valid(puzzle, trial):
            failed_no = first_failed_rule(puzzle, trial, partial=True)
            stats.increment_rejections()
            log.append({
                "event":       "REJECT",
                "variable":    var,
                "seat":        seat,
                "assignment":  dict(trial),
                "failed_rule": failed_no,
                "message":     f"REJECT {var}={seat} — aturan {failed_no} dilanggar (pruning).",
            })
            continue   # potong cabang ini

        # -------------------------------------------------------------------
        # Lanjut ke variabel berikutnya (rekursi).
        # -------------------------------------------------------------------
        result = _dfs(puzzle, trial, domain, var_index + 1, stats, log)

        if result is not None:
            # First Solution — langsung kembalikan tanpa meneruskan pencarian.
            return result

    # -----------------------------------------------------------------------
    # BACKTRACK — semua kandidat di level ini habis tanpa solusi.
    # -----------------------------------------------------------------------
    if candidates:
        # Hanya catat BACKTRACK bila ada kandidat yang sudah dicoba.
        stats.increment_backtracks()
        log.append({
            "event":      "BACKTRACK",
            "variable":   var,
            "assignment": dict(assignment),
            "message":    (
                f"BACKTRACK dari {var} — semua kandidat gagal, "
                f"kembali ke level sebelumnya."
            ),
        })

    return None


# ---------------------------------------------------------------------------
# Fungsi bantu: jalankan solver dan kembalikan (solusi, statistik, log)
# ---------------------------------------------------------------------------

def run_solver(puzzle: dict) -> tuple:
    """
    Pintasan untuk menjalankan solver sekaligus mendapatkan semua hasil.

    Returns
    -------
    (solution, stats, search_log)
        solution   : {'X': ..., 'Y': ...} atau None
        stats      : objek SearchStatistics yang sudah terisi
        search_log : daftar event {'event', 'variable', 'seat', ...}
    """
    stats = SearchStatistics()
    solution = solve(puzzle, stats)
    return solution, stats, stats.search_log
