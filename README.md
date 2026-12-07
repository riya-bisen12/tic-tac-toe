# Interactive Tic-Tac-Toe Web Game

**Live Demo:** [Play Tic-Tac-Toe](https://riya-tic-tac-toe.streamlit.app)

An interactive **Tic-Tac-Toe** web game built with **Python and Streamlit**, featuring both a **Smart Computer AI** opponent and a **2-Player (Pass & Play)** mode, real-time score tracking, and winning-line highlights.

## Key Features
* **Two Game Modes:** Play solo against a rule-based AI (that prioritizes winning moves, blocks opponent threats, and controls the center) or switch to 2-Player mode.
* **Interactive 3x3 Grid:** Built using Streamlit columns and `st.session_state` to preserve board state, turns, and scores across every move.
* **Winning Line Highlight:** Automatically highlights the three winning cells when a player completes a row, column, or diagonal.
* **Live Scoreboard:** Tracks wins for Player X, Player O / Computer, and Draws across multiple rounds.

## Tech Stack
* **Language:** Python
* **Framework:** Streamlit
* **Deployment:** GitHub & Streamlit Community Cloud

## Run Locally
```bash
git clone [https://github.com/riya-bisen12/tic-tac-toe.git](https://github.com/riya-bisen12/tic-tac-toe.git)
cd tic-tac-toe
pip install streamlit
streamlit run tic_tac_toe.py
```
