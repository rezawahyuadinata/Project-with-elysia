# Personal AI - Local RAG System

Aplikasi asisten AI pribadi yang menggunakan pencarian dokumen lokal (RAG) untuk memberikan jawaban yang akurat berdasarkan data Anda sendiri. Dibangun dengan fokus pada kecepatan, privasi (Local LLM), dan pengalaman pengguna yang modern.

## 🏗️ Arsitektur Sistem

Aplikasi ini menggunakan struktur **Monorepo** yang terbagi menjadi tiga komponen utama:

1.  **Core (Python)**: Otak dari sistem RAG. Menggunakan `llama-cpp-python` untuk model LLM lokal dan `Chroma` sebagai Vector Database.
2.  **Backend (ElysiaJS + Bun)**: Server orkestrasi yang sangat cepat untuk menangani request dari frontend, manajemen user, dan komunikasi ke Core.
3.  **Frontend (React + TS)**: Interface chat yang responsif dan interaktif untuk berinteraksi dengan asisten AI.

### Diagram Alur Data
```mermaid
graph LR
    User((User)) -->|Browser| Frontend[React TS]
    Frontend -->|API Request| Backend[Elysia Bun]
    Backend -->|Internal HTTP| Core[Python Service]
    Core -->|Query Vector| Chroma[(Chroma DB)]
    Core -->|Inference| Llama3[Local LLM]
    Core -->|Response| Backend
    Backend -->|Final Response| Frontend
```

---

## 🛠️ Stack Teknologi

| Komponen | Teknologi |
| :--- | :--- |
| **Core** | Python, Llama-CPP, LangChain, HuggingFace, ChromaDB |
| **Backend** | Bun, ElysiaJS |
| **Frontend** | React, TypeScript, Vite, TailwindCSS |
| **Infra** | Docker, Docker Compose, Nginx |

---

## 🚀 Panduan Pengembangan (Lokal)

Karena ini adalah proyek monorepo, Anda perlu masuk ke masing-masing folder untuk menjalankan service.

### 1. Persiapan Core (Python)
Masuk ke folder `core/`, buat virtual environment, dan install dependensi:
```bash
cd core
python -m venv env_ai
source env_ai/bin/activate
pip install -r requirements.txt
```
*Pastikan Anda sudah memiliki model GGUF di folder yang ditentukan.*

### 2. Persiapan Backend (Bun)
Pastikan Anda sudah menginstal [Bun](https://bun.sh/).
```bash
cd backend
bun install
bun dev
```

### 3. Persiapan Frontend (React)
```bash
cd frontend
npm install
npm run dev
```

---

## 📁 Struktur Folder

```text
personal-ai/
├── config/             # Konfigurasi Infrastruktur (Nginx, Supervisord)
├── core/               # Python AI Core (RAG & Inference)
│   ├── db_pribadi/     # Persistence ChromaDB
│   └── models/         # Folder tempat menyimpan model GGUF
├── backend/            # ElysiaJS Server
├── frontend/           # React TypeScript App
├── documentation/      # Perencanaan & Analisis
├── docker-compose.yaml # Orkestrasi Container
└── README.md
```

## 📝 Catatan Penting
- Aplikasi ini membutuhkan GPU dengan VRAM yang cukup untuk menjalankan model Llama-3 secara optimal.
- Pastikan versi Python >= 3.10 dan Node.js/Bun terbaru.

---
*Dibuat dengan ❤️ untuk pembelajaran pengembangan aplikasi AI lokal.*
