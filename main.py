from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

from game.puzzles import PUZZLE_IDS, get_puzzle
from game.random_puzzles import generate_puzzle
from game.solver import SOLVER_ALGORITHMS, solve_puzzle_with_trace

st.set_page_config(
    page_title="Seat Logic Bioskop — Pixel Arcade",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    [data-testid="stHeader"],
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="stSidebar"],
    #MainMenu,
    footer {
        display: none !important;
    }
    html,
    body,
    .stApp,
    [data-testid="stApp"],
    [data-testid="stAppViewContainer"],
    .stAppViewContainer,
    [data-testid="stMain"],
    .stMain,
    section.main {
        margin: 0 !important;
        padding: 0 !important;
        width: 100% !important;
        max-width: 100% !important;
        overflow-x: hidden !important;
        background: #eae5f2 !important;
    }
    [data-testid="stMainBlockContainer"],
    .stMainBlockContainer,
    .block-container,
    [data-testid="stAppViewBlockContainer"] {
        max-width: 100% !important;
        width: 100% !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    [data-testid="stVerticalBlock"],
    [data-testid="stVerticalBlockBorderWrapper"],
    [data-testid="stElementContainer"],
    .element-container,
    [data-testid="stCustomComponentV1"],
    [data-testid="stIFrame"] {
        padding: 0 !important;
        margin: 0 !important;
        gap: 0 !important;
        width: 100% !important;
        max-width: 100% !important;
        border: none !important;
    }
    [data-testid="stElementContainer"]:has(style),
    .element-container:has(style) {
        display: none !important;
        height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    [data-testid="stCustomComponentV1"] iframe,
    [data-testid="stIFrame"] iframe,
    iframe[title*="seat_logic"] {
        width: 100% !important;
        min-width: 100% !important;
        max-width: 100% !important;
        min-height: 100vh !important;
        border: none !important;
        outline: none !important;
        margin: 0 !important;
        padding: 0 !important;
        display: block !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

FRONTEND_DIR = Path(__file__).resolve().parent / "frontend_dist"
_seat_logic_component = components.declare_component(
    "seat_logic_bioskop",
    path=str(FRONTEND_DIR),
)


def _format_puzzle(puzzle_id, title, raw):
    return {
        "id": puzzle_id,
        "title": title,
        "known": dict(raw["known"]),
        "rules": list(raw["rules"]),
        "checks": [list(c) for c in raw["checks"]],
        "solution": dict(raw["solution"]),
        "explanation": raw["explanation"],
    }


def _convert_trace(trace):
    steps = []
    for step in trace["steps"]:
        item = {
            "stepIndex": step["step_index"],
            "action": step["action"],
            "positions": dict(step["positions"]),
            "failedRuleNumber": step.get("failed_rule"),
            "message": step["message"],
        }
        if "g_score" in step:
            item["gScore"] = step["g_score"]
        if "h_score" in step:
            item["hScore"] = step["h_score"]
        if "f_score" in step:
            item["fScore"] = step["f_score"]
        steps.append(item)
    return {
        "algorithm": trace["algorithm"],
        "solution": trace["solution"],
        "steps": steps,
        "nodesVisited": trace["nodes_visited"],
        "prunedBranches": trace["pruned_branches"],
    }


@st.cache_data(show_spinner=False)
def build_game_payload(random_count=12):
    algo_ids = [a["id"] for a in SOLVER_ALGORITHMS]
    static_puzzles = {}
    solver_traces = {}

    for pid in PUZZLE_IDS:
        raw = get_puzzle(pid)
        static_puzzles[str(pid)] = _format_puzzle(pid, f"Soal {pid}", raw)
        solver_traces[f"static_{pid}"] = {
            algo: _convert_trace(solve_puzzle_with_trace(raw, algorithm=algo))
            for algo in algo_ids
        }

    random_pool = []
    seen_known = set()
    while len(random_pool) < random_count:
        raw = generate_puzzle()
        sig = tuple(sorted(raw["known"].items()))
        if sig in seen_known:
            continue
        seen_known.add(sig)
        idx = len(random_pool)
        random_pool.append(_format_puzzle("random", "Soal Acak", raw))
        solver_traces[f"random_{idx}"] = {
            algo: _convert_trace(solve_puzzle_with_trace(raw, algorithm=algo))
            for algo in algo_ids
        }

    return {
        "staticPuzzles": static_puzzles,
        "randomPool": random_pool,
        "solverTraces": solver_traces,
    }


payload = build_game_payload()

_seat_logic_component(
    staticPuzzles=payload["staticPuzzles"],
    randomPool=payload["randomPool"],
    solverTraces=payload["solverTraces"],
    key="seat_logic_app",
    default=None,
)
