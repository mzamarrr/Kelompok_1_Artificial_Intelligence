# LAPORAN TUGAS AKHIR (UAS)

**Judul Makalah**: Implementasi Sistem Cerdas Aplikasi Apotek dan Asisten Ahli Gizi Anak Menggunakan Pendekatan *Retrieval-Augmented Generation* (RAG) berbasis FastAPI dan LangChain.

**Abstrak**:
Perkembangan teknologi kecerdasan buatan telah membuka peluang besar dalam ranah pelayanan kesehatan dan informasi kefarmasian. Makalah ini membahas tentang pengembangan purwarupa (prototype) sistem perangkat lunak aplikasi apotek yang diintegrasikan dengan Chatbot cerdas menggunakan metode *Retrieval-Augmented Generation* (RAG). Sistem ini dibangun di atas kerangka kerja FastAPI untuk penanganan API (RESTful) dan operasi CRUD (*Create, Read, Update, Delete*) pada basis data SQLite. Di sisi kecerdasan buatan, sistem menggunakan LangChain, *Vector Database* FAISS, dan Model Bahasa Besar (LLM) untuk membaca dan memahami dokumen PDF standar nutrisi. Fitur utama AI pada sistem ini tidak hanya mampu menjawab pertanyaan kontekstual, melainkan didesain memiliki insting komputasi untuk menghitung estimasi asupan kalori gizi anak secara otomatis jika dihadapkan dengan input satuan massa oleh pengguna.

---

## Bab I: Pendahuluan

### 1.1 Latar Belakang
Pemenuhan standar gizi yang optimal pada usia anak merupakan faktor krusial bagi pertumbuhan dan perkembangan fisik serta kognitif. Di sisi lain, pelayanan informasi terkait kefarmasian (apotek) dan ahli gizi seringkali terkendala oleh aksesibilitas dan batasan waktu pelayanan. Penggunaan Kecerdasan Buatan (AI) Generatif memungkinkan pembuatan asisten virtual yang dapat memberikan informasi instan. Namun, halusinasi informasi (memberikan informasi palsu yang tampak meyakinkan) masih menjadi kelemahan utama model bahasa besar. Oleh karena itu, pendekatan integrasi sistem aplikasi apotek konvensional yang digabungkan dengan AI berbasis dokumen spesifik (*Retrieval-Augmented Generation*) sangat diperlukan untuk memastikan akurasi dan kredibilitas informasi.

### 1.2 Rumusan Masalah
1. Bagaimana merancang arsitektur sistem apotek (CRUD) yang cepat dan efisien?
2. Bagaimana mengimplementasikan sistem *Retrieval-Augmented Generation* (RAG) yang mampu memproses dokumen PDF lokal agar dapat dijadikan sumber referensi akurat oleh bot?
3. Bagaimana membuat AI asisten apoteker yang dapat merespon komputasi matematis terkait kalori/gizi berdasarkan dokumen?

### 1.3 Tujuan Penelitian
1. Mengembangkan RESTful API untuk manajemen data apotek menggunakan FastAPI.
2. Mengintegrasikan teknologi pemrosesan bahasa alami menggunakan LangChain dan FAISS untuk pencarian dokumen berbasis vektor.
3. Menciptakan sistem asisten pintar yang bertindak sebagai ahli gizi anak untuk kebutuhan edukasi dan perhitungan otomatis informasi nutrisi.

---

## Bab II: Tinjauan Pustaka

### 2.1 FastAPI dan Operasi CRUD
FastAPI adalah kerangka kerja web Python berkinerja tinggi (berbasis ASGI) yang didesain untuk membangun antarmuka pemrograman aplikasi (API). FastAPI memanfaatkan kapabilitas fitur tipe data dari Python versi modern yang dipadukan dengan *Pydantic* untuk proses validasi data sehingga meminimalisasi *runtime errors*. Operasi CRUD merupakan fondasi interaksi manipulasi persisten pada *database relational* menggunakan jembatan *Object-Relational Mapping* (ORM) yakni SQLAlchemy.

### 2.2 Retrieval-Augmented Generation (RAG)
RAG adalah teknik optimasi untuk membatasi ruang referensi AI ke dalam area konteks khusus yang telah disediakan (*Closed Domain*). Alur RAG meliputi: (1) ekstraksi teks dari dokumen (*Document Loading*), (2) pemotongan teks (*Chunking*), (3) pembuatan representasi angka matematis (*Embedding*), (4) penyimpanan ke dalam *Vector Database* (seperti FAISS), (5) pencarian kedekatan vektor teks saat ada kueri pengguna (*Semantic Search/Retrieval*), dan (6) penggabungan konteks dokumen yang relevan (sebagai penunjang memori LLM) pada saat men-generate output (*Augmented Generation*).

