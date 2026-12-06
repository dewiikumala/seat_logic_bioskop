"""
solver.py — AI Solver dengan 5 algoritma: DFS, BFS, Dijkstra, Greedy Best-First, dan A*.
"""

from game.board import free_seats, seat_to_pos
from game.rules import (
    all_rules_pass,
    first_failed_rule,
    partial_rules_valid,
    rule_statuses,
)

SOLVER_ALGORITHMS = [
    {
        "id": "dfs",
        "label": "DFS",
        "summary": "Depth-First Search (LIFO) · Menelusuri cabang hingga dalam sebelum backtrack.",
    },
    {
        "id": "bfs",
        "label": "BFS",
        "summary": "Breadth-First Search (FIFO) · Memeriksa seluruh kandidat X (level 1) sebelum Y.",
    },
    {
        "id": "dijkstra",
        "label": "DIJKSTRA",
        "summary": "Uniform Cost Search · Memprioritaskan total biaya kursi g(n) = baris + kolom terkecil.",
    },
    {
        "id": "greedy",
        "label": "GREEDY",
        "summary": "Greedy Best-First · Memilih kandidat dengan estimasi aturan sisa h(n) terkecil.",
    },
    {
        "id": "astar",
        "label": "A*",
        "summary": "A* Search · Menggabungkan biaya nyata g(n) dan heuristik h(n): f(n) = g(n) + h(n).",
    },
]


def seat_cost(seat):
    row, col = seat_to_pos(seat)
    return row + col


def path_cost(positions):
    g = 0
    if positions.get("X"):
        g += seat_cost(positions["X"])
    if positions.get("Y"):
        g += seat_cost(positions["Y"])
    return g


def compute_heuristic(puzzle, positions):
    statuses = rule_statuses(puzzle, positions)
    pending = sum(1 for s in statuses if s == "pending")
    failed = sum(1 for s in statuses if s == "fail")

    penalty = 0
    if positions.get("X") and not positions.get("Y"):
        x_row, x_col = seat_to_pos(positions["X"])
        for check in puzzle["checks"]:
            kind = check[0]
            if kind == "column_right_of" and check[1] == "Y" and check[2] == "X" and x_col == 4:
                penalty += 10
            elif kind == "column_right_of" and check[1] == "X" and check[2] == "Y" and x_col == 1:
                penalty += 10
            elif kind == "between_vertical" and check[2] == "X":
                ref_seat = puzzle["known"].get(check[3])
                if ref_seat and seat_to_pos(ref_seat)[1] != x_col:
                    penalty += 10
            elif kind == "offset" and check[1] == "Y" and check[2] == "X":
                next_r = x_row + check[3]
                next_c = x_col + check[4]
                if next_r < 1 or next_r > 5 or next_c < 1 or next_c > 4:
                    penalty += 10

    return failed * 10 + pending * 3 + penalty


def _run_dfs(puzzle):
    free = free_seats(puzzle["known"])
    steps = []
    nodes_visited = 0
    pruned_branches = 0

    for x_seat in free:
        nodes_visited += 1
        steps.append({
            "step_index": len(steps) + 1,
            "action": "try_x",
            "positions": {"X": x_seat, "Y": None},
            "failed_rule": None,
            "message": f"Mencoba X di kursi {x_seat}",
        })

        partial_failed = first_failed_rule(puzzle, {"X": x_seat}, partial=True)
        if partial_failed is not None or not partial_rules_valid(puzzle, {"X": x_seat}):
            pruned_branches += 1
            steps.append({
                "step_index": len(steps) + 1,
                "action": "prune_x",
                "positions": {"X": x_seat, "Y": None},
                "failed_rule": partial_failed,
                "message": f"Pangkas cabang X={x_seat}: melanggar aturan #{partial_failed}",
            })
            continue

        steps.append({
            "step_index": len(steps) + 1,
            "action": "accept_x",
            "positions": {"X": x_seat, "Y": None},
            "failed_rule": None,
            "message": f"X={x_seat} lolos pruning, lanjut mencari Y",
        })

        for y_seat in free:
            if y_seat == x_seat:
                continue
            nodes_visited += 1
            steps.append({
                "step_index": len(steps) + 1,
                "action": "try_y",
                "positions": {"X": x_seat, "Y": y_seat},
                "failed_rule": None,
                "message": f"Mencoba X={x_seat}, Y={y_seat}",
            })

            if all_rules_pass(puzzle, {"X": x_seat, "Y": y_seat}):
                steps.append({
                    "step_index": len(steps) + 1,
                    "action": "solved",
                    "positions": {"X": x_seat, "Y": y_seat},
                    "failed_rule": None,
                    "message": f"Solusi ditemukan: X={x_seat}, Y={y_seat}",
                })
                return {
                    "algorithm": "dfs",
                    "solution": {"X": x_seat, "Y": y_seat},
                    "steps": steps,
                    "nodes_visited": nodes_visited,
                    "pruned_branches": pruned_branches,
                }

            failed = first_failed_rule(puzzle, {"X": x_seat, "Y": y_seat}, partial=False)
            pruned_branches += 1
            steps.append({
                "step_index": len(steps) + 1,
                "action": "prune_y",
                "positions": {"X": x_seat, "Y": y_seat},
                "failed_rule": failed,
                "message": f"Gagal (X={x_seat}, Y={y_seat}): aturan #{failed} tidak terpenuhi",
            })

    return {
        "algorithm": "dfs",
        "solution": None,
        "steps": steps,
        "nodes_visited": nodes_visited,
        "pruned_branches": pruned_branches,
    }


