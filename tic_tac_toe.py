import time
import streamlit as st

st.set_page_config(page_title="Multiplayer Tic-Tac-Toe", page_icon="❌", layout="centered")

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

# Shared server memory across all connected devices/browsers
@st.cache_resource
def get_game_rooms():
    return {}

rooms = get_game_rooms()

def get_room(room_id: str):
    if room_id not in rooms:
        rooms[room_id] = {
            "board": [""] * 9,
            "turn": "X",
            "winner": None,
            "win_line": [],
            "scores": {"X": 0, "O": 0, "Draws": 0},
        }
    return rooms[room_id]

def check_winner(board):
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], [a, b, c]
    if "" not in board:
        return "Draw", []
    return None, []

def make_move(room_id: str, idx: int, player: str):
    game = get_room(room_id)
    if game["winner"] or game["board"][idx] != "" or game["turn"] != player:
        return

    game["board"][idx] = player
    winner, line = check_winner(game["board"])

    if winner:
        game["winner"] = winner
        game["win_line"] = line
        if winner == "Draw":
            game["scores"]["Draws"] += 1
        else:
            game["scores"][winner] += 1
    else:
        game["turn"] = "O" if player == "X" else "X"

def next_round(room_id: str):
    game = get_room(room_id)
    game["board"] = [""] * 9
    game["turn"] = "X"
    game["winner"] = None
    game["win_line"] = []

def reset_scores(room_id: str):
    next_round(room_id)
    get_room(room_id)["scores"] = {"X": 0, "O": 0, "Draws": 0}

# --- UI Layout ---
st.title("❌⭕ Online Multiplayer Tic-Tac-Toe")
st.caption("Apne dost ko link aur Room Code bhejein aur alag-alag device se khelein!")

c_room, c_player = st.columns(2)
with c_room:
    room_code = st.text_input("🔑 Room Code (Dono same dalein)", value="riya123").strip().lower()
with c_player:
    my_role = st.selectbox("👤 Aap Kaun Hain?", ["Player X", "Player O"])

if not room_code:
    st.warning("Khelne ke liye koi Room Code enter karein.")
    st.stop()

player_symbol = "X" if my_role == "Player X" else "O"
game = get_room(room_code)

# Scoreboard
s1, s2, s3 = st.columns(3)
s1.metric("Player X", game["scores"]["X"])
s2.metric("Draws", game["scores"]["Draws"])
s3.metric("Player O", game["scores"]["O"])

st.divider()

# Turn / Winner Status
if game["winner"] == "Draw":
    st.info("🤝 Match Draw ho gaya!")
elif game["winner"]:
    if game["winner"] == player_symbol:
        st.success(f"🏆 Badhai ho! Aap (Player {player_symbol}) jeet gaye!")
    else:
        st.error(f"😅 Player {game['winner']} jeet gaya!")
else:
    if game["turn"] == player_symbol:
        st.success(f"🟢 Aapki baari hai! (**Player {player_symbol}**)")
    else:
        st.warning(f"⏳ Dost ki baari ka intezar karein (**Player {game['turn']}**)...")

# 3x3 Interactive Grid
SYMBOLS = {"X": "❌", "O": "⭕", "": " "}
is_my_turn = (game["turn"] == player_symbol) and (game["winner"] is None)

for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        idx = row * 3 + col
        cell = game["board"][idx]
        btn_type = "primary" if idx in game["win_line"] else "secondary"
        cols[col].button(
            SYMBOLS[cell],
            key=f"{room_code}_cell_{idx}",
            use_container_width=True,
            type=btn_type,
            disabled=(cell != "" or not is_my_turn),
            on_click=make_move,
            args=(room_code, idx, player_symbol),
        )

st.write("")
b1, b2, b3 = st.columns(3)
b1.button("🔄 Refresh Board", use_container_width=True)
b2.button("▶️ Next Round", use_container_width=True, on_click=next_round, args=(room_code,))
b3.button("🗑️ Reset Scores", use_container_width=True, on_click=reset_scores, args=(room_code,))

auto_sync = st.toggle("⚡ Auto-Sync (Har 2 second mein automatic update)", value=True)

if auto_sync and not is_my_turn and game["winner"] is None:
    time.sleep(2)
    st.rerun()
