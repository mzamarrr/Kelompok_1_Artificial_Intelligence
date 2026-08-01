# LAPORAN TUGAS AKHIR (UAS)

**Judul Makalah**: Implementasi Sistem Aplikasi Apotek dan Chatbot Gizi Anak Menggunakan Pendekatan *Retrieval-Augmented Generation* (RAG) berbasis Python.

**Abstrak**:
Perkembangan teknologi informasi memberikan kemudahan dalam bidang kesehatan, termasuk pengelolaan data apotek dan penyediaan informasi gizi. Makalah ini membahas pembuatan prototipe aplikasi apotek yang terintegrasi dengan fitur chatbot menggunakan metode *Retrieval-Augmented Generation* (RAG). Sistem ini dibangun dengan kerangka kerja FastAPI untuk mengatur antarmuka pemrograman aplikasi (API) dan mengelola basis data SQLite melalui operasi CRUD (*Create, Read, Update, Delete*). Untuk fitur chatbot, sistem memanfaatkan *library* LangChain dan basis data vektor FAISS agar bot dapat membaca dan menjadikan dokumen PDF gizi anak sebagai sumber referensi utamanya. Pengujian menunjukkan bahwa sistem mampu mengelola data obat sekaligus menjawab pertanyaan seputar gizi, termasuk melakukan perhitungan kalori sederhana berdasarkan porsi makanan yang dimasukkan pengguna.

---

## Bab I: Pendahuluan

### 1.1 Latar Belakang
Pemenuhan gizi yang baik pada usia anak sangat penting untuk mendukung pertumbuhan fisik dan kognitif. Di sisi lain, layanan informasi gizi dan pengelolaan data obat di apotek sering kali masih berjalan secara terpisah. Pemanfaatan *chatbot* atau asisten virtual dapat membantu menjawab pertanyaan masyarakat secara cepat. Namun, kelemahan utama asisten virtual biasa adalah sering memberikan jawaban yang tidak akurat karena tidak didasari oleh buku referensi tertentu. Oleh karena itu, penelitian ini bertujuan membangun sistem apotek sederhana yang dilengkapi dengan chatbot berbasis dokumen spesifik (*Retrieval-Augmented Generation*) agar informasi gizi yang diberikan sesuai dengan panduan resmi.

### 1.2 Rumusan Masalah
1. Bagaimana cara merancang backend sistem pendataan obat (CRUD) menggunakan FastAPI?
2. Bagaimana cara mengimplementasikan metode *Retrieval-Augmented Generation* (RAG) agar chatbot bisa membaca referensi dari dokumen PDF?
3. Bagaimana cara menampilkan antarmuka (UI) agar mudah digunakan oleh pengguna?

### 1.3 Tujuan Penelitian
1. Membuat RESTful API untuk fitur manajemen data obat dengan FastAPI.
2. Mengintegrasikan teknologi pemrosesan bahasa alami menggunakan LangChain dan FAISS agar bot bisa mencari jawaban dari dokumen PDF.
3. Membangun halaman antarmuka web (frontend) interaktif agar pengguna dapat berinteraksi dengan tabel data dan ruang obrolan chatbot.

---

## Bab II: Tinjauan Pustaka

### 2.1 FastAPI dan Operasi CRUD
FastAPI adalah kerangka kerja web Python yang ringan dan cepat untuk membangun API. FastAPI menggunakan *Pydantic* untuk memastikan format data yang masuk sudah sesuai sehingga meminimalisir error. Operasi CRUD (Tambah, Baca, Ubah, Hapus) merupakan dasar dari pengelolaan data pada basis data relasional. Dalam proyek ini, interaksi ke database SQLite dibantu oleh *library* SQLAlchemy.

### 2.2 Retrieval-Augmented Generation (RAG)
RAG adalah teknik yang memungkinkan sistem AI membaca dokumen eksternal sebelum menjawab pertanyaan. Proses utamanya meliputi: (1) membaca isi PDF, (2) memotong teks menjadi bagian-bagian kecil (*chunking*), (3) mengubah teks ke format angka vektor (*embedding*), (4) menyimpannya di *Vector Database* seperti FAISS, dan (5) melakukan pencarian kalimat yang relevan saat ada pengguna yang bertanya, lalu merangkumnya menjadi jawaban yang mudah dimengerti.

