from itertools import combinations
from random import choice, sample, shuffle

from game.board import ALL_SEATS, seat_to_pos
from game.rules import count_solutions, evaluate_rule


def generate_puzzle():
    x, y = sample(ALL_SEATS, 2)
    solution = {"X": x, "Y": y}
    vacant = [seat for seat in ALL_SEATS if seat not in solution.values()]

    # A fixed person in each solution row makes both seats identifiable
    # through row and column clues, even after other clues are removed.
    anchors = [choice([seat for seat in vacant if seat[0] == row])
               for row in dict.fromkeys((x[0], y[0]))]
    extra = sample([seat for seat in vacant if seat not in anchors], 3 - len(anchors))
    known = dict(zip("ABC", anchors + extra))
    positions = {**solution, **known}

    candidates = []
    for person, seat in solution.items():
        column = seat_to_pos(seat)[1]
        candidates.append((("column_equal", person, column), f"{person} duduk di kolom {column}."))
        candidates.append((("no_one_behind", person), f"Tidak ada penonton di belakang {person} pada kolom yang sama."))

    for a, b in combinations(positions, 2):
        if a not in solution and b not in solution:
            continue
        candidates.extend([
            (("same_row", a, b), f"{a} dan {b} duduk pada baris yang sama."),
            (("same_col", a, b), f"{a} dan {b} duduk pada kolom yang sama."),
            (("one_empty_between", a, b), f"{a} dan {b} sebaris, terpisah tepat satu kursi yang kosong."),
            (("column_right_of", a, b), f"Kolom {a} berada di sebelah kanan kolom {b}."),
            (("column_right_of", b, a), f"Kolom {b} berada di sebelah kanan kolom {a}."),
        ])

    clues = [(check, text) for check, text in candidates if evaluate_rule(check, positions)]
    shuffle(clues)
    # Drop a clue only if the remaining clues still identify the chosen solution.
    for index in range(len(clues) - 1, -1, -1):
        remaining = clues[:index] + clues[index + 1:]
        trial = {"known": known, "checks": [check for check, _ in remaining]}
        if count_solutions(trial) == [solution]:
            clues = remaining

    return {
        "known": known,
        "rules": [text for _, text in clues],
        "checks": [check for check, _ in clues],
        "solution": solution,
        "explanation": f"X = {x} dan Y = {y} adalah satu-satunya pasangan yang memenuhi semua petunjuk.",
    }