def _run_bfs(puzzle):
    free = free_seats(puzzle["known"])
    steps = []
    nodes_visited = 0
    pruned_branches = 0

    valid_x_queue = []
    for x_seat in free:
        nodes_visited += 1
        steps.append({
            "step_index": len(steps) + 1,
            "action": "try_x",
            "positions": {"X": x_seat, "Y": None},
            "failed_rule": None,
            "message": f"[Level 1] Antre & uji X={x_seat}",
        })

        partial_failed = first_failed_rule(puzzle, {"X": x_seat}, partial=True)
        if partial_failed is not None:
            pruned_branches += 1
            steps.append({
                "step_index": len(steps) + 1,
                "action": "prune_x",
                "positions": {"X": x_seat, "Y": None},
                "failed_rule": partial_failed,
                "message": f"[Level 1] Pangkas X={x_seat}: aturan #{partial_failed} dilanggar",
            })
        else:
            valid_x_queue.append(x_seat)
            steps.append({
                "step_index": len(steps) + 1,
                "action": "accept_x",
                "positions": {"X": x_seat, "Y": None},
                "failed_rule": None,
                "message": f"[Level 1] X={x_seat} masuk antrean BFS ({len(valid_x_queue)})",
            })

    for x_seat in valid_x_queue:
        for y_seat in free:
            if y_seat == x_seat:
                continue
            nodes_visited += 1
            steps.append({
                "step_index": len(steps) + 1,
                "action": "try_y",
                "positions": {"X": x_seat, "Y": y_seat},
                "failed_rule": None,
                "message": f"[Level 2] Dequeue X={x_seat}, uji Y={y_seat}",
            })

            if all_rules_pass(puzzle, {"X": x_seat, "Y": y_seat}):
                steps.append({
                    "step_index": len(steps) + 1,
                    "action": "solved",
                    "positions": {"X": x_seat, "Y": y_seat},
                    "failed_rule": None,
                    "message": f"Solusi BFS ditemukan: X={x_seat}, Y={y_seat}",
                })
                return {
                    "algorithm": "bfs",
                    "solution": {"X": x_seat, "Y": y_seat},
                    "steps": steps,
                    "nodes_visited": nodes_visited,
                    "pruned_branches": pruned_branches,
                }

            failed = first_failed_rule(puzzle, {"X": x_seat, "Y": y_seat}, partial=False)
            pruned_branches += 1
            steps.append({
                "step_index": len(steps) + 1,
                "action": "prune_y",
                "positions": {"X": x_seat, "Y": y_seat},
                "failed_rule": failed,
                "message": f"Gagal (X={x_seat}, Y={y_seat}): aturan #{failed} tidak terpenuhi",
            })

    return {
        "algorithm": "bfs",
        "solution": None,
        "steps": steps,
        "nodes_visited": nodes_visited,
        "pruned_branches": pruned_branches,
    }


