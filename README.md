# Aplikasi Apotek & Bot Ahli Gizi (RAG)

Proyek UAS berbasis AI menggunakan FastAPI, LangChain, dan FAISS Vector Store.

## Persiapan & Instalasi
1. Buat virtual environment (opsional namun direkomendasikan):
   `python -m venv venv`
   Aktifkan: `venv\Scripts\activate` (Windows)
2. Install dependencies:
   `pip install -r requirements.txt`
3. Buat file `.env` di folder utama (sejajar dengan main.py) dan isi dengan OpenAI API Key Anda:
   `OPENAI_API_KEY="sk-xxxxxxxxx"`

## Cara Menjalankan Sistem
1. Masukkan file PDF Anda ke dalam folder `data` dan ubah namanya menjadi `data_gizi_resmi.pdf`.
2. Lakukan Ingest data (Training PDF ke Vector Store):
   `python ingest.py`
3. Jalankan server FastAPI:
   `uvicorn main:app --reload`
4. Buka browser dan akses API Documentation (Swagger UI) untuk melakukan pengujian secara visual:
   `http://localhost:8000/docs`
