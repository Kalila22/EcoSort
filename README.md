# EcoSort

# 🌱 EcoSort — AI Waste Classification Bot

EcoSort adalah bot Discord berbasis Artificial Intelligence (AI) yang membantu pengguna mengenali jenis sampah melalui gambar. Bot ini menggunakan model Machine Learning yang telah dilatih untuk mengklasifikasikan sampah dan memberikan informasi tentang tempat pembuangan, dampak lingkungan, serta solusi pengelolaannya.

## ✨ Features

- 🤖 AI Waste Classification — mengenali jenis sampah dari gambar.
- 🗑️ Waste Disposal Recommendation — memberikan rekomendasi tempat sampah yang sesuai.
- 🌍 Environmental Impact — menjelaskan dampak sampah terhadap lingkungan.
- ♻️ Recycling Tips — memberikan tips daur ulang dan pengelolaan sampah.
- 🌊 Ocean Protection — memberikan informasi tentang menjaga laut.
- 📚 Environmental Facts — menyediakan fakta menarik tentang lingkungan.

## 🧠 How the AI Works

EcoSort menggunakan model AI yang dilatih melalui Google Teachable Machine.

1. Pengguna mengirimkan gambar sampah melalui command `!upload` di Discord.
2. Bot menerima dan menyimpan gambar yang dikirim.
3. Gambar diproses dan disesuaikan dengan ukuran input model.
4. Model AI menganalisis gambar dan memprediksi kategori sampah.
5. Bot menampilkan hasil klasifikasi, rekomendasi tempat sampah, dampak lingkungan, dan solusi.

## ♻️ Waste Classification

Model AI dirancang untuk mengenali beberapa kategori sampah, seperti:

- Plastic
- Paper
- Organic
- Metal
- Glass

## 🛠️ Technologies Used

- Python
- Discord.py
- TensorFlow
- TF-Keras
- NumPy
- Pillow
- Requests
- Google Teachable Machine

## 💬 Bot Commands

| Command | Function |
|---|---|
| `!hello` | Menampilkan sapaan |
| `!heh` | Menampilkan respons |
| `!choose` | Memilih opsi |
| `!cool` | Menampilkan respons |
| `!meme` | Mengirim meme |
| `!duck` | Menampilkan gambar bebek |
| `!fox` | Menampilkan gambar rubah |
| `!fakta` | Menampilkan fakta lingkungan |
| `!tips` | Memberikan tips lingkungan |
| `!recycle` | Informasi daur ulang |
| `!laut` | Informasi perlindungan laut |
| `!upload` | Mengklasifikasikan gambar sampah |
| `!perintah` | Menampilkan daftar command |

## 📂 Project Structure

- `bot.py` — kode utama bot Discord dan command.
- `bot_logic.py` — logika AI, klasifikasi sampah, dan informasi lingkungan.
- `keras_model.h5` — model AI yang telah dilatih.
- `labels.txt` — daftar label klasifikasi.
- `images(MODUL 2)` — gambar yang digunakan untuk fitur meme.

## 🚀 How to Run

1. Install Python dan library yang diperlukan.
2. Siapkan `keras_model.h5` dan `labels.txt`.
3. Masukkan token bot Discord ke dalam kode `bot.py`.
4. Jalankan bot menggunakan:

   `python bot.py`

## 📸 Demo

Screenshot penggunaan EcoSort akan ditampilkan di bagian ini.

![EcoSort Discord Bot](images/screenshot.png)

## 🌎 Project Purpose

EcoSort dibuat untuk membantu meningkatkan kesadaran tentang pemilahan dan pengelolaan sampah melalui teknologi Artificial Intelligence. Dengan mengidentifikasi sampah dan memberikan informasi yang bermanfaat, EcoSort diharapkan dapat membantu pengguna memahami pentingnya menjaga lingkungan.

**Let's sort waste and protect our planet! 🌱♻️**

