# EcoSort

# 🌱 EcoSort – AI Waste Classification Discord Bot

EcoSort adalah bot Discord berbasis Artificial Intelligence (AI) yang dirancang untuk membantu pengguna mengenali jenis sampah melalui gambar. EcoSort menggunakan model Machine Learning yang telah dilatih untuk mengklasifikasikan sampah, sehingga pengguna dapat mengetahui jenis sampah, rekomendasi tempat pembuangan, dampak lingkungan, serta solusi pengelolaannya.

## ♻️ Fitur

- **AI Waste Classification:** Mengidentifikasi jenis sampah dari gambar yang dikirim pengguna.
- **Waste Bin Recommendation:** Memberikan rekomendasi tempat pembuangan sampah.
- **Environmental Impact:** Menjelaskan dampak sampah terhadap lingkungan.
- **Waste Solutions:** Memberikan solusi untuk mengurangi dan mengelola sampah.
- **Environmental Facts:** Menyediakan fakta tentang lingkungan.
- **Eco Tips:** Memberikan tips ramah lingkungan.
- **Recycling Information:** Memberikan informasi tentang daur ulang.
- **Ocean Protection:** Memberikan informasi tentang menjaga laut.

## 🤖 Cara Kerja AI

EcoSort menggunakan model Machine Learning yang dilatih menggunakan gambar berbagai jenis sampah. Model ini menggunakan pendekatan image classification untuk mengenali gambar yang diberikan pengguna.

Alur kerja EcoSort:

1. Pengguna mengirim gambar sampah melalui Discord menggunakan perintah `!upload`.
2. Bot menerima dan menyimpan gambar.
3. Gambar diproses agar sesuai dengan input model AI.
4. Model AI memprediksi jenis sampah berdasarkan gambar.
5. Bot menampilkan hasil klasifikasi, tingkat keyakinan, rekomendasi tempat sampah, dampak lingkungan, dan solusi.

## 🗑️ Kategori Sampah

Model EcoSort dirancang untuk mengenali kategori berikut:

- Plastic
- Paper
- Organic
- Metal
- Glass

## 💻 Teknologi yang Digunakan

- Python
- Discord.py
- TensorFlow
- TF-Keras
- NumPy
- Pillow (PIL)
- Requests
- Google Teachable Machine

## 📌 Perintah Bot

| Perintah | Fungsi |
|---|---|
| `!hello` | Menyapa bot |
| `!heh` | Mengirim teks he berulang |
| `!choose` | Memilih salah satu pilihan |
| `!cool` | Menampilkan pesan |
| `!meme` | Mengirim gambar meme |
| `!duck` | Menampilkan gambar bebek |
| `!fox` | Menampilkan gambar rubah |
| `!fakta` | Menampilkan fakta lingkungan |
| `!tips` | Menampilkan tips ramah lingkungan |
| `!recycle` | Informasi daur ulang |
| `!laut` | Informasi tentang menjaga laut |
| `!upload` | Menganalisis gambar sampah |
| `!perintah` | Menampilkan daftar perintah |

## 📂 Struktur Proyek

```text
EcoSort/
├── bot.py
├── bot_logic.py
├── keras_model.h5
├── labels.txt
├── uploads/
├── images(MODUL 2)/
└── README.md
```

## 🚀 Cara Menjalankan

1. Clone atau download repositori EcoSort.
2. Install library yang diperlukan.
3. Pastikan file model `keras_model.h5` dan `labels.txt` tersedia.
4. Masukkan token Discord bot ke dalam `bot.py`.
5. Jalankan bot menggunakan Python.

```bash
python bot.py
```

## 📸 Screenshot

Tambahkan screenshot bot EcoSort yang sedang bekerja di Discord di bagian ini.

Contoh:

![EcoSort Discord Bot](images/screenshot.png)

## 🌍 Tujuan Proyek

EcoSort dibuat untuk membantu meningkatkan kesadaran masyarakat terhadap pengelolaan sampah dan pentingnya menjaga lingkungan. Dengan memanfaatkan teknologi AI, EcoSort diharapkan dapat membantu pengguna mengenali sampah dan mengambil langkah yang lebih ramah lingkungan.

---

**Let's make the Earth cleaner with AI! 🌱♻️**
