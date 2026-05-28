# Rencana Pengembangan Cyrene

Dokumen ini adalah roadmap awal untuk membangun personal AI lokal bernama Cyrene. Tujuannya bukan membuat model AI dari nol, tetapi membangun sistem AI pribadi yang bisa memahami bahasa, menyimpan pengetahuan, mencari kembali memori yang relevan, dan membantu pengguna berdasarkan konteks yang diberikan.

## Visi

Cyrene berperan sebagai personal AI lokal yang berjalan di mesin sendiri. Ia tidak perlu mengetahui semua hal di dunia. Fokus utamanya adalah memahami bahasa, menerima pengetahuan yang diberikan, menyimpan memori, dan menggunakan pengetahuan lokal untuk menjawab atau membantu pekerjaan pengguna.

Secara teknis, Cyrene dibangun dari beberapa bagian:

- LLM lokal untuk kemampuan bahasa.
- Memory system untuk menyimpan informasi pribadi dan preferensi.
- Knowledge base untuk menyimpan dokumen dan catatan.
- Retrieval-Augmented Generation atau RAG untuk mencari informasi relevan sebelum menjawab.
- Tools lokal untuk membaca file, merangkum dokumen, membuat catatan, dan menjalankan aksi terbatas.
- Feedback loop agar perilaku dan respons bisa diperbaiki dari waktu ke waktu.

## Prinsip Dasar

Cyrene tidak dianggap sebagai makhluk hidup atau AI sadar. Ia adalah sistem perangkat lunak yang dirancang agar memiliki pemahaman kontekstual melalui memori, dokumen, aturan perilaku, dan feedback pengguna.

Prinsip utama:

- Menjawab berdasarkan pengetahuan lokal jika tersedia.
- Mengatakan tidak tahu jika informasi tidak cukup.
- Bertanya balik jika konteks kurang jelas.
- Tidak mengarang fakta pribadi.
- Menyimpan memori hanya jika diminta atau setelah mendapat izin.
- Memberi respons yang bisa ditelusuri ke sumber pengetahuan jika memungkinkan.

## Arsitektur Target

```text
User
  -> Chat UI
  -> Backend API
  -> Memory Manager
  -> Retriever / Vector Search
  -> Local LLM
  -> Response
```

Komponen utama:

- Frontend: React, Next.js, Vue, atau framework web lain.
- Backend: Node.js, Python, atau stack yang sudah digunakan project.
- LLM runtime: Ollama atau llama.cpp.
- Model bahasa: Qwen, Llama, Mistral, Gemma, atau model lokal lain.
- Embedding model: nomic-embed-text, bge, atau model embedding lokal lain.
- Database memori: SQLite untuk data terstruktur.
- Vector database: Chroma, Qdrant, LanceDB, atau alternatif lokal.
- Folder dokumen: Markdown, TXT, PDF, atau format lain yang akan diproses.

## Roadmap

### Tahap 1: Memahami Konsep Dasar

Fokus pada konsep yang langsung dipakai dalam pengembangan:

- LLM: model bahasa yang bisa memahami dan menghasilkan teks.
- Prompt: instruksi yang diberikan ke model.
- System prompt: aturan perilaku utama untuk AI.
- Context window: batas teks yang bisa dibaca model dalam satu permintaan.
- Embedding: representasi numerik dari teks agar bisa dicari berdasarkan makna.
- RAG: teknik mengambil dokumen relevan lalu memasukkannya ke prompt.
- Agent: AI yang bisa memakai tools untuk melakukan aksi tertentu.

Target tahap ini:

- Mengerti perbedaan LLM, memory, RAG, dan fine-tuning.
- Tidak memulai dari training model.
- Memahami bahwa personal AI bisa berkembang lewat data eksternal dan memori.

### Tahap 2: Menjalankan Model Lokal

Gunakan Ollama sebagai runtime awal karena sederhana untuk eksperimen.

Contoh model:

```bash
ollama run qwen2.5:7b
ollama run llama3.1:8b
ollama run mistral
```

