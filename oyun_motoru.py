import speech_recognition as sr
import chess
import chess.engine
import os
import sys
import re


sys.stderr = open(os.devnull, 'w')  # ALSA uyarılarını bastır


# ➤ Stockfish yolunu otomatik bul
STOCKFISH_PATH = "/usr/bin/stockfish"

# ➤ Ses tanıyıcı
r = sr.Recognizer()

harf_map = {
    "a":"a", "hey":"a",
    "b":"b", "bee":"b",
    "c":"c", "see":"c",
    "d":"d", "dee":"d",
    "e":"e",
    "f":"f", "eff":"f",
    "g":"g", "gee":"g",
    "h":"h", "aitch":"h"
}

sayi_map = {
    "1":"1", "one":"1", "won":"1",
    "2":"2", "two":"2", "to":"2", "too":"2",
    "3":"3", "three":"3",
    "4":"4", "four":"4", "for":"4",
    "5":"5", "five":"5",
    "6":"6", "six":"6",
    "7":"7", "seven":"7",
    "8":"8", "eight":"8", "ate":"8"
}


import re

def temizle_uci(komut_raw):
    komut_raw = komut_raw.lower()

    # araya boşluk koysa da koymasa da yakala
    komut_raw = komut_raw.replace(" ", "")

    # SADECE geçerli UCI paterni ara
    match = re.search(r"[a-h][1-8][a-h][1-8]", komut_raw)

    if match:
        return match.group(0)

    return None



def tahta_yazdir(board):
    print("♟️ Şu anki tahta durumu:")
    print(board)

# ➤ Oyun başlat
def temizle_tahta():
    os.system("clear")
    return chess.Board()


def parse_spoken_move(text):
    text = text.lower().strip()

    words = text.split()

    cleaned = []

    for w in words:
        if w in harf_map:
            cleaned.append(harf_map[w])
        elif w in sayi_map:
            cleaned.append(sayi_map[w])
        elif len(w) == 2 and w[0] in "abcdefgh" and w[1] in "12345678":
            cleaned.extend([w[0], w[1]])

    # sadece ilk 4 anlamlı token
    if len(cleaned) < 4:
        return None

    move = "".join(cleaned[:4])

    if len(move) == 4:
        return move

    return None




board = chess.Board()
engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)

while not board.is_game_over():
    tahta_yazdir(board)

    # --- Kullanıcı hamlesi ---
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)
        print("🎤 Hamleni söyle (örn: e2 e4 veya quit):")
        audio = r.listen(source, timeout=5)
    try:
        komut = r.recognize_google(audio)
        print("📝 Algılanan:", komut)
        if "quit" in komut.lower():
            print("👋 Oyun sonlandırıldı.")
            break

        uci = parse_spoken_move(komut)
        if not uci or not chess.Move.from_uci(uci) in board.legal_moves:
            print("⛔ Geçersiz hamle.")
            continue

        board.push_uci(uci)

    except Exception as e:
        print("⚠️ Ses tanıma hatası:", e)
        continue

    # --- Engine hamlesi ---
    if not board.is_game_over():
        result = engine.play(board, chess.engine.Limit(time=1))
        board.push(result.move)
        print("🤖 Stockfish oynadı:", result.move)


engine.quit()
print("🏁 Oyun bitti.")
