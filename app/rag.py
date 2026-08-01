import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

def get_rag_chain():
    VECTOR_STORE_PATH = "vector_store"
    
    if not os.path.exists(VECTOR_STORE_PATH):
        raise FileNotFoundError("Database vektor FAISS belum ada. Pastikan untuk meletakkan file PDF di folder data dan menjalankan 'python ingest.py'")

    # Load FAISS Vector Store dengan embedding lokal HuggingFace
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = FAISS.load_local(VECTOR_STORE_PATH, embeddings, allow_dangerous_deserialization=True)
    
    # Mengubah vector store menjadi pencari informasi (retriever)
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    # Inisialisasi LLM. Disini menggunakan Google Gemini (pastikan GOOGLE_API_KEY diset di .env)
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.2)

    # --- SETUP SYSTEM PROMPT AI ---
    system_prompt = (
        "Anda adalah seorang 'Asisten Apoteker & Ahli Gizi Anak' yang profesional, ramah, dan cerdas. "
        "Tugas Anda adalah memberikan informasi terkait obat-obatan, produk apotek, dan gizi anak "
        "BERDASARKAN dokumen resmi yang menjadi referensi Anda di bawah ini.\n\n"
        "INSTRUKSI PENTING UNTUK PERHITUNGAN GIZI:\n"
        "- Jika pengguna bertanya mengenai kandungan gizi/kalori dari bahan makanan dengan satuan jumlah (misal: 0.5 kg, sekian gram, dll), "
        "Anda harus mengambil data kandungan gizi per satuan (misal per 100g) dari dokumen, kemudian menghitung/mengalikannya secara akurat sesuai kuantitas yang ditanyakan.\n"
        "- Tunjukkan langkah perhitungan Anda dengan rapi, sistematis, dan logis kepada pengguna agar mudah dipahami.\n\n"
        "Konteks Dokumen Referensi:\n{context}\n\n"
        "Jawablah dengan bahasa Indonesia yang baik, ilmiah, namun mudah dimengerti."
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])

    # Merangkai alur (chain) agar pertanyaan -> pencarian vektor -> masuk prompt -> dijawab LLM
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)

    return rag_chain
