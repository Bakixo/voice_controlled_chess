import chess

board = chess.Board()

while not board.is_game_over():
    print("\n♟️ Tahta:\n", board)
    hamle = input("👉 Hamleni UCI formatında gir (örnek: e2e4): ").lower().strip()
    print("🔍 Deneniyor:", hamle)

    try:
        move = chess.Move.from_uci(hamle)
        if move in board.legal_moves:
            board.push(move)
            print("✅ Hamle yapıldı.")
        else:
            print("❌ Geçersiz hamle.")
    except:
        print("⚠️ Hatalı giriş, tekrar dene.")

print("🏁 Oyun bitti. Sonuç:", board.result())