---

## Bab III: Metodologi Penelitian

### 3.1 Perancangan Sistem
Arsitektur aplikasi ini dibagi menjadi tiga bagian utama:
- **Basis Data**: Memanfaatkan *SQLite* untuk menyimpan data obat. Tabel utama terdiri dari kolom id, nama, kategori, harga, stok, dan deskripsi.
- **Backend API**: Menggunakan *FastAPI* untuk menangani permintaan data dari frontend (tambah obat, hapus obat, dll).
- **Logika AI (RAG)**: Menggunakan pustaka *LangChain*. Dokumen referensi yang dipakai adalah file `data_gizi_resmi.pdf`, yang kemudian diolah dan disimpan dalam folder *Vector Store FAISS*.

### 3.2 Alur Pemrosesan AI
1. **Persiapan Data**: Admin menjalankan skrip `ingest.py`. Sistem akan membaca file PDF, memprosesnya menjadi format vektor, dan menyimpannya.
2. **Tanya Jawab (Chatbot)**: Saat pengguna mengetikkan pertanyaan, sistem akan mencari potongan teks paling mirip di dalam basis data FAISS. Potongan teks tersebut kemudian digabungkan dengan instruksi bawaan agar bot bertingkah seperti ahli gizi, lalu dikirim ke model AI (Google Gemini) untuk menghasilkan kalimat balasan akhir.

---

## Bab IV: Hasil dan Pembahasan

### 4.1 Hasil Pembuatan Frontend dan API CRUD
Antarmuka web berhasil dibangun menggunakan HTML, CSS, dan JavaScript murni. Pengguna dapat melihat daftar tabel obat, menambah data melalui form pop-up, serta menghapus data. Saat tombol "Simpan" diklik, JavaScript akan mengirimkan data ke endpoint FastAPI (`POST /obat/`), yang kemudian menyimpannya ke dalam database `apotek.db`. Seluruh operasi berjalan lancar tanpa error pada aplikasi.

### 4.2 Simulasi Pengujian Chatbot AI
Fitur obrolan diuji dengan skenario pertanyaan seputar perhitungan gizi:
*"Jika anak makan daging ayam sebanyak 0.5 kg, berapa total kalori dan gizinya berdasarkan data dokumen?"*

**Proses Internal Sistem**:
1. Sistem berhasil melacak teks di dalam dokumen PDF terkait kandungan gizi daging ayam per 100 gram.
2. Instruksi *system prompt* yang sudah ditanamkan di dalam kode memerintahkan AI untuk mengkalikan data dasar tersebut dengan input pengguna (0.5 kg atau 500 gram).
3. Bot melakukan perhitungan secara otomatis.

**Hasil Respons**:
Chatbot membalas dengan format yang rapi dan bahasa Indonesia yang mudah dipahami. Bot menjabarkan langkah perhitungan dari patokan 100 gram dikalikan lima, lalu memunculkan total gizi dan kalorinya. Hal ini membuktikan bahwa bot dapat memanfaatkan dokumen PDF sebagai sumber kebenaran, sekaligus melakukan penalaran matematis ringan.

---

## Bab V: Kesimpulan
Pembuatan aplikasi pendataan apotek yang digabungkan dengan chatbot gizi telah berhasil diselesaikan. Penggunaan FastAPI, SQLite, dan HTML/CSS terbukti efisien untuk membangun fitur manajemen inventori (CRUD). Di sisi lain, metode RAG menggunakan LangChain dan FAISS berhasil mengatasi masalah akurasi jawaban bot, sehingga bot hanya menjawab sesuai dengan sumber panduan yang diberikan. Sistem ini dapat dikembangkan lebih lanjut agar bisa diterapkan di klinik atau apotek berskala kecil.
