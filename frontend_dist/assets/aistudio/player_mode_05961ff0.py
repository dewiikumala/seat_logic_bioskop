import streamlit as st
from game.board import ROW_LABELS, COLS, free_seats
from game.rules import evaluate_player_answer
from styles import apply_board_styles

def init_player_state():
    if "selected_person" not in st.session_state:
        st.session_state.selected_person = "X"
    if "player_positions" not in st.session_state:
        st.session_state.player_positions = {"X": None, "Y": None}
    if "player_feedback" not in st.session_state:
        st.session_state.player_feedback = None
    if "player_correct" not in st.session_state:
        st.session_state.player_correct = None

def reset_player_state():
    st.session_state.selected_person = "X"
    st.session_state.player_positions = {"X": None, "Y": None}
    st.session_state.player_feedback = None
    st.session_state.player_correct = None

def select_person(person):
    if person in ("X", "Y"):
        st.session_state.selected_person = person

def assign_seat(seat, puzzle):
    if seat not in free_seats(puzzle["known"]):
        return
    person = st.session_state.selected_person
    other = "Y" if person == "X" else "X"
    positions = st.session_state.player_positions
    if positions[person] == seat:
        positions[person] = None
    else:
        if positions[other] == seat:
            positions[other] = None
        positions[person] = seat
    st.session_state.player_feedback = None
    st.session_state.player_correct = None

def submit_answer(puzzle):
    positions = st.session_state.player_positions
    if not all(positions.values()):
        return
    correct, message = evaluate_player_answer(puzzle, positions["X"], positions["Y"])
    st.session_state.player_correct = correct
    st.session_state.player_feedback = message

def render_seat_grid(puzzle):
    known = puzzle["known"]
    positions = st.session_state.player_positions
    known_by_seat = {seat: name for name, seat in known.items()}
    chosen_by_seat = {seat: name for name, seat in positions.items() if seat}
    available = set(free_seats(known))
    apply_board_styles(known, positions)

    with st.container(key="board_panel"):
        st.markdown('<div class="cinema-screen">LAYAR BIOSKOP</div>', unsafe_allow_html=True)
        for row in ROW_LABELS:
            cols = st.columns([0.2, 1, 1, 1, 1], gap="small", vertical_alignment="center")
            with cols[0]:
                st.markdown(f'<div class="row-label">{row}</div>', unsafe_allow_html=True)
            for index, column in enumerate(COLS):
                seat = f"{row}{column}"
                with cols[index + 1]:
                    st.button(seat, key=f"seat_{seat}", use_container_width=True,
                              disabled=seat not in available,
                              on_click=assign_seat, args=(seat, puzzle))

        st.markdown("""
        <div class="board-legend">
            <span>▪ Known State</span>
            <span>🔵 X</span>
            <span>🟢 Y</span>
            <span>▫ Kosong</span>
        </div>
        """, unsafe_allow_html=True)
        st.caption("Klik kursi kosong untuk menempatkan X atau Y. Gunakan tombol Pilih X/Y untuk berganti penonton.")

def render_clues(puzzle, puzzle_title):
    st.markdown(f'<h3 class="puzzle-title">{puzzle_title}</h3>', unsafe_allow_html=True)
    st.markdown('<div class="clue-heading">Petunjuk:</div>', unsafe_allow_html=True)
    for number, clue in enumerate(puzzle["rules"], start=1):
        st.markdown(f"{number}. {clue}")

def render_player_controls(puzzle):
    st.markdown('<h3 class="answer-title">Jawaban pemain</h3>', unsafe_allow_html=True)
    col_x, col_y = st.columns([1, 1], gap="small")
    with col_x:
        st.button("Pilih X", key="choose_x", use_container_width=True,
                  type="primary" if st.session_state.selected_person == "X" else "secondary",
                  on_click=select_person, args=("X",))
    with col_y:
        st.button("Pilih Y", key="choose_y", use_container_width=True,
                  type="primary" if st.session_state.selected_person == "Y" else "secondary",
                  on_click=select_person, args=("Y",))

    positions = st.session_state.player_positions
    x = positions["X"] or "belum dipilih"
    y = positions["Y"] or "belum dipilih"
    st.markdown(f'<div class="selection-info">X: {x} · Y: {y}</div>', unsafe_allow_html=True)

    col_submit, col_reset = st.columns(2, gap="small")
    with col_submit:
        st.button("Periksa Jawaban", key="submit_player", type="primary",
                  use_container_width=True, disabled=not all(positions.values()),
                  on_click=submit_answer, args=(puzzle,))
    with col_reset:
        st.button("Ulangi Pilihan", key="reset_player", use_container_width=True,
                  on_click=reset_player_state)

    # if st.session_state.player_feedback is not None:
    #     if st.session_state.player_correct:
    #         st.success(st.session_state.player_feedback)
    #     else:
    #         st.error(st.session_state.player_feedback)



    if st.session_state.player_feedback is not None:
        status = "success" if st.session_state.player_correct else "error"
        with st.container(key=f"player_feedback_{status}"):
            st.write(st.session_state.player_feedback)



def render_player_mode(puzzle, puzzle_title):
    init_player_state()
    left, right = st.columns([1.08, 1], gap="large")
    with left:
        render_seat_grid(puzzle)
    with right:
        with st.container(key="side_panel"):
            render_clues(puzzle, puzzle_title)
            st.divider()
            render_player_controls(puzzle)
