"""
puzzles.py — Lima soal tetap (data statis, TASK A).

Isi diambil APA ADANYA dari seat_logic_bioskop.html (known, rules, checks,
solution, explanation).  Tidak ada Random Puzzle Generator.

Format `checks` (satu entri = satu petunjuk, urutannya sama dengan `rules`):
    ("offset", subjek, referensi, delta_baris, delta_kolom)
    ("same_row", a, b)             ("same_col", a, b)
    ("column_right_of", a, b)      ("column_equal", a, nomor_kolom)
    ("between_vertical", a, b, c)  ("one_empty_between", a, b)
    ("no_one_behind", a)           ("front_not_adjacent", a, b)
    ("row_at_least", a, nomor_baris)
    ("equal_row_distance", a, b, c)
"""

PUZZLES = {
    1: {
        "known": {"A": "B2", "B": "D4", "C": "E1"},
        "rules": [
            "X duduk tepat 2 baris di belakang A.",
            "Y berada pada baris yang sama dengan A secara horizontal.",
            "Kolom Y berada di sebelah kanan kolom X, tidak harus pada baris yang sama.",
            "Y berada di kolom paling kanan.",
        ],
        "checks": [
            ("offset", "X", "A", 2, 0),
            ("same_row", "Y", "A"),
            ("column_right_of", "Y", "X"),
            ("column_equal", "Y", 4),
        ],
        "solution": {"X": "D2", "Y": "B4"},
        "explanation": "X = D2 (dua baris di belakang A pada B2); Y = B4 (sebaris A, di kolom paling kanan dan kolomnya di kanan X).",
    },
    2: {
        "known": {"A": "C1", "B": "A4", "C": "E3"},
        "rules": [
            "X berada pada baris yang sama dengan A secara horizontal.",
            "X dan Y berada pada kolom yang sama secara vertikal.",
            "Y berada di antara X dan C secara vertikal.",
            "Terdapat tepat satu kursi kosong di antara A dan X.",
        ],
        "checks": [
            ("same_row", "X", "A"),
            ("same_col", "X", "Y"),
            ("between_vertical", "Y", "X", "C"),
            ("one_empty_between", "A", "X"),
        ],
        "solution": {"X": "C3", "Y": "D3"},
        "explanation": "X = C3, karena sebaris A dengan satu kursi kosong di antara mereka; Y = D3, di antara X dan C pada E3.",
    },
    3: {
        "known": {"A": "B4", "B": "E1", "C": "C2", "D": "A3"},
        "rules": [
            "X duduk tepat 2 baris di belakang A.",
            "X dan Y berada pada baris yang sama secara horizontal.",
            "X tidak membelakangi siapa pun (tidak ada penonton lain di belakang X pada kolom yang sama).",
            "Y duduk tepat satu baris di depan B.",
        ],
        "checks": [
            ("offset", "X", "A", 2, 0),
            ("same_row", "X", "Y"),
            ("no_one_behind", "X"),
            ("offset", "Y", "B", -1, 0),
        ],
        "solution": {"X": "D4", "Y": "D1"},
        "explanation": "X = D4; tidak ada penonton di belakangnya pada kolom 4. Y = D1, tepat di depan B pada E1 dan sebaris X.",
    },
    4: {
        "known": {"A": "E2", "B": "A1", "C": "B4", "D": "D1"},
        "rules": [
            "X berada pada kolom yang sama dengan A.",
            "X berada di depan A, tetapi tidak tepat satu baris di depannya.",
            "Y duduk tepat 2 kursi di sebelah kanan X.",
            "Y tidak berada pada dua baris terdepan bioskop.",
        ],
        "checks": [
            ("same_col", "X", "A"),
            ("front_not_adjacent", "X", "A"),
            ("offset", "Y", "X", 0, 2),
            ("row_at_least", "Y", 3),
        ],
        "solution": {"X": "C2", "Y": "C4"},
        "explanation": "X = C2 berada pada kolom A dan lebih dari satu baris di depannya; Y = C4 tepat dua kursi di kanan X, bukan di dua baris terdepan.",
    },
    5: {
        "known": {"A": "A2", "B": "E4", "C": "B1", "D": "D3", "E": "C4"},
        "rules": [
            "Y berada pada baris yang sama dengan B secara horizontal.",
            "Y berada tepat 2 kursi di sebelah kiri B.",
            "X berada pada kolom yang sama dengan A secara vertikal.",
            "Jarak baris X terhadap A sama dengan jarak baris X terhadap Y.",
        ],
        "checks": [
            ("same_row", "Y", "B"),
            ("offset", "Y", "B", 0, -2),
            ("same_col", "X", "A"),
            ("equal_row_distance", "X", "A", "Y"),
        ],
        "solution": {"X": "C2", "Y": "E2"},
        "explanation": "Y = E2 karena berada dua kursi di kiri B pada E4. X = C2 karena se-kolom A dan jaraknya dua baris dari A serta Y.",
    },
}

PUZZLE_IDS = tuple(sorted(PUZZLES))      # (1, 2, 3, 4, 5)


def get_puzzle(number):
    """Ambil satu soal berdasarkan nomor (1-5)."""
    try:
        return PUZZLES[int(number)]
    except (KeyError, ValueError, TypeError):
        raise KeyError(f"Soal {number!r} tidak ada. Pilih salah satu dari {PUZZLE_IDS}.")