Target tahap ini:

- Model lokal bisa dijalankan di mesin sendiri.
- Bisa melakukan percakapan dasar lewat terminal.
- Memahami batas kualitas, kecepatan, dan kebutuhan hardware.

### Tahap 3: Membuat Chat UI Sederhana

Buat aplikasi web sederhana yang bisa mengirim pesan ke backend, lalu backend meneruskan pesan ke Ollama.

Alur awal:

```text
User input
  -> frontend
  -> backend
  -> Ollama
  -> backend
  -> frontend
```

Target tahap ini:

- Ada halaman chat lokal.
- User bisa mengirim pesan.
- Respons model tampil di UI.
- Riwayat percakapan sederhana tersimpan selama sesi berjalan.

### Tahap 4: Memory Sederhana

Sebelum memakai vector database, mulai dari memori sederhana menggunakan JSON atau SQLite.

Contoh data memori:

```json
{
  "user_name": "Reza",
  "preferences": [
    "suka belajar bertahap",
    "lebih nyaman dengan analogi game"
  ],
  "project_goal": "membuat personal AI lokal"
}
```

Target tahap ini:

- Cyrene bisa menyimpan informasi eksplisit dari user.
- Memori dimasukkan ke prompt saat menjawab.
- Ada perintah seperti `ingat bahwa ...`.
- Ada perintah untuk melihat dan menghapus memori.

### Tahap 5: Knowledge Base dan RAG

Tambahkan kemampuan membaca catatan atau dokumen lokal.

Alur RAG:

```text
Dokumen
  -> dipotong menjadi chunk
  -> dibuat embedding
  -> disimpan ke vector database
  -> user bertanya
  -> sistem mencari chunk relevan
  -> chunk dimasukkan ke prompt
  -> LLM menjawab berdasarkan konteks
```

Target tahap ini:

- Folder `notes/` atau `knowledge/` bisa diindeks.
- Sistem bisa mencari dokumen berdasarkan makna, bukan hanya keyword.
- Jawaban Cyrene menggunakan potongan dokumen yang relevan.
- Jika tidak ada sumber relevan, Cyrene mengatakan informasi belum tersedia.

### Tahap 6: Sistem Belajar Manual

Pada tahap awal, jangan membuat AI menyimpan semua hal secara otomatis. Gunakan perintah eksplisit agar knowledge base tetap bersih.

Contoh perintah:

```text
ingat bahwa project ini bernama Cyrene
tambahkan ke pengetahuan: ...
lupakan informasi tentang ...
rangkum dokumen ini
```

Target tahap ini:

- Cyrene bisa membedakan chat biasa dan instruksi penyimpanan.
- Informasi penting disimpan dengan struktur yang jelas.
- User bisa mengontrol apa yang masuk ke memori.

### Tahap 7: Tools Lokal

Tambahkan tools secara bertahap dan terbatas.

Tools awal yang cocok:

- Membaca file tertentu.
- Merangkum dokumen.
- Membuat catatan Markdown.
- Mencari di knowledge base.
- Menampilkan daftar memori.
- Membuat TODO sederhana.

Prinsip keamanan:

- Jangan memberi akses bebas ke seluruh sistem.
- Batasi direktori yang boleh dibaca atau ditulis.
- Untuk aksi sensitif, minta konfirmasi user.
- Log setiap aksi tool agar bisa diaudit.

### Tahap 8: Personality dan Prinsip Perilaku

Buat system prompt yang menjelaskan identitas, batasan, dan cara kerja Cyrene.

Contoh prinsip system prompt:

```text
Kamu adalah Cyrene, personal AI lokal milik user.
Kamu menjawab berdasarkan pengetahuan lokal yang tersedia.
Jika informasi tidak cukup, katakan tidak tahu dan tanyakan konteks tambahan.
Kamu tidak mengarang fakta pribadi.
Kamu menyimpan memori hanya jika user meminta atau memberi izin.
Kamu menjelaskan langkah teknis secara bertahap dan praktis.
```

Target tahap ini:

