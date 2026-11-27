import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"

import numpy as np
import tf_keras
from PIL import Image, ImageOps

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = tf_keras.models.load_model(
    os.path.join(BASE_DIR, "keras_model.h5"),
    compile=False
)

with open(os.path.join(BASE_DIR, "labels.txt"), "r") as file:
    class_names = file.readlines()

class_names = [
    line.strip().split(maxsplit=1)[-1]
    if len(line.strip().split(maxsplit=1)) > 1
    else line.strip()
    for line in class_names
]

waste_info = {
    "plastic": {
        "tong": "Tong Sampah Anorganik (Plastik)",
        "dampak": "Plastik dapat mencemari tanah dan laut serta membahayakan hewan.",
        "solusi": "Kurangi plastik sekali pakai dan daur ulang."
    },
    "paper": {
        "tong": "Tong Sampah Kertas",
        "dampak": "Penumpukan kertas menambah volume sampah.",
        "solusi": "Gunakan kembali dan daur ulang kertas."
    },
    "organic": {
        "tong": "Tong Sampah Organik",
        "dampak": "Sampah organik yang tidak dikelola dapat menimbulkan bau.",
        "solusi": "Olah menjadi kompos."
    },
    "metal": {
        "tong": "Tong Sampah Logam / Daur Ulang",
        "dampak": "Logam yang dibuang sembarangan dapat mencemari lingkungan.",
        "solusi": "Pisahkan dan kirim ke tempat daur ulang."
    },
    "glass": {
        "tong": "Tong Sampah Kaca / Daur Ulang",
        "dampak": "Pecahan kaca dapat melukai manusia dan hewan.",
        "solusi": "Tangani dengan hati-hati dan pisahkan untuk didaur ulang."
    }
}


def get_waste_info(class_name):
    name = class_name.lower()

    translations = {
        "plastik": "plastic",
        "kertas": "paper",
        "organik": "organic",
        "logam": "metal",
        "kaca": "glass"
    }

    for keyword, info in waste_info.items():
        if keyword in name:
            return info

    for keyword, english in translations.items():
        if keyword in name:
            return waste_info[english]

    return None


def predict_waste(image_path):
    data = np.ndarray(
        shape=(1, 224, 224, 3),
        dtype=np.float32
    )

    image = Image.open(image_path).convert("RGB")

    image = ImageOps.fit(
        image,
        (224, 224),
        Image.Resampling.LANCZOS
    )

    image_array = np.asarray(image)

    normalized_image = (
        image_array.astype(np.float32) / 127.5
    ) - 1

    data[0] = normalized_image

    prediction = model.predict(data, verbose=0)

    index = np.argmax(prediction[0])

    class_name = class_names[index]
    confidence = float(prediction[0][index])

    if confidence < 0.60:
        return (
            "⚠️ **Hasil belum cukup meyakinkan!**\n"
            "Coba gunakan foto sampah yang lebih jelas.\n"
            f"Keyakinan model: {confidence * 100:.2f}%"
        )

    info = get_waste_info(class_name)

    if info:
        result = (
            f"♻️ **HASIL ANALISIS ECOSORT**\n\n"
            f"🗑️ Jenis sampah: **{class_name}**\n"
            f"📊 Keyakinan model: **{confidence * 100:.2f}%**\n\n"
            f"🏷️ **REKOMENDASI TONG SAMPAH**\n"
            f"{info['tong']}\n\n"
            f"🌍 **DAMPAK LINGKUNGAN**\n"
            f"{info['dampak']}\n\n"
            f"💡 **SOLUSI**\n"
            f"{info['solusi']}\n\n"
            "Jangan buang sampah sembarangan! "
            "Ayo jaga bumi tetap bersih! 🌱"
        )
    else:
        result = (
            f"Jenis sampah: {class_name}\n"
            f"Keyakinan model: {confidence * 100:.2f}%\n"
            "Informasi jenis sampah belum tersedia."
        )

    return result


def get_fakta():
    fakta = [
        "Sampah plastik membutuhkan waktu sangat lama untuk terurai.",
        "Mendaur ulang kertas dapat membantu mengurangi penebangan pohon.",
        "Sampah organik bisa diolah menjadi kompos.",
        "Membuang sampah sembarangan dapat mencemari lingkungan.",
        "Menghemat air merupakan salah satu cara menjaga bumi."
    ]
    import random
    return random.choice(fakta)


def get_tips():
    tips = [
        "Bawa botol minum sendiri untuk mengurangi sampah plastik.",
        "Matikan lampu jika tidak digunakan.",
        "Gunakan tas belanja kain.",
        "Pisahkan sampah organik dan anorganik.",
        "Gunakan kembali barang yang masih layak."
    ]
    import random
    return random.choice(tips)


def get_recycle():
    recycle = [
        "Botol plastik dapat didaur ulang menjadi berbagai produk baru.",
        "Kertas bekas dapat diolah kembali menjadi kertas daur ulang.",
        "Sisa makanan dan daun kering dapat dijadikan kompos.",
        "Kaleng bekas dapat didaur ulang menjadi bahan logam baru.",
        "Botol kaca dapat digunakan kembali atau didaur ulang."
    ]
    import random
    return random.choice(recycle)


def get_laut():
    laut = [
        "Jangan membuang sampah ke sungai karena sampah bisa terbawa ke laut.",
        "Kurangi penggunaan plastik sekali pakai untuk menjaga laut.",
        "Laut merupakan habitat bagi banyak jenis makhluk hidup.",
        "Menjaga kebersihan pantai membantu melindungi ekosistem laut.",
        "Sampah plastik dapat membahayakan hewan laut."
    ]
    import random
    return random.choice(laut)
