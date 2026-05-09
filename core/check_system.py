# Simpan sebagai cek_semua.py
try:
    from langchain_huggingface import HuggingFaceEmbeddings
    from langchain_community.vectorstores import Chroma
    import sentence_transformers
    
    print("--- Verifikasi Library ---")
    print(f"✅ Sentence-Transformers: {sentence_transformers.__version__}")
    
    # Tes inisialisasi embedding
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    print("✅ Embedding Function: Aktif")
    
    # Tes akses database
    db = Chroma(persist_directory="./db_pribadi", embedding_function=embeddings)
    print("✅ ChromaDB: Terhubung")
    
    print("\n[ STATUS AKHIR: SEMUA SISTEM SIAP! ]")
except Exception as e:
    print(f"\n❌ TERJADI ERROR: {e}")
