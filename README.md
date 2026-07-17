# 🌿 Cotton Leaf Disease Classification API

Proyek ini adalah sistem _backend_ berbasis _Artificial Intelligence_ (AI) yang dirancang untuk mendeteksi dan mengklasifikasikan penyakit pada daun dan tanaman kapas. Sistem ini menggunakan model _Deep Learning_ **InceptionV3** yang dideploy sebagai layanan REST API mandiri dan ringan, siap untuk menerima gambar dan mengembalikan hasil analisis kesehatan tanaman secara instan.

---

## Bahasa Pemrograman

- **Python (3.x):** Digunakan sebagai bahasa utama untuk pemrosesan AI, manipulasi data, dan pembuatan _backend_ server.
- **HTML5, CSS, & JavaScript (Vanilla):** Digunakan untuk membangun antarmuka web (_client-side_).

---

## Framework, Library, dan API

- **FastAPI:** Framework _backend_ utama untuk membangun REST API yang sangat cepat.
- **TensorFlow & Keras:** Framework _Machine Learning_ untuk memuat model **InceptionV3** (`.h5`) dan melakukan inferensi.
- **Uvicorn:** Server ASGI berkinerja tinggi untuk menjalankan aplikasi FastAPI.
- **Pillow (PIL) & NumPy:** Library untuk membaca, memotong, mengubah ukuran (_resize_), dan memanipulasi matriks gambar.
- **python-multipart:** Library wajib untuk FastAPI agar dapat menerima _form-data_ (unggahan berkas gambar).
- **Tailwind CSS (via CDN):** Framework utilitas CSS untuk desain UI web.

---

## Fungsi dan Fitur

- **Klasifikasi Citra Otomatis:** Endpoint API menerima unggahan file gambar (JPG/PNG) dan secara otomatis mengklasifikasikannya ke dalam 4 kategori kelas.
- **Knowledge Base Penyakit:** Mengembalikan _dictionary_ informasi terstruktur yang mencakup:
  - Kemungkinan jenis penyakit spesifik (misal: _Bacterial Blight_, _Fusarium Wilt_).
  - Gejala klinis yang biasa terjadi di lapangan.
  - Rekomendasi tindakan/solusi perawatan.
- **Prapemrosesan Mandiri:** Sistem secara otomatis menyesuaikan ukuran gambar (_resize_), mengonversi ruang warna ke RGB, dan melakukan normalisasi piksel (skala 0-1) murni di sisi _backend_.
- **Web UI Terintegrasi:** Tersedia file HTML mandiri untuk menguji API secara langsung di _browser_ dengan dukungan animasi dan status _loading_.

---

## Kelebihan

- **Akurasi Tinggi:** Model InceptionV3 yang digunakan memiliki tingkat akurasi pengujian sebesar **97.17%**, sangat andal untuk deteksi dini.
- **Performa Headless (Bersih):** API berjalan murni sebagai jembatan data. Swagger UI dan Redoc sengaja dinonaktifkan untuk menjaga keamanan endpoint dan menghemat memori (_resource_).
- **Developer-Friendly:** Respons berformat JSON murni yang mudah diintegrasikan dengan aplikasi _frontend_ modern (Next.js, Flutter, React, dll).
- **Sistem Modular:** Pemisahan file _backend_ (`main.py`) dan _frontend_ (`index.html`) memudahkan proses _scaling_ di kemudian hari.

---

## Kekurangan (Bug/Warning)

- **Konsumsi RAM Cukup Besar:** Memuat model Deep Learning sekelas InceptionV3 membutuhkan alokasi memori (RAM) yang cukup besar. Berpotensi memicu _Out of Memory (OOM)_ jika di-deploy pada server dengan RAM di bawah 1 GB.
- **Terbatas pada 4 Kelas (Out-of-Distribution Data):** Jika _user_ mengunggah foto acak (misal: wajah manusia), model akan tetap mengklasifikasikannya ke dalam salah satu dari 4 kelas daun kapas dengan probabilitas tertentu (_false positive_).
- **Dokumentasi Manual:** _developer_ pihak ketiga harus membaca kode secara manual untuk mengetahui spesifikasi _request_ dan _response_.
- **CORS Terbuka Bebas:** Saat ini CORS diatur ke `allow_origins=["*"]`. Jika akan naik ke _production_, konfigurasi ini wajib dibatasi ke domain aplikasi Anda saja.

---

## Dataset

**Link Dataset:** [Cotton Disease Dataset (Kaggle)](https://www.kaggle.com/datasets/janmejaybhoi/cotton-disease-dataset) _(Ganti URL jika menggunakan link dataset privasi/lainnya)_

**Penjelasan Dataset:**
Dataset ini merupakan kumpulan citra digital untuk klasifikasi agrikultur kapas. Data dibagi ke dalam skema _Training_, _Validation_, dan _Testing_. Terdapat **4 kelas/kategori utama** dalam dataset ini:

1. `diseased cotton leaf`: Daun kapas yang terinfeksi penyakit (bercak, keriting, dll).
2. `diseased cotton plant`: Tanaman kapas keseluruhan yang menunjukkan tanda-tanda penyakit.
3. `fresh cotton leaf`: Daun kapas dalam kondisi sehat dan segar.
4. `fresh cotton plant`: Tanaman kapas secara utuh yang tumbuh subur dan optimal.

Citra-citra ini digunakan untuk melatih arsitektur _Convolutional Neural Network_ (CNN) agar mampu mengekstrak fitur pembeda antara jaringan tanaman sehat dan tanaman yang terkena nekrosis/infeksi.