def _run_best_first(puzzle, algorithm):
    free = free_seats(puzzle["known"])
    steps = []
    nodes_visited = 0
    pruned_branches = 0
    seq = 0

    def score_for(g, h):
        if algorithm == "dijkstra":
            return g
        if algorithm == "greedy":
            return h
        return g + h

    frontier = []
    for x_seat in free:
        pos = {"X": x_seat, "Y": None}
        g = path_cost(pos)
        h = compute_heuristic(puzzle, pos)
        frontier.append({
            "positions": pos,
            "depth": 1,
            "g": g,
            "h": h,
            "f": score_for(g, h),
            "order": seq,
        })
        seq += 1

    while frontier:
        best_idx = min(
            range(len(frontier)),
            key=lambda idx: (frontier[idx]["f"], frontier[idx]["order"]),
        )
        current = frontier.pop(best_idx)
        nodes_visited += 1
        pos = current["positions"]

        if current["depth"] == 1 and pos.get("X"):
            x_seat = pos["X"]
            steps.append({
                "step_index": len(steps) + 1,
                "action": "try_x",
                "positions": pos,
                "failed_rule": None,
                "g_score": current["g"],
                "h_score": current["h"],
                "f_score": current["f"],
                "message": f"Ekspansi X={x_seat} (g={current['g']}, h={current['h']}, f={current['f']})",
            })

            partial_failed = first_failed_rule(puzzle, pos, partial=True)
            if partial_failed is not None:
                pruned_branches += 1
                steps.append({
                    "step_index": len(steps) + 1,
                    "action": "prune_x",
                    "positions": pos,
                    "failed_rule": partial_failed,
                    "g_score": current["g"],
                    "h_score": current["h"],
                    "f_score": current["f"],
                    "message": f"Pangkas X={x_seat}: melanggar aturan #{partial_failed}",
                })
                continue

            steps.append({
                "step_index": len(steps) + 1,
                "action": "accept_x",
                "positions": pos,
                "failed_rule": None,
                "g_score": current["g"],
                "h_score": current["h"],
                "f_score": current["f"],
                "message": f"X={x_seat} valid, masukkan cabang Y ke priority queue",
            })

            for y_seat in free:
                if y_seat == x_seat:
                    continue
                next_pos = {"X": x_seat, "Y": y_seat}
                g = path_cost(next_pos)
                h = compute_heuristic(puzzle, next_pos)
                frontier.append({
                    "positions": next_pos,
                    "depth": 2,
                    "g": g,
                    "h": h,
                    "f": score_for(g, h),
                    "order": seq,
                })
                seq += 1

        elif current["depth"] == 2 and pos.get("X") and pos.get("Y"):
            x_seat = pos["X"]
            y_seat = pos["Y"]
            steps.append({
                "step_index": len(steps) + 1,
                "action": "try_y",
                "positions": pos,
                "failed_rule": None,
                "g_score": current["g"],
                "h_score": current["h"],
                "f_score": current["f"],
                "message": f"Uji X={x_seat}, Y={y_seat} (g={current['g']}, h={current['h']}, f={current['f']})",
            })

            if all_rules_pass(puzzle, pos):
                steps.append({
                    "step_index": len(steps) + 1,
                    "action": "solved",
                    "positions": pos,
                    "failed_rule": None,
                    "g_score": current["g"],
                    "h_score": 0,
                    "f_score": current["g"],
                    "message": f"Solusi {algorithm.upper()} ditemukan: X={x_seat}, Y={y_seat}",
                })
                return {
                    "algorithm": algorithm,
                    "solution": {"X": x_seat, "Y": y_seat},
                    "steps": steps,
                    "nodes_visited": nodes_visited,
                    "pruned_branches": pruned_branches,
                }

            failed = first_failed_rule(puzzle, pos, partial=False)
            pruned_branches += 1
            steps.append({
                "step_index": len(steps) + 1,
                "action": "prune_y",
                "positions": pos,
                "failed_rule": failed,
                "g_score": current["g"],
                "h_score": current["h"],
                "f_score": current["f"],
                "message": f"Gagal (X={x_seat}, Y={y_seat}): aturan #{failed} tidak terpenuhi",
            })

    return {
        "algorithm": algorithm,
        "solution": None,
        "steps": steps,
        "nodes_visited": nodes_visited,
        "pruned_branches": pruned_branches,
    }


def solve_puzzle_with_trace(puzzle, algorithm="dfs"):
    if algorithm == "dfs":
        return _run_dfs(puzzle)
    if algorithm == "bfs":
        return _run_bfs(puzzle)
    if algorithm in ("dijkstra", "greedy", "astar"):
        return _run_best_first(puzzle, algorithm)
    raise ValueError(f"Algoritma tidak dikenal: {algorithm!r}")
