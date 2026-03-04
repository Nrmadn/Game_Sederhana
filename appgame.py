from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

# Inisialisasi papan
board = [" " for _ in range(9)]

# Cek pemenang
def is_winner(brd, player):
    win_combos = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    return any(all(brd[i] == player for i in combo) for combo in win_combos)

# Cek seri
def is_draw(brd):
    return " " not in brd

# Minimax untuk AI
def minimax(brd, is_maximizing):
    if is_winner(brd, "O"):
        return 1
    if is_winner(brd, "X"):
        return -1
    if " " not in brd:
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if brd[i] == " ":
                brd[i] = "O"
                score = minimax(brd, False)
                brd[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if brd[i] == " ":
                brd[i] = "X"
                score = minimax(brd, True)
                brd[i] = " "
                best_score = min(score, best_score)
        return best_score

# AI memilih langkah terbaik
def ai_move():
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/move", methods=["POST"])
def move():
    data = request.get_json()
    pos = int(data["position"])

    # Cek validitas gerakan
    if board[pos] != " ":
        return jsonify({"error": "Posisi sudah diisi!"}), 400

    # Gerakan pemain
    board[pos] = "X"
    if is_winner(board, "X"):
        return jsonify({"board": board, "status": "win", "winner": "X"})

    if is_draw(board):
        return jsonify({"board": board, "status": "draw"})

    # Giliran AI
    ai_move()
    if is_winner(board, "O"):
        return jsonify({"board": board, "status": "win", "winner": "O"})

    if is_draw(board):
        return jsonify({"board": board, "status": "draw"})

    return jsonify({"board": board, "status": "continue"})

@app.route("/reset", methods=["POST"])
def reset():
    global board
    board = [" " for _ in range(9)]
    return jsonify({"board": board})

if __name__ == "__main__":
    app.run(debug=True)
