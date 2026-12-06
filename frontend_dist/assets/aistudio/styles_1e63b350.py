import streamlit as st


def apply_styles():
    st.markdown("""
    <style>
    .stApp {
        --ink: #172439;
        --muted: #526078;
        --line: #e1d9cb;
        --paper: #fffcf6;
        --accent: #a33c32;
        --accent-hover: #842e27;
        --focus: #bd7a22;
        color: var(--ink);
        color-scheme: light;
        background:
            radial-gradient(ellipse at 50% 0%, #fffaf0 0%, transparent 58%),
            #eee7db;
    }

    [data-testid="stHeader"] { background: transparent; }
    .block-container {
        max-width: 1220px;
        padding: 4.5rem clamp(1rem, 4vw, 3rem) 3rem;
    }
    .stApp h1 {
        padding-top: 0;
        margin-bottom: .35rem;
        color: var(--ink);
        font: 700 clamp(2rem, 5vw, 3.65rem)/1.05 Georgia, serif;
        letter-spacing: -.04em;
        overflow-wrap: normal;
    }

    .stApp .stButton > button {
        min-height: 44px;
        padding: .55rem .75rem;
        border: 1px solid var(--line);
        border-radius: 10px;
        background: var(--paper);
        color: var(--ink);
        box-shadow: 0 2px 3px #34362e0b;
        transition: background-color .16s ease, border-color .16s ease, transform .16s ease;
    }
    .stApp .stButton > button p { color: inherit; font-weight: 650; }
    .stApp .stButton > button[kind="primary"] {
        border-color: var(--accent);
        background: var(--accent);
        color: #fffaf2;
    }
    .stApp .stButton > button:focus-visible {
        outline: 3px solid var(--focus);
        outline-offset: 3px;
    }
    .stApp .stButton > button:disabled {
        border-color: #e0d9ce;
        background: #ebe6dc;
        color: #645e57;
        cursor: not-allowed;
    }

    .st-key-puzzle_random .stButton > button[kind="secondary"] {
        border-color: #ce9d65;
        background: #f8e8d0;
        color: #663c1b;
    }
    .st-key-choose_x .stButton > button[kind="primary"] {
        border-color: #174983;
        background: #174983;
    }
    .st-key-choose_y .stButton > button[kind="primary"] {
        border-color: #12604f;
        background: #12604f;
    }

    .st-key-board_panel,
    .st-key-side_panel {
        padding: clamp(1rem, 2.5vw, 1.75rem);
        border: 1px solid var(--line);
        border-radius: 20px;
        box-shadow: 0 12px 32px #362a2010;
    }
    .st-key-board_panel {
        border-color: #26354b;
        background: radial-gradient(ellipse at 50% 0%, #2c3b53, #142033 66%);
        color: #eff4fa;
    }
    .st-key-side_panel {
        background: var(--paper);
        color: var(--ink);
    }

    .cinema-screen {
        position: relative;
        margin-bottom: .5rem;
        padding: .7rem .5rem;
        border: 1px solid #dfecfb;
        border-radius: 50% 50% 14px 14px / 18% 18% 14px 14px;
        background: linear-gradient(180deg, #f3f7fe, #c7d8ef);
        box-shadow: 0 8px 28px #9ebcf545;
        color: #233650;
        font-size: .72rem;
        font-weight: 800;
        letter-spacing: .21em;
        text-align: center;
    }
    .row-label {
        color: #bac8db;
        font-size: .81rem;
        font-weight: 750;
        text-align: center;
    }

    .st-key-board_panel [data-testid="stHorizontalBlock"] {
        display: grid;
        grid-template-columns: 1.25rem repeat(4, minmax(0, 1fr));
        align-items: center;
        gap: clamp(.35rem, 1vw, .75rem);
    }
    .st-key-board_panel [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        width: auto !important;
        min-width: 0 !important;
    }
    .st-key-board_panel [class*="st-key-seat_"] .stButton > button {
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: .2rem;
        width: 100%;
        height: clamp(52px, 6vw, 68px);
        min-height: 52px;
        padding: .25rem .1rem .45rem;
        border: 1px solid var(--seat-edge, #597088);
        border-radius: 13px 13px 8px 8px;
        background: var(--seat-tone, #24354b);
        box-shadow: inset 0 -4px 0 #060e1c50, 0 3px 7px #080f1b44;
        color: var(--seat-ink, #e0eaf7);
        opacity: 1;
    }
    .st-key-board_panel [class*="st-key-seat_"] .stButton > button::before {
        content: var(--seat-person, none);
        font-size: clamp(1rem, 3vw, 1.3rem);
        font-weight: 800;
        line-height: 1;
    }
    .st-key-board_panel [class*="st-key-seat_"] .stButton > button p {
        margin: 0;
        color: inherit;
        font-size: .8rem;
        line-height: 1.2;
        font-variant-numeric: tabular-nums;
    }

    .board-legend {
        display: flex;
        flex-wrap: wrap;
        gap: .4rem .55rem;
        margin-top: .1rem;
        color: #e7eef8;
        font-size: .75rem;
    }
    .board-legend span {
        padding: .25rem .55rem;
        border: 1px solid #53657f;
        border-radius: 999px;
        background: #26364c;
        line-height: 1.3;
    }
    .st-key-board_panel [data-testid="stCaptionContainer"] p { color: #c2cee0; }

    .st-key-side_panel .puzzle-title,
    .st-key-side_panel .answer-title {
        margin: 0;
        padding: 0;
        color: var(--ink);
        font: 700 clamp(1.45rem, 3vw, 2.05rem)/1.2 Georgia, serif;
    }
    .st-key-side_panel .answer-title { font-size: clamp(1.25rem, 2.5vw, 1.65rem); }
    .clue-heading {
        color: #813d2e;
        font-size: .78rem;
        font-weight: 800;
        letter-spacing: .09em;
        text-transform: uppercase;
    }
    .st-key-side_panel [data-testid="stMarkdownContainer"] ol {
        margin: 0;
        padding-inline-start: 1.4rem;
        color: #34435a;
    }
    .st-key-side_panel li { padding-inline-start: .2rem; }
    .st-key-side_panel li::marker { color: #943e33; font-weight: 800; }
    .st-key-side_panel hr {
        margin: .25rem 0 !important;
        border-color: var(--line);
    }
    .selection-info {
        padding: .65rem .8rem;
        border: 1px solid #e7dfd2;
        border-radius: 10px;
        background: #f4eee4;
        color: var(--muted);
        font-size: .875rem;
        font-weight: 600;
        font-variant-numeric: tabular-nums;
    }
    .stAlert { border-radius: 12px; }

    .st-key-player_feedback_success,
    .st-key-player_feedback_error {
        padding: .8rem .9rem;
        border: 1px solid var(--feedback-border);
        border-inline-start-width: 4px;
        border-radius: 10px;
        background: var(--feedback-bg);
    }
    .st-key-player_feedback_success {
        --feedback-border: #6da38c;
        --feedback-bg: #e9f5ee;
        --feedback-ink: #175840;
    }
    .st-key-player_feedback_error {
        --feedback-border: #bf766c;
        --feedback-bg: #fbece8;
        --feedback-ink: #87382e;
    }
    .st-key-player_feedback_success p,
    .st-key-player_feedback_error p {
        margin: 0;
        color: var(--feedback-ink);
        font-weight: 650;
    }

    @media (hover: hover) {
        .stApp .stButton > button[kind="secondary"]:enabled:hover {
            border-color: #ad7957;
            background: #f6ebdc;
            color: var(--ink);
        }
        .stApp .stButton > button[kind="primary"]:enabled:hover {
            border-color: var(--accent-hover);
            background: var(--accent-hover);
        }
        .st-key-choose_x .stButton > button[kind="primary"]:enabled:hover {
            border-color: #123963;
            background: #123963;
        }
        .st-key-choose_y .stButton > button[kind="primary"]:enabled:hover {
            border-color: #104d40;
            background: #104d40;
        }
        .st-key-board_panel [class*="st-key-seat_"] .stButton > button:enabled:hover {
            transform: translateY(-2px);
            border-color: #efc789;
            background: var(--seat-hover, #314967);
            color: var(--seat-ink, #e0eaf7);
        }
    }

    @media (max-width: 800px) {
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-board_panel) {
            flex-direction: column;
            gap: 1rem;
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-board_panel)
            > [data-testid="stColumn"] {
            width: 100% !important;
        }
    }
    @media (max-width: 600px) {
        .block-container { padding-top: 3.5rem; }
        .st-key-board_panel, .st-key-side_panel { border-radius: 16px; }
        .st-key-board_panel [data-testid="stHorizontalBlock"] {
            grid-template-columns: 1rem repeat(4, minmax(0, 1fr));
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-puzzle_1),
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-mode_player),
        .st-key-side_panel [data-testid="stHorizontalBlock"] {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: .45rem;
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-puzzle_1) {
            grid-template-columns: repeat(5, minmax(0, 1fr));
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-puzzle_1)
            .stButton > button {
            padding-inline: .1rem;
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-puzzle_1)
            .stButton > button p {
            font-size: .76rem;
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-mode_player)
            > [data-testid="stColumn"]:last-child {
            display: none;
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-puzzle_1)
            > [data-testid="stColumn"],
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-mode_player)
            > [data-testid="stColumn"],
        .st-key-side_panel [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
            width: auto !important;
            min-width: 0 !important;
        }
    }
    @media (prefers-reduced-motion: reduce) {
        .stApp .stButton > button { transition: none; }
        .st-key-board_panel [class*="st-key-seat_"] .stButton > button:enabled:hover {
            transform: none;
        }
    }
    </style>
    """, unsafe_allow_html=True)


def apply_board_styles(known, assignments):
    fixed_palette = ("#36465d", "#728095", "#36465d")
    player_palettes = {
        "X": ("#174983", "#8cbbff", "#1b579e"),
        "Y": ("#12604f", "#7ee2c2", "#167761"),
    }

    css = []
    for person, seat in {**known, **assignments}.items():
        if not seat:
            continue
        tone, edge, hover = player_palettes.get(person, fixed_palette)
        css.append(f"""
        .st-key-board_panel .st-key-seat_{seat} .stButton > button {{
            --seat-person: "{person}";
            --seat-tone: {tone};
            --seat-edge: {edge};
            --seat-hover: {hover};
            --seat-ink: #ffffff;
        }}
        """)
    st.markdown("<style>" + "\n".join(css) + "</style>", unsafe_allow_html=True)