- Respons Cyrene konsisten.
- Cyrene punya gaya komunikasi yang sesuai kebutuhan user.
- Batas antara fakta, asumsi, dan saran dibuat jelas.

### Tahap 9: Feedback Loop

Tambahkan mekanisme feedback agar respons bisa dievaluasi.

Contoh feedback:

```text
jawaban ini benar
jawaban ini salah
simpan sebagai preferensi
ubah gaya jawaban menjadi lebih ringkas
gunakan analogi saat menjelaskan konsep sulit
```

Target tahap ini:

- Feedback disimpan sebagai data.
- Feedback memengaruhi prompt dan preferensi.
- Kesalahan bisa dicatat untuk diperbaiki.
- Perubahan perilaku tidak perlu fine-tuning di awal.

### Tahap 10: Fine-Tuning Lanjutan

Fine-tuning bukan prioritas awal. Tahap ini dipelajari setelah chat, memory, RAG, tools, dan feedback loop sudah stabil.

Fine-tuning berguna untuk:

- Menyesuaikan gaya bahasa.
- Mengikuti format jawaban tertentu.
- Meningkatkan respons untuk pola tugas yang berulang.

Namun untuk personal AI, RAG dan memory biasanya lebih penting daripada fine-tuning.

## Milestone 8 Minggu

### Minggu 1: Model Lokal

- Install dan jalankan Ollama.
- Coba beberapa model lokal.
- Catat model yang paling cocok dengan hardware.

### Minggu 2: Chat UI

- Buat halaman chat sederhana.
- Hubungkan frontend ke backend.
- Backend mengirim prompt ke Ollama.

### Minggu 3: Backend Stabil

- Rapikan API chat.
- Tambahkan riwayat percakapan sesi.
- Tambahkan konfigurasi model.

### Minggu 4: Memory Sederhana

- Tambahkan penyimpanan memori ke SQLite atau JSON.
- Buat perintah `ingat bahwa ...`.
- Masukkan memori relevan ke prompt.

### Minggu 5: Embedding

- Jalankan model embedding lokal.
- Ubah teks menjadi embedding.
- Simpan embedding ke database.

### Minggu 6: RAG Dokumen Lokal

- Buat folder knowledge.
- Index dokumen Markdown atau TXT.
- Ambil dokumen relevan saat user bertanya.

### Minggu 7: Tools Lokal

- Tambahkan tool membaca file terbatas.
- Tambahkan tool membuat catatan.
- Tambahkan log untuk aksi tool.

### Minggu 8: Feedback dan Polishing

- Tambahkan feedback benar/salah.
- Simpan preferensi respons.
- Rapikan system prompt.
- Uji skenario penggunaan harian.

## Versi Pertama: Cyrene v0.1

Fitur minimal:

- Chat lokal dengan model via Ollama.
- Memori eksplisit menggunakan perintah `ingat bahwa ...`.
- Daftar dan hapus memori.
- Folder knowledge untuk catatan Markdown.
- Pencarian dokumen relevan.
- Jawaban berdasarkan memori dan knowledge base.
- System prompt yang mengatur perilaku dasar.

Kriteria selesai:

- Cyrene bisa diajak bicara lewat UI.
- Cyrene bisa mengingat fakta yang diminta user.
- Cyrene bisa membaca pengetahuan dari dokumen lokal.
- Cyrene bisa mengatakan tidak tahu saat data tidak tersedia.
- User bisa mengontrol apa yang disimpan.

## Catatan Penting

Jalur terbaik untuk membangun Cyrene adalah memulai dari sistem kecil yang benar-benar berjalan. Jangan mulai dari training model atau arsitektur yang terlalu besar.

Urutan prioritas:

```text
Chat lokal
  -> memory sederhana
  -> knowledge base
  -> RAG
  -> tools
  -> feedback
  -> fine-tuning
```

Dengan pendekatan ini, Cyrene bisa berkembang secara bertahap sebagai personal AI lokal yang memahami konteks pribadi tanpa harus mengetahui seluruh dunia.
