"""
rules.py — Rule Engine untuk Player Mode & AI DFS Solver.
"""

from game.board import is_valid_seat, seat_to_pos, free_seats, pos_to_seat

DEFER = None

FEEDBACK_BENAR = "Selamat, jawaban kamu benar!"
FEEDBACK_SALAH = "Jawaban salah. Aturan nomor {n} tidak terpenuhi. Silakan coba lagi!"


def _people_in(rule):
    kind = rule[0]
    if kind in (
        "offset",
        "same_row",
        "same_col",
        "column_right_of",
        "one_empty_between",
        "front_not_adjacent",
    ):
        return [rule[1], rule[2]]
    if kind in ("column_equal", "row_at_least", "no_one_behind"):
        return [rule[1]]
    if kind in ("between_vertical", "equal_row_distance"):
        return [rule[1], rule[2], rule[3]]
    raise ValueError(f"Jenis aturan tidak dikenal: {kind!r}")


def evaluate_rule(rule, positions):
    if any(name not in positions or not positions[name] for name in _people_in(rule)):
        return DEFER

    a = seat_to_pos(positions[rule[1]])
    kind = rule[0]

    if kind == "offset":
        b = seat_to_pos(positions[rule[2]])
        return a == (b[0] + rule[3], b[1] + rule[4])

    if kind == "same_row":
        return a[0] == seat_to_pos(positions[rule[2]])[0]

    if kind == "same_col":
        return a[1] == seat_to_pos(positions[rule[2]])[1]

    if kind == "column_right_of":
        return a[1] > seat_to_pos(positions[rule[2]])[1]

    if kind == "column_equal":
        return a[1] == rule[2]

    if kind == "between_vertical":
        b = seat_to_pos(positions[rule[2]])
        c = seat_to_pos(positions[rule[3]])
        return a[1] == b[1] == c[1] and min(b[0], c[0]) < a[0] < max(b[0], c[0])

    if kind == "one_empty_between":
        b = seat_to_pos(positions[rule[2]])
        if a[0] != b[0] or abs(a[1] - b[1]) != 2:
            return False
        middle = pos_to_seat(a[0], (a[1] + b[1]) // 2)
        return middle not in positions.values()

    if kind == "no_one_behind":
        for name, seat in positions.items():
            if name == rule[1] or not seat:
                continue
            r, c = seat_to_pos(seat)
            if c == a[1] and r > a[0]:
                return False
        return True

    if kind == "front_not_adjacent":
        b = seat_to_pos(positions[rule[2]])
        return a[1] == b[1] and a[0] < b[0] - 1

    if kind == "row_at_least":
        return a[0] >= rule[2]

    if kind == "equal_row_distance":
        b = seat_to_pos(positions[rule[2]])
        c = seat_to_pos(positions[rule[3]])
        return abs(a[0] - b[0]) == abs(a[0] - c[0])

    raise ValueError(f"Jenis aturan tidak dikenal: {kind!r}")


def rule_statuses(puzzle, assignment):
    positions = {**puzzle["known"], **{k: v for k, v in assignment.items() if v}}
    statuses = []
    for rule in puzzle["checks"]:
        state = evaluate_rule(rule, positions)
        if state is True:
            statuses.append("pass")
        elif state is False:
            statuses.append("fail")
        else:
            statuses.append("pending")
    return statuses


def first_failed_rule(puzzle, assignment, partial=False):
    positions = {**puzzle["known"], **{k: v for k, v in assignment.items() if v}}
    for i, rule in enumerate(puzzle["checks"], start=1):
        state = evaluate_rule(rule, positions)
        if state is DEFER:
            if partial:
                continue
            return i
        if state is False:
            return i
    return None


def partial_rules_valid(puzzle, assignment):
    return first_failed_rule(puzzle, assignment, partial=True) is None


def all_rules_pass(puzzle, assignment):
    return first_failed_rule(puzzle, assignment, partial=False) is None


def placement_error(puzzle, assignment):
    for name in ("X", "Y"):
        seat = assignment.get(name)
        if seat is None:
            continue
        if not is_valid_seat(seat):
            return f"Kursi {name} ({seat!r}) berada di luar denah."
        if seat in puzzle["known"].values():
            return f"Kursi {seat} sudah ditempati penonton lain."
    if assignment.get("X") and assignment.get("X") == assignment.get("Y"):
        return "X dan Y tidak boleh menempati kursi yang sama."
    return None


def evaluate_player_answer(puzzle, user_x, user_y):
    assignment = {"X": user_x, "Y": user_y}
    error = placement_error(puzzle, assignment)
    if error:
        return False, error, None
    failed = first_failed_rule(puzzle, assignment)
    if failed is None:
        return True, FEEDBACK_BENAR, None
    return False, FEEDBACK_SALAH.format(n=failed), failed


def count_solutions(puzzle):
    free = free_seats(puzzle["known"])
    found = []
    for x in free:
        for y in free:
            if x != y and all_rules_pass(puzzle, {"X": x, "Y": y}):
                found.append({"X": x, "Y": y})
    return found