---

## Bab III: Metodologi Penelitian

### 3.1 Perancangan Sistem
Sistem ini menggunakan arsitektur mikro di mana komponen utama dibagi menjadi:
- **Database Layer**: Menggunakan *SQLite* untuk kelola persisten data (Tabel: `obat` berisi field id, nama, kategori, harga, stok, deskripsi).
- **API Layer**: Dibangun dengan *FastAPI*, yang meng-handle fungsi input/output data (CRUD API) via HTTP Request.
- **AI RAG Pipeline**: Menggunakan *LangChain*, mengimpor pustaka `PyPDFLoader` untuk mengekstrak file `data_gizi_resmi.pdf`, memecahnya memakai `RecursiveCharacterTextSplitter`, dan disimpan ke dalam *Vector Store FAISS* (menggunakan *HuggingFaceEmbeddings*).

### 3.2 Alur Pemrosesan AI
1. **Fase Ingesti (Data Preparation)**: Admin mengeksekusi `ingest.py`. File PDF dibaca, diubah menjadi *embeddings* vektor, lalu disimpan pada subfolder `/vector_store`.
2. **Fase Inferensi (Chatbot)**: *Client* mengirim payload pertanyaan via endpoint `POST /chat`. Sistem mengolah kueri menjadi embedding untuk mencari *chunk* mirip pada FAISS. Chunk hasil temuan dirangkai bersama instruksi (*system prompt*) asisten apoteker/ahli gizi, dan diproses oleh OpenAI/LLM untuk menghitung lalu menjawab.

---

## Bab IV: Hasil dan Pembahasan

### 4.1 Simulasi Pengujian API CRUD
Melalui autogenerasi UI *Swagger* dari FastAPI (`http://localhost:8000/docs`), dilakukan uji coba injeksi data obat. Endpoint `POST /obat/` berhasil menerima *request JSON* dan menghasilkan respon validasi masuk ke database `apotek.db`. Endpoint `GET`, `PUT`, dan `DELETE` berfungsi secara normal, menunjukkan arsitektur basis data relasional berjalan stabil dan *thread-safe*.

### 4.2 Simulasi Pengujian Chatbot AI (Menghitung Kalori)
Sistem diuji menggunakan payload kueri:
*"Jika anak makan daging ayam sebanyak 0.5 kg, berapa total kalori dan gizinya berdasarkan data dokumen?"*

**Proses Internal Sistem**:
1. *Retriever* berhasil mendeteksi dan mengambil teks halaman spesifik pada dokumen PDF (terkait komposisi gizi daging ayam, misalnya 295 kcal/100g).
2. LLM menangkap instruksi komputasi matematika pada *System Prompt* ("harus pintar menganalisis data per 100 gram...").
3. Terjadi kalkulasi implisit: 0.5 kg = 500 gram. Jika per 100 gram adalah 295 kcal, maka 5 x 295 = 1.475 kcal.

**Hasil Respons AI**:
Respons yang dihasilkan memaparkan langkah-langkah perhitungan yang transparan, diawali dengan *greetings* ramah dari asisten ahli gizi, penjabaran gizi makro (protein, lemak), hingga hasil total nutrisi akhir secara presisi berdasarkan basis pengetahuan dari sumber lokal, tanpa menyebabkan *halusinasi*.

---

## Bab V: Kesimpulan
Implementasi prototipe Aplikasi Apotek berpadu *AI RAG* telah berhasil dikembangkan menggunakan Python, FastAPI, dan LangChain. Penambahan *Vector Store* (FAISS) berfungsi sangat baik mengatasi kelamahan LLM perihal ketidaktersediaan referensi data eksternal. Sistem tidak hanya mengotomasisasi CRUD inventori obat, melainkan juga menyediakan agen cerdas interaktif yang mempu melakukan kalkulasi turunan dari informasi gizi baku, secara sigap layaknya ahli gizi dan apoteker. Sistem ini memiliki potensi skalabilitas yang tinggi untuk dijadikan referensi pengembangan sistem informasi kesehatan klinis modern.
