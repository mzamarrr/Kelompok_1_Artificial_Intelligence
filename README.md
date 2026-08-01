# Aplikasi Apotek Cerdas & Asisten Gizi AI

Proyek ini adalah implementasi tugas akhir (UAS) mata kuliah **Artificial Intelligence** yang dikembangkan oleh **Kelompok 1**.

Sistem ini menggabungkan aplikasi pendataan apotek sederhana dengan fitur Chatbot AI menggunakan metode **Retrieval-Augmented Generation (RAG)**. Chatbot ini dirancang untuk bertindak sebagai asisten apoteker dan penasihat gizi anak.

---

## 🌟 Fitur Utama
1. **Manajemen Inventori Obat (CRUD)**
   Fitur untuk menambah, melihat, mengubah, dan menghapus data stok obat yang disimpan di database SQLite.
2. **Chatbot AI Gizi (RAG)**
   Chatbot ini bisa menjawab pertanyaan seputar gizi berdasarkan dokumen panduan yang diberikan (`data_gizi_resmi.pdf`). Bot ini juga diprogram agar bisa menghitung estimasi kalori secara otomatis sesuai berat makanan yang ditanyakan.
3. **Antarmuka Web Sederhana**
   Tampilan web satu halaman (Single Page Application) agar pengguna mudah berinteraksi dengan tabel obat dan fitur chat.

---

## 🛠️ Teknologi yang Digunakan
*   **Backend:** Python, FastAPI
*   **Database:** SQLite, SQLAlchemy
*   **AI Stack:** LangChain, FAISS (Vector Store), Google Gemini API
*   **Frontend:** HTML, CSS, Vanilla JavaScript

---

## 🚀 Panduan Instalasi (Untuk Dosen / Penguji)

### 1. Persiapan Lingkungan
Sangat disarankan menggunakan virtual environment:
```bash
python -m venv venv
```
Lalu aktifkan:
*   **Windows**: `.\venv\Scripts\activate`
*   **Mac/Linux**: `source venv/bin/activate`

### 2. Instalasi Library
Jalankan perintah ini untuk menginstal semua kebutuhan program:
```bash
pip install -r requirements.txt
```

### 3. Konfigurasi API Key
Buat file `.env` di folder utama aplikasi, lalu isi dengan kunci API Google Gemini:
```env
GOOGLE_API_KEY="AIzaSy_masukkan_api_key_disini"
```

### 4. Memasukkan Data Dokumen (PDF)
Pastikan Anda sudah meletakkan dokumen PDF tentang gizi ke dalam folder `data/` dengan nama `data_gizi_resmi.pdf`. 
Lalu jalankan file ini untuk melatih AI agar mengenali isi PDF tersebut:
```bash
python -m app.ingest
```
*(Tunggu hingga proses selesai dan muncul folder vector_store)*

---

## 💻 Cara Menjalankan Aplikasi
Setelah semua siap, jalankan server dengan perintah:
```bash
uvicorn app.main:app --reload
```

Aplikasi bisa langsung dibuka di browser melalui link berikut:
👉 [http://localhost:8000](http://localhost:8000)

---
**© 2026 - Kelompok 1 Artificial Intelligence**
