# 🎙️ Voice Controlled Chess (Sesli Satranç)

Bu proje, **sesli komutlarla satranç oynayabildiğiniz** bir Python + Flask uygulamasıdır.  
Oyuncu hamlelerini **mikrofondan algılar**, hamleyi **satranç kurallarına göre doğrular** ve karşı hamleyi **Stockfish** motoru yapar.

Proje hem **terminal tabanlı** hem de **web arayüzlü** çalışabilecek şekilde tasarlanmıştır.

---

## 🚀 Özellikler

- 🎤 **Sesli hamle yapma** (örn: `e2 e4`, `g1 f3`)
- ♟️ **Stockfish motoru** ile oynama
- 🌐 **Flask tabanlı web arayüz**
- 🎨 **Renkli satranç tahtası**
- ⚪⚫ Oyuncu rengi **rastgele** (beyaz / siyah)
- 🔄 Tahta sıfırlama
- 🧠 Hatalı ses algılamalarına karşı **hamle temizleme & doğrulama**

---

## 🗂️ Proje Yapısı

```text
voice_controlled_chess/
│
├── back_end.py          # Flask backend (web + ses entegrasyonu)
├── oyunmotoru.py        # Terminalde çalışan sesli satranç motoru
├── requirements.txt     # Python bağımlılıkları
│
├── templates/
│   └── index.html       # Web arayüzü
│
└── README.md


⚙️ Kurulum
Depoyu klonla
git clone https://github.com/Bakixo/voice_controlled_chess.git
cd voice_controlled_chess


Sanal ortam (önerilir)
python -m venv chess
source chess/bin/activate

Bağımlılıkları yükle
pip install -r requirements.txt


⚠️ Stockfish sistemde kurulu olmalıdır.

Linux için:

sudo dnf install stockfish
# veya
sudo apt install stockfish


▶️ Çalıştırma
Terminal versiyonu (oyun motoru)
python oyunmotoru.py


Mikrofonu dinler

Hamleni sesle söylersin

Stockfish karşı hamle yapar

Web versiyonu (Flask)
python back_end.py


Tarayıcıdan aç:

http://127.0.0.1:5002
