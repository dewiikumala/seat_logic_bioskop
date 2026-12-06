
import streamlit as st
from game.puzzles import PUZZLE_IDS, get_puzzle
from game.random_puzzles import generate_puzzle
from modes.player_mode import render_player_mode, reset_player_state
from styles import apply_styles

st.set_page_config(page_title="Seat Logic Bioskop", page_icon="🎬", layout="wide", initial_sidebar_state="collapsed")
apply_styles()

if "puzzle_id" not in st.session_state:
    st.session_state.puzzle_id = 1
if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = "Player Mode"

def change_puzzle(number):
    if st.session_state.puzzle_id != number:
        st.session_state.puzzle_id = number
        reset_player_state()

def change_mode(mode):
    st.session_state.selected_mode = mode

def new_random_puzzle():
    previous = st.session_state.get("random_puzzle")
    puzzle = generate_puzzle()
    while previous is not None and puzzle["known"] == previous["known"]:
        puzzle = generate_puzzle()
    st.session_state.random_puzzle = puzzle
    st.session_state.puzzle_id = "random"
    reset_player_state()

st.title("🎬 Seat Logic Bioskop")

cols = st.columns(5)
for col, number in zip(cols, PUZZLE_IDS):
    with col:
        st.button(f"Soal {number}", key=f"puzzle_{number}", use_container_width=True,
                  type="primary" if st.session_state.puzzle_id == number else "secondary",
                  on_click=change_puzzle, args=(number,))

is_random = st.session_state.puzzle_id == "random"
st.button("Acak Lagi" if is_random else "Soal Acak", key="puzzle_random",
          type="primary" if is_random else "secondary", on_click=new_random_puzzle)

col1, col2, _ = st.columns([1, 1.25, 3])
with col1:
    st.button("🎮 Player Mode", key="mode_player", use_container_width=True,
              type="primary" if st.session_state.selected_mode == "Player Mode" else "secondary",
              on_click=change_mode, args=("Player Mode",))
with col2:
    st.button("🧠 AI Solver Mode", key="mode_ai", use_container_width=True,
              type="primary" if st.session_state.selected_mode == "AI Solver Mode" else "secondary",
              on_click=change_mode, args=("AI Solver Mode",))

if is_random:
    puzzle = st.session_state.random_puzzle
    puzzle_title = "Soal Acak"
else:
    puzzle = get_puzzle(st.session_state.puzzle_id)
    puzzle_title = f"Soal {st.session_state.puzzle_id}"
if st.session_state.selected_mode == "Player Mode":
    render_player_mode(puzzle, puzzle_title)
else:
    try:
        from modes.ai_solver_mode import render_ai_solver_mode
    except ModuleNotFoundError as exc:
        if exc.name != "modes.ai_solver_mode":
            raise
        st.info("AI Solver Mode menunggu integrasi dari Anggota 4.")
    else:
        render_ai_solver_mode(puzzle)
