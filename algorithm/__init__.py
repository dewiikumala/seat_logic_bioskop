"""
algorithm/__init__.py

Ekspor publik modul algorithm:
  solve      — jalankan DFS untuk satu puzzle, kembalikan solusi atau None.
  run_solver — seperti solve tetapi juga kembalikan SearchStatistics dan log.
"""

from algorithm.dfs import solve, run_solver

__all__ = ["solve", "run_solver"]
