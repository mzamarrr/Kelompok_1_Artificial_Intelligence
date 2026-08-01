import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

def ingest_pdf(pdf_path: str, vector_store_path: str):
    print(f"Loading PDF dari {pdf_path}...")
    
    # Memuat PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    # Memecah teks menjadi chunks (potongan teks) agar mudah diproses AI
    print("Memecah teks menjadi chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)

    # Membuat embeddings lokal yang gratis menggunakan HuggingFace
    print("Menghasilkan embeddings dan menyimpan ke dalam FAISS Vector Store...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    vector_store = FAISS.from_documents(chunks, embeddings)
    
    # Menyimpan database vektor secara lokal
    vector_store.save_local(vector_store_path)
    print(f"Vector store berhasil disimpan di {vector_store_path}!")

if __name__ == "__main__":
    PDF_PATH = "data/data_gizi_resmi.pdf"
    VECTOR_STORE_PATH = "vector_store"
    
    # Membuat folder data jika belum ada
    os.makedirs("data", exist_ok=True)
    
    if os.path.exists(PDF_PATH):
        ingest_pdf(PDF_PATH, VECTOR_STORE_PATH)
    else:
        print(f"PENTING: Silakan letakkan file PDF referensi Anda dengan nama 'data_gizi_resmi.pdf' di dalam folder 'data' terlebih dahulu.")
        # Membuat file dummy pdf jika belum ada agar folder terbentuk
        with open("data/LETAKKAN_PDF_DISINI.txt", "w") as f:
            f.write("Letakkan file data_gizi_resmi.pdf di folder ini lalu jalankan: python ingest.py")
