import os
import sys

# FIX: Force load internal CUDA runtime from venv to avoid "undefined symbol" errors
try:
    import nvidia.cuda_runtime
    cuda_path = os.path.join(nvidia.cuda_runtime.__path__[0], "lib")
    if cuda_path not in os.environ.get("LD_LIBRARY_PATH", ""):
        os.environ["LD_LIBRARY_PATH"] = cuda_path + (":" + os.environ["LD_LIBRARY_PATH"] if "LD_LIBRARY_PATH" in os.environ else "")
        # Re-execute the script with the new LD_LIBRARY_PATH to ensure it's picked up
        if not os.environ.get("_CUDA_FIX_APPLIED"):
            os.environ["_CUDA_FIX_APPLIED"] = "1"
            os.execv(sys.executable, [sys.executable] + sys.argv)
except ImportError:
    pass

import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# 1. Load Dokumen
loader = PyPDFLoader("stoikisme.pdf") # Ganti dengan nama filemu
data = loader.load()

# 2. Potong-potong Dokumen (Chunking)
# Kita potong per 500 karakter agar AI mudah mencarinya
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = text_splitter.split_documents(data)

# 3. Buat Embedding (Mengubah teks jadi angka)
# Kita pakai model yang sangat ringan agar tidak membebani RTX 3050
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# 4. Simpan ke Database Lokal (ChromaDB)
vector_db = Chroma.from_documents(
    documents=chunks, 
    embedding=embeddings, 
    persist_directory="./db_pribadi"
)

print("Berhasil! Dokumen Anda sudah masuk ke database.")
