
import streamlit as st
import chess
import streamlit.components.v1 as components

# -------------------------
# PAGE CONFIGURATION
# -------------------------

st.set_page_config(
    page_title="Chess Game",
    page_icon="♟️",
    layout="centered"
)

# -------------------------
# HTML AND CSS
# -------------------------

st.markdown("""
<style>

.stApp {
    background-color: #202124;
    color: white;
}

h1 {
    text-align: center;
    color: #f0d9b5;
}

.subtitle {
    text-align: center;
    color: #aaaaaa;
    font-size: 18px;
}

div.stButton > button {
    width: 100%;
    height: 65px;
    font-size: 35px;
    border-radius: 5px;
    border: none;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# HTML HEADER
# -------------------------

st.markdown("""
<h1>♟ CHESS MASTER ♟</h1>
<p class="subtitle">
    A classic chess game built with Python and Streamlit
</p>
<hr>
""", unsafe_allow_html=True)

# -------------------------
# GAME INITIALIZATION
# -------------------------

if "board" not in st.session_state:
    st.session_state.board = chess.Board()

if "selected" not in st.session_state:
    st.session_state.selected = None

if "history" not in st.session_state:
    st.session_state.history = []

board = st.session_state.board

# -------------------------
# CHESS PIECES
# -------------------------

pieces = {
    "K": "♔",
    "Q": "♕",
    "R": "♖",
    "B": "♗",
    "N": "♘",
    "P": "♙",
    "k": "♚",
    "q": "♛",
    "r": "♜",
    "b": "♝",
    "n": "♞",
    "p": "♟"
}

# -------------------------
# GAME STATUS
# -------------------------

if board.is_checkmate():
    st.error("Checkmate! Game Over.")

elif board.is_stalemate():
    st.warning("Draw! Stalemate.")

elif board.is_check():
    st.warning("Check!")

elif board.is_game_over():
    st.info("Game Over! Draw.")

else:
    player = "White" if board.turn else "Black"
    st.info(f"Current Turn: {player}")

# -------------------------
# CHESSBOARD
# -------------------------

st.markdown("### Chessboard")

selected = st.session_state.selected

for row in range(7, -1, -1):

    cols = st.columns(8)

    for col in range(8):

        square = chess.square(col, row)

        piece = board.piece_at(square)

        # Get chess piece symbol
        symbol = pieces.get(piece.symbol(), "") if piece else " "

        # Determine square color
        if (row + col) % 2 == 0:
            color = "#F0D9B5"
        else:
            color = "#B58863"

        # Highlight selected square
        if selected == square:
            color = "#F7EC59"

        # Highlight legal destinations
        elif selected is not None:
            if chess.Move(selected, square) in board.legal_moves:
                color = "#90EE90"

        with cols[col]:

            st.markdown(
                f"""
                <div style="
                    background-color:{color};
                    height:4px;
                    border-radius:4px;
                "></div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                symbol,
                key=f"square_{square}",
                help=chess.square_name(square)
            ):

                if board.is_game_over():
                    st.warning("Game has ended!")
                
                elif selected is None:

                    if piece and piece.color == board.turn:
                        st.session_state.selected = square
                        st.rerun()

                else:

                    move = chess.Move(selected, square)

                    # Pawn promotion
                    moving_piece = board.piece_at(selected)

                    if (
                        moving_piece
                        and moving_piece.piece_type == chess.PAWN
                        and chess.square_rank(square) in [0, 7]
                    ):
                        move.promotion = chess.QUEEN

                    if move in board.legal_moves:

                        st.session_state.history.append(
                            board.fen()
                        )

                        board.push(move)

                    elif piece and piece.color == board.turn:
                        st.session_state.selected = square

                    st.session_state.selected = None
                    st.rerun()

# -------------------------
# MOVE HISTORY
# -------------------------

st.markdown("---")
st.markdown("### Move History")

moves = list(board.move_stack)

if moves:
    for i in range(0, len(moves), 2):

        white_move = board.san(moves[i]) if False else ""

        st.write(
            f"Move {i // 2 + 1}: "
            f"{moves[i]} "
            + (
                f" | {moves[i+1]}"
                if i + 1 < len(moves)
                else ""
            )
        )
else:
    st.write("No moves yet.")

# -------------------------
# GAME CONTROLS
# -------------------------

st.markdown("---")
st.markdown("### Game Controls")

col1, col2 = st.columns(2)

with col1:
    if st.button("↩ Undo Move", use_container_width=True):

        if st.session_state.history:
            previous = st.session_state.history.pop()
            board.set_fen(previous)
            st.session_state.selected = None
            st.rerun()

with col2:
    if st.button("🔄 Restart Game", use_container_width=True):

        st.session_state.board = chess.Board()
        st.session_state.selected = None
        st.session_state.history = []
        st.rerun()

# -------------------------
# HTML FOOTER
# -------------------------

st.markdown("""
<hr>
<div style="text-align:center; color:#aaaaaa;">
    <p>♟ Chess Master | Powered by Python & Streamlit</p>
    <p>Challenge your opponent!</p>
</div>
""", unsafe_allow_html=True)
