import streamlit as st
from game.board import ALL_SEATS

def apply_styles():
    st.markdown("""
    <style>
    .stApp {background:#F3F7FF;color:#102D50;color-scheme:light;}
    .block-container {max-width:1450px;padding-top:25px;padding-bottom:35px;}
    h1,h2,h3 {color:#102D50;}
    h1 {font-size:39px!important;font-weight:800!important;margin-bottom:12px!important;}
    div.stButton > button {
        border-radius:11px!important;
        font-weight:600!important;
        min-height:42px;
        transition:background .15s ease;
    }
    div.stButton > button[kind="primary"] {
        background:#D23D52!important;
        border-color:#D23D52!important;
        color:white!important;
    }
    div.stButton > button[kind="secondary"] {
        background:#E5EDF8!important;
        border:1px solid #C8D7EC!important;
        color:#17365B!important;
    }
    div.stButton > button p {color:inherit!important;}
    .st-key-board_panel,.st-key-side_panel {
        background:white!important;
        border:1px solid #CBD9EC;
        border-radius:19px;
        padding:22px;
        min-height:695px;
    }
    .cinema-screen {
        width:100%;box-sizing:border-box;
        background:#324F73;color:white!important;
        border-radius:11px;text-align:center;
        padding:12px;font-weight:800;
        font-size:16px;letter-spacing:3px;
        margin-bottom:20px;
        box-shadow:0 4px 10px #193B5925;
    }
    .row-label {
        font-size:15px;font-weight:800;
        color:#536983;text-align:center;
    }
    .st-key-board_panel [class*="st-key-seat_"] button {
        height:76px!important;
        min-height:76px!important;
        width:100%!important;
        background:#E6EEF9!important;
        border:1px solid #CBD9EC!important;
        border-radius:12px!important;
        position:relative!important;
        padding:0!important;
        display:flex!important;
        align-items:center!important;
        justify-content:center!important;
        overflow:hidden!important;
        box-shadow:none!important;
    }
    .st-key-board_panel [class*="st-key-seat_"] button p {
        font-size:0!important;
        line-height:0!important;
        opacity:0!important;
    }
    .st-key-board_panel [class*="st-key-seat_"] button::before {
        position:absolute!important;
        top:9px!important;left:0!important;right:0!important;
        text-align:center!important;
        font-size:28px!important;
        font-weight:800!important;
        line-height:1.1!important;
        color:white!important;
        pointer-events:none!important;
    }
    .st-key-board_panel [class*="st-key-seat_"] button::after {
        position:absolute!important;
        display:flex!important;
        align-items:center!important;
        justify-content:center!important;
        text-align:center!important;
        font-size:20px!important;
        font-weight:600!important;
        line-height:1!important;
        pointer-events:none!important;
    }
    .st-key-board_panel [class*="st-key-seat_"] button:disabled {
        opacity:1!important;
        cursor:not-allowed!important;
    }
    .board-legend {
        display:flex;flex-wrap:wrap;gap:14px;
        margin-top:15px;font-size:13px;color:#536983;
    }
    .puzzle-title {
        font-size:24px!important;font-weight:800!important;
        margin:0 0 12px!important;color:#102D50!important;
    }
    .clue-heading {
        font-weight:700;font-size:15px;
        color:#102D50;margin-bottom:8px;
    }
    .answer-title {
        font-size:23px!important;font-weight:800!important;
        margin:8px 0 15px!important;
    }
    .selection-info {
        color:#71839D;font-size:14px;
        padding:12px 0 15px;
    }
    .st-key-side_panel hr {margin:24px 0!important;}
    .stAlert {border-radius:12px;}
    @media(max-width:900px) {
        .st-key-board_panel,.st-key-side_panel {min-height:0;padding:12px;}
        .st-key-board_panel [class*="st-key-seat_"] button {
            height:58px!important;min-height:58px!important;
        }
        .st-key-board_panel [class*="st-key-seat_"] button::before {font-size:23px!important;top:5px!important;}
        h1 {font-size:30px!important;}
    }

    /* Feedback benar */
    .st-key-player_feedback_success {
        background: #E8F7EF !important;
        border: 1px solid #B7E4CC !important;
        border-radius: 12px !important;
        padding: 14px 16px !important;
    }
    .st-key-player_feedback_success p {
        color: #18794E !important;
        font-weight: 600 !important;
        margin: 0 !important;
    }

    /* Feedback salah */
    .st-key-player_feedback_error {
        background: #FDECEF !important;
        border: 1px solid #F3BAC4 !important;
        border-radius: 12px !important;
        padding: 14px 16px !important;
    }
    .st-key-player_feedback_error p {
        color: #B42340 !important;
        font-weight: 600 !important;
        margin: 0 !important;
    }

    </style>
    """, unsafe_allow_html=True)

def apply_board_styles(known, assignments):
    known_by_seat = {seat: name for name, seat in known.items()}
    selected_by_seat = {seat: name for name, seat in assignments.items() if seat}
    css = []

    for seat in ALL_SEATS:
        selector = f'.st-key-board_panel [class*="st-key-seat_{seat}"] div.stButton > button'
        person = known_by_seat.get(seat) or selected_by_seat.get(seat)

        if person:
            color = "#657993" if seat in known_by_seat else "#2875DF" if person == "X" else "#19A67E"
            css.append(f"""
            {selector} {{
                background-color:{color}!important;
                border:1px solid {color}!important;
                color:white!important;
                opacity:1!important;
            }}
            {selector}::before {{
                content:"{person}"!important;
                display:block!important;
                color:white!important;
            }}
            {selector}::after {{
                content:"{seat}"!important;
                inset:auto 0 9px 0!important;
                font-size:15px!important;
                color:white!important;
            }}
            """)
        else:
            css.append(f"""
            {selector} {{
                background-color:#E6EEF9!important;
                border-color:#CBD9EC!important;
            }}
            {selector}::before {{
                content:none!important;
                display:none!important;
            }}
            {selector}::after {{
                content:"{seat}"!important;
                inset:0!important;
                font-size:20px!important;
                color:#17365B!important;
            }}
            """)
    st.markdown("<style>" + "\n".join(css) + "</style>", unsafe_allow_html=True)

