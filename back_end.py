from flask import Flask, render_template
import chess
import chess.engine
import speech_recognition as sr
import threading
import random

app = Flask(__name__)

# Stockfish
STOCKFISH_PATH = "/usr/bin/stockfish"
engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)

board = chess.Board()
recognizer = sr.Recognizer()

sr_lock = threading.Lock()

# OYUNCU RENGİ (RANDOM)
player_color = random.choice(["white", "black"])

@app.route("/")
def index():
    return render_template("index.html", player_color=player_color)

@app.route("/board")
def get_board():
    return board_ascii()

@app.route("/color")
def get_color():
    return player_color

@app.route("/reset", methods=["POST"])
def reset():
    global board, player_color
    board = chess.Board()
    player_color = random.choice(["white", "black"])
    return "Tahta sıfırlandı."

@app.route("/move", methods=["POST"])
def move():
    global board
    with sr_lock:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=5)

            text = recognizer.recognize_google(audio).lower().replace(" ", "")
            if len(text) != 4:
                return f"Geçersiz komut: {text}"

            mv = chess.Move.from_uci(text)
            if mv not in board.legal_moves:
                return f"Geçersiz hamle: {text}"

            board.push(mv)

            if not board.is_game_over():
                result = engine.play(board, chess.engine.Limit(time=1))
                board.push(result.move)
                return f"Sen: {text} | Stockfish: {result.move}"

            return "Oyun bitti."

        except Exception as e:
            return f"Ses hatası: {e}"

def board_ascii():
    rows = str(board).split("\n")
    return "\n".join(
        [" ".join(list(row.replace(" ", ""))) for row in rows]
    )

if __name__ == "__main__":
    app.run(debug=True, port=5003)
