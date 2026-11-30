"""
utils/statistics.py — Pencatatan statistik pencarian DFS (TASK B).

Kelas SearchStatistics mengumpulkan dan menyajikan metrik berikut:
  nodes_visited      — total node yang dikunjungi (event TRY)
  candidates_checked — total kandidat yang diperiksa constraint-nya
  rejections         — total penolakan (event REJECT)
  backtracks         — total event BACKTRACK
  search_time_ms     — durasi pencarian dalam milidetik
  search_log         — daftar event lengkap dari DFS
"""

import time
from dataclasses import dataclass, field
from typing import Any


@dataclass
class SearchStatistics:
    """
    Wadah statistik untuk satu sesi pencarian DFS.

    Atribut publik (diisi oleh dfs.py):
        nodes_visited      : int
        candidates_checked : int
        rejections         : int
        backtracks         : int
        search_time_ms     : float
        search_log         : list[dict]  — satu entri per event DFS
    """

    # Penghitung utama
    nodes_visited:      int   = 0
    candidates_checked: int   = 0
    rejections:         int   = 0
    backtracks:         int   = 0

    # Waktu (dalam milidetik)
    search_time_ms:     float = 0.0

    # Log event lengkap — diisi oleh dfs.py setelah pencarian selesai.
    search_log: list[dict[str, Any]] = field(default_factory=list)

    # --- internal timer ---
    _start_ns: int = field(default=0, init=False, repr=False)

    # ------------------------------------------------------------------
    # Timer
    # ------------------------------------------------------------------

    def start_timer(self) -> None:
        """Catat waktu mulai pencarian."""
        self._start_ns = time.perf_counter_ns()

    def stop_timer(self) -> None:
        """Hitung durasi sejak start_timer() dan simpan ke search_time_ms."""
        elapsed_ns = time.perf_counter_ns() - self._start_ns
        self.search_time_ms = elapsed_ns / 1_000_000  # ns → ms

    # ------------------------------------------------------------------
    # Increment helpers (dipakai dfs.py agar aritmetika terpusat)
    # ------------------------------------------------------------------

    def increment_nodes_visited(self, n: int = 1) -> None:
        self.nodes_visited += n

    def increment_candidates_checked(self, n: int = 1) -> None:
        self.candidates_checked += n

    def increment_rejections(self, n: int = 1) -> None:
        self.rejections += n

    def increment_backtracks(self, n: int = 1) -> None:
        self.backtracks += n

    # ------------------------------------------------------------------
    # Ringkasan / penyajian
    # ------------------------------------------------------------------

    def summary(self) -> dict[str, Any]:
        """
        Kembalikan ringkasan statistik sebagai dict yang siap ditampilkan.

        Keys:
            nodes_visited, candidates_checked, rejections,
            backtracks, search_time_ms
        """
        return {
            "nodes_visited":      self.nodes_visited,
            "candidates_checked": self.candidates_checked,
            "rejections":         self.rejections,
            "backtracks":         self.backtracks,
            "search_time_ms":     round(self.search_time_ms, 3),
        }

    def pretty(self) -> str:
        """
        Representasi teks ringkasan statistik — berguna untuk CLI / debug.

        Contoh keluaran:
            ╔══ Statistik Pencarian DFS ══╗
            ║  Node dikunjungi      :  12
            ║  Kandidat diperiksa   :  12
            ║  Penolakan (REJECT)   :   8
            ║  Backtracking         :   1
            ║  Waktu pencarian      :  0.312 ms
            ╚═════════════════════════════╝
        """
        s = self.summary()
        lines = [
            "╔══ Statistik Pencarian DFS ══╗",
            f"║  Node dikunjungi      : {s['nodes_visited']:>4}",
            f"║  Kandidat diperiksa   : {s['candidates_checked']:>4}",
            f"║  Penolakan (REJECT)   : {s['rejections']:>4}",
            f"║  Backtracking         : {s['backtracks']:>4}",
            f"║  Waktu pencarian      : {s['search_time_ms']:>8.3f} ms",
            "╚═════════════════════════════╝",
        ]
        return "\n".join(lines)

    def log_summary(self) -> dict[str, int]:
        """
        Hitung distribusi event dari search_log.

        Returns
        -------
        dict dengan key: 'TRY', 'REJECT', 'BACKTRACK', 'SOLUTION'
        """
        counts: dict[str, int] = {"TRY": 0, "REJECT": 0, "BACKTRACK": 0, "SOLUTION": 0}
        for entry in self.search_log:
            ev = entry.get("event", "")
            if ev in counts:
                counts[ev] += 1
        return counts

    def __str__(self) -> str:
        return self.pretty()

    def __repr__(self) -> str:
        s = self.summary()
        return (
            f"SearchStatistics(nodes={s['nodes_visited']}, "
            f"candidates={s['candidates_checked']}, "
            f"rejections={s['rejections']}, "
            f"backtracks={s['backtracks']}, "
            f"time={s['search_time_ms']}ms)"
        )
