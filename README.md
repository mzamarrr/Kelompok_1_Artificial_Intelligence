# Aplikasi Apotek Cerdas & Asisten Gizi AI (RAG) 🩺🤖

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)
![LangChain](https://img.shields.io/badge/LangChain-Integration-orange.svg)
![Gemini AI](https://img.shields.io/badge/Google_Gemini-AI-purple.svg)

Proyek ini adalah implementasi tugas akhir (UAS) mata kuliah **Artificial Intelligence** yang dikembangkan oleh **Kelompok 1**.

Sistem ini memadukan arsitektur sistem informasi konvensional (Manajemen Inventori Apotek) dengan Kecerdasan Buatan Generatif menggunakan pendekatan **Retrieval-Augmented Generation (RAG)**. AI dirancang secara spesifik untuk bertindak sebagai *Asisten Apoteker dan Ahli Gizi Anak*.

---

## 🌟 Fitur Utama
1. **Manajemen Inventori Obat (CRUD)**
   Sistem *backend* RESTful API terstruktur menggunakan FastAPI dan SQLAlchemy (SQLite) untuk melakukan input, pencarian, pembaruan, dan penghapusan data stok obat secara *real-time*.
2. **Chatbot AI Gizi Pintar (RAG)**
   Chatbot tidak menjawab secara acak (halusinasi), melainkan membaca dari referensi dokumen spesifik (`data_gizi_resmi.pdf`) berkat teknologi *Vector Database* (FAISS). Bot mampu melakukan perhitungan matematis kompleks terkait gizi kalori anak berdasarkan berat/satuan makanan.
3. **Antarmuka Web Modern (Glassmorphism)**
   Dilengkapi dengan antarmuka web (Frontend) visual yang estetik, premium, dan interaktif (Single Page Application) tanpa perlu memuat ulang halaman browser.

---

## 🛠️ Teknologi yang Digunakan
*   **Backend:** Python, FastAPI, Uvicorn, Pydantic
*   **Database:** SQLite, SQLAlchemy (ORM)
*   **AI Stack:** LangChain, FAISS (Vector Store), HuggingFace Embeddings (Offline), Google Gemini API (LLM)
*   **Frontend:** HTML5, CSS3 (Glassmorphism UI), Vanilla JavaScript

---

## 🚀 Panduan Instalasi (Untuk Dosen / Penguji)

### 1. Persiapan Lingkungan (Virtual Environment)
Sangat disarankan untuk menjalankan aplikasi ini di dalam *virtual environment* agar *library* tidak bentrok dengan sistem.
```bash
python -m venv venv
```
Aktifkan *Virtual Environment*:
*   **Windows**: `.\venv\Scripts\activate`
*   **Mac/Linux**: `source venv/bin/activate`

### 2. Instalasi Dependensi
Setelah `(venv)` aktif, jalankan perintah berikut untuk menginstal seluruh pustaka yang dibutuhkan:
```bash
pip install -r requirements.txt
```

### 3. Konfigurasi API Key (Wajib)
Ubah nama file `.env.example` (jika ada) menjadi `.env`, atau buat file `.env` baru di direktori utama. Isi dengan kunci API Google Gemini Anda:
```env
GOOGLE_API_KEY="AIzaSy_masukkan_api_key_disini"
```
*(Catatan: Kami menggunakan Google Gemini API sebagai mesin utama bahasa).*

### 4. Melatih Data AI (Ingest Data PDF)
Pastikan Anda telah memasukkan dokumen standar gizi berformat PDF ke dalam folder `data/` dengan nama `data_gizi_resmi.pdf`. Kemudian jalankan perintah ini untuk memecah dokumen dan menyimpannya ke *Vector Store*:
```bash
python ingest.py
```
*(Tunggu hingga muncul pesan "Vector store berhasil disimpan!")*

---

## 💻 Cara Menjalankan Aplikasi
Setelah instalasi selesai, nyalakan *server* menggunakan Uvicorn:
```bash
uvicorn main:app --reload
```

Aplikasi dapat diakses melalui browser Anda:
1. **Frontend Visual / UI**: [http://localhost:8000](http://localhost:8000)
2. **Dokumentasi API (Swagger)**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

**© 2026 - Kelompok 1 Artificial Intelligence** | Disusun untuk memenuhi Ujian Akhir Semester.
