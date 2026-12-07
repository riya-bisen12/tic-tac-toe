import random
import streamlit as st

st.set_page_config(page_title="Tic-Tac-Toe", page_icon="❌", layout="centered")

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
    (0, 4, 8), (2, 4, 6),             # Diagonals
]

# Initialize game state
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
if "turn" not in st.session_state:
    st.session_state.turn = "X"
if "winner" not in st.session_state:
    st.session_state.winner = None
if "win_line" not in st.session_state:
    st.session_state.win_line = []
if "scores" not in st.session_state:
    st.session_state.scores = {"X": 0, "O": 0, "Draws": 0}
if "mode" not in st.session_state:
    st.session_state.mode = "vs Computer"

def check_winner(board):
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], [a, b, c]
    if "" not in board:
        return "Draw", []
    return None, []

def computer_move():
    board = st.session_state.board
    empty = [i for i, val in enumerate(board) if val == ""]
    if not empty:
        return

    # 1. Try to win immediately
    for idx in empty:
        test = board[:]
        test[idx] = "O"
        if check_winner(test)[0] == "O":
            board[idx] = "O"
            return

    # 2. Block player X from winning next turn
    for idx in empty:
        test = board[:]
        test[idx] = "X"
        if check_winner(test)[0] == "X":
            board[idx] = "O"
            return

    # 3. Take center if free, else random corner/side
    if 4 in empty:
        board[4] = "O"
    else:
        board[random.choice(empty)] = "O"

def make_move(idx: int):
    if st.session_state.winner or st.session_state.board[idx] != "":
        return

    st.session_state.board[idx] = st.session_state.turn
    winner, line = check_winner(st.session_state.board)

    if winner:
        st.session_state.winner = winner
        st.session_state.win_line = line
        if winner == "Draw":
            st.session_state.scores["Draws"] += 1
        else:
            st.session_state.scores[winner] += 1
        return

    if st.session_state.mode == "vs Computer":
        computer_move()
        winner, line = check_winner(st.session_state.board)
        if winner:
            st.session_state.winner = winner
            st.session_state.win_line = line
            if winner == "Draw":
                st.session_state.scores["Draws"] += 1
            else:
                st.session_state.scores[winner] += 1
    else:
        st.session_state.turn = "O" if st.session_state.turn == "X" else "X"

def new_round():
    st.session_state.board = [""] * 9
    st.session_state.turn = "X"
    st.session_state.winner = None
    st.session_state.win_line = []

def reset_all():
    new_round()
    st.session_state.scores = {"X": 0, "O": 0, "Draws": 0}

# --- UI Layout ---
st.title("❌⭕ Tic-Tac-Toe")

mode = st.radio(
    "Game Mode",
    ["vs Computer", "2 Players (Pass & Play)"],
    horizontal=True,
    index=0 if st.session_state.mode == "vs Computer" else 1,
)
if mode != st.session_state.mode:
    st.session_state.mode = mode
    reset_all()
    st.rerun()

# Scoreboard
p2_label = "Computer (O)" if st.session_state.mode == "vs Computer" else "Player O"
c1, c2, c3 = st.columns(3)
c1.metric("Player X", st.session_state.scores["X"])
c2.metric("Draws", st.session_state.scores["Draws"])
c3.metric(p2_label, st.session_state.scores["O"])

st.divider()

# Status Banner
if st.session_state.winner == "Draw":
    st.info("🤝 It's a Draw!")
elif st.session_state.winner:
    winner_name = (
        "Computer (O)"
        if (st.session_state.mode == "vs Computer" and st.session_state.winner == "O")
        else f"Player {st.session_state.winner}"
    )
    st.success(f"🏆 {winner_name} Wins!")
else:
    st.write(f"**Current Turn:** Player **{st.session_state.turn}**")

# 3x3 Interactive Grid
SYMBOLS = {"X": "❌", "O": "⭕", "": " "}
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        idx = row * 3 + col
        cell = st.session_state.board[idx]
        label = SYMBOLS[cell]
        btn_type = "primary" if idx in st.session_state.win_line else "secondary"
        cols[col].button(
            label,
            key=f"cell_{idx}",
            use_container_width=True,
            type=btn_type,
            disabled=(cell != "" or st.session_state.winner is not None),
            on_click=make_move,
            args=(idx,),
        )

st.write("")
b1, b2 = st.columns(2)
b1.button("▶️ Next Round", use_container_width=True, on_click=new_round)
b2.button("🔄 Reset All Scores", use_container_width=True, on_click=reset_all)