from llama_cpp import Llama
from langchain_community.vectorstores import Chroma
# Gunakan hanya satu ini (yang paling stabil saat ini)
from langchain_huggingface import HuggingFaceEmbeddings 
import sentence_transformers

# 1. Load AI
print("Sedang memuat model ke VRAM...")
llm = Llama(
    model_path="/home/rezawahyuadinata/models/llama-3.2-3b/core.gguf",
    n_gpu_layers=99,
    n_ctx=2048 # Tambahkan context window agar tidak error saat teks panjang
)

# 2. Setup Database
# Pastikan library ini sudah ada: pip install langchain-huggingface sentence-transformers
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_db = Chroma(persist_directory="./db_pribadi", embedding_function=embeddings)
def ingest_pdf(file_path):
    print(f"Memproses: {file_path}")
    loader = PyPDFLoader(file_path)
    data = loader.load()

    # Memotong teks agar AI tidak bingung (Chunking)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
    chunks = text_splitter.split_documents(data)

    # Menghubungkan ke DB yang sudah ada (Jangan dihapus!)
    vector_db = Chroma(
        persist_directory="./db_pribadi", 
        embedding_function=embeddings
    )
    
    # Tambahkan data baru
    vector_db.add_documents(chunks)
    print(f"✅ Berhasil menambahkan {len(chunks)} potongan informasi dari {os.path.basename(file_path)}")

ingest_pdf("stoikisme.pdf")
ingest_pdf("kucing.pdf")

while True:
    query = input("\nUser: ")
    if query.lower() == 'exit': break

    # 1. LOKASI PENGAMBILAN KONTEKS
    docs = vector_db.similarity_search(query, k=3)
    konteks_mentah = "\n".join([d.page_content for d in docs])

    # 2. PEMBERIAN KONDISI (System Prompt)
    # Di sini kita memaksa AI untuk jujur
    system_instruction = (
        "Anda adalah asisten AI yang jujur. Tugas Anda menjawab pertanyaan HANYA berdasarkan konteks yang diberikan. "
        "Jika jawaban tidak ditemukan dalam konteks, katakan: 'Maaf, saya tidak menemukan informasi tersebut di dokumen Anda.' "
        "Jangan pernah mengarang jawaban atau menggunakan pengetahuan di luar teks yang diberikan."
    )

    # 3. STRUKTUR PROMPT (Lokasi Konteks)
    # Kita susun agar Model Llama tahu mana aturan, mana data (konteks), dan mana pertanyaan.
    prompt = f"""<|begin_of_text|><|start_header_id|>system<|end_header_id|>
{system_instruction}

KONTEKS DOKUMEN:
{konteks_mentah}<|eot_id|><|start_header_id|>user<|end_header_id|>
{query}<|eot_id|><|start_header_id|>assistant<|end_header_id|>"""

    # 4. EKSEKUSI
    output = llm(prompt, max_tokens=256, stop=["<|eot_id|>"])
    print(f"\nAI: {output['choices'][0]['text'].strip()}")