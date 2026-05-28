# Tutorial Codex

Dokumen ini menjelaskan fungsi Codex sebagai asisten coding di workspace lokal. Tujuannya agar pengguna memahami cara memakai Codex sebagai mentor, pair programmer, reviewer, dan alat bantu pengembangan project.

## Apa Itu Codex

Codex adalah asisten AI untuk membantu pekerjaan teknis di dalam project. Ia bisa membaca struktur folder, memahami kode, menjalankan command, mengedit file, membantu debug, membuat dokumentasi, dan menjelaskan konsep teknis.

Dalam konteks project personal AI, Codex bisa berperan sebagai:

- Mentor belajar konsep AI dan software engineering.
- Pair programmer untuk menulis dan memperbaiki kode.
- Reviewer untuk menemukan bug, risiko, dan kekurangan test.
- Dokumentator untuk membuat rencana, tutorial, dan catatan teknis.
- Asisten eksperimen untuk menjalankan command dan membaca hasilnya.

Codex bukan pengganti pemahaman developer. Perannya adalah mempercepat proses belajar dan kerja, sementara keputusan teknis tetap perlu dipahami oleh pengguna.

## Cara Kerja Codex di Workspace

Codex bekerja di folder project yang sedang aktif. Pada sesi ini, workspace berada di:

```text
/home/rezawahyuadinata/workspace/playground/casual/personal-ai
```

Codex dapat:

- Melihat file dan folder project.
- Membaca isi file untuk memahami konteks.
- Menjalankan command seperti `ls`, `rg`, `npm test`, atau command lain yang relevan.
- Mengedit file di workspace.
- Membuat file baru.
- Menjelaskan perubahan yang dibuat.

Codex tidak otomatis mengetahui seluruh isi project sebelum membaca file. Jika diminta mengerjakan sesuatu, Codex biasanya akan memeriksa struktur project terlebih dahulu.

## Fungsi Utama Codex

### 1. Menjelaskan Konsep

Codex bisa menjelaskan konsep teknis dengan bahasa bertahap.

Contoh prompt:

```text
jelaskan apa itu RAG dengan analogi sederhana
```

```text
jelaskan bedanya embedding, vector database, dan fine-tuning
```

```text
saya web developer, jelaskan cara kerja backend untuk AI lokal
```

### 2. Membaca dan Memahami Project

Codex bisa memeriksa struktur project sebelum memberi saran.

Contoh prompt:

```text
tolong baca struktur project ini dan jelaskan arsitekturnya
```

```text
di project ini backend dan frontend memakai stack apa?
```

```text
cari file yang mengatur konfigurasi model AI
```

### 3. Membuat atau Mengedit File

Codex bisa membuat file baru atau mengubah file yang sudah ada.

Contoh prompt:

```text
buatkan dokumentasi setup project di README.md
```

```text
tambahkan endpoint baru untuk menyimpan memori
```

```text
refactor fungsi ini agar lebih mudah dibaca
```

Saat mengedit file, Codex harus menjaga perubahan tetap relevan dengan permintaan dan tidak menghapus perubahan lain tanpa izin.

### 4. Menjalankan Command

Codex bisa menjalankan command untuk mengecek project.

Contoh:

```text
jalankan test project ini
```

```text
cek apakah ada script lint di package.json
```

```text
jalankan build dan perbaiki error jika ada
```

Jika command membutuhkan akses khusus, network, atau izin di luar sandbox, Codex akan meminta approval terlebih dahulu.

### 5. Debugging

Codex bisa membantu mencari penyebab error.

Contoh prompt:

```text
ini error saat npm run dev, bantu cari penyebabnya
```

```text
fitur chat tidak mengirim respons dari backend, debug alurnya
```

```text
kenapa embedding tidak tersimpan ke database?
```

Untuk debugging yang baik, Codex biasanya akan:

- Membaca pesan error.
- Mencari file terkait.
- Memeriksa alur data.
- Menjalankan command verifikasi.
- Mengusulkan atau menerapkan perbaikan.

### 6. Code Review

Jika diminta review, Codex akan berperan seperti reviewer teknis.

Contoh prompt:

```text
review perubahan saya sebelum commit
```

```text
review arsitektur memory system ini
```

```text
cek apakah implementasi RAG ini punya risiko bug
```

Prioritas review:

- Bug.
- Risiko regresi.
- Masalah keamanan.
- Kekurangan validasi.
- Kekurangan test.
- Desain yang sulit dirawat.

### 7. Membuat Roadmap dan Dokumentasi

Codex bisa membantu mengubah ide menjadi dokumen teknis.

Contoh prompt:

```text
buat roadmap pengembangan personal AI lokal
```

```text
jadikan penjelasan ini sebagai file markdown
```

```text
buat dokumentasi arsitektur backend
```

Contoh file yang cocok dibuat:

- `README.md`
- `architecture.md`
- `roadmap.md`
- `tutorial_codex.md`
- `rencana-pengembangan-cyrene.md`

## Pola Prompt yang Efektif

Prompt yang baik memberi tujuan, konteks, dan batasan.

Kurang jelas:

```text
buat AI
```

Lebih jelas:

```text
saya ingin membuat personal AI lokal dengan Ollama, backend Node.js, dan frontend React. Tolong buatkan roadmap implementasi bertahap untuk v0.1
```

Kurang jelas:

```text
perbaiki bug
```

Lebih jelas:

```text
saat user mengirim chat, frontend berhasil memanggil API, tapi respons dari Ollama tidak muncul. Tolong debug dari frontend ke backend
```

Kurang jelas:

```text
rapikan kode
```

Lebih jelas:

```text
refactor fungsi saveMemory agar validasi input dan penyimpanan database dipisah, tanpa mengubah behavior API
```

## Contoh Workflow dengan Codex

### Workflow Belajar

```text
jelaskan konsep RAG untuk web developer
```

Lanjutkan dengan:

```text
buat contoh implementasi RAG sederhana memakai Node.js dan SQLite
```

Lanjutkan dengan:

```text
jelaskan setiap bagian kode itu
```

### Workflow Pengembangan Fitur

```text
baca struktur project ini dan cari tempat terbaik untuk menambahkan fitur memory
```

Lanjutkan dengan:

```text
implementasikan endpoint POST /memory untuk menyimpan memori
```

Lanjutkan dengan:

```text
tambahkan test untuk endpoint tersebut
```

Lanjutkan dengan:

```text
jalankan test dan perbaiki jika gagal
```

### Workflow Review

```text
review perubahan saya di git diff
```

Lanjutkan dengan:

```text
perbaiki temuan yang severity-nya tinggi
```

## Hal yang Bisa Dilakukan Codex

Codex cocok untuk:

- Membantu belajar konsep teknis.
- Membaca project dan menjelaskan strukturnya.
- Membuat rencana implementasi.
- Menulis kode.
- Mengedit file.
- Membuat dokumentasi.
- Menjalankan test.
- Mencari bug.
- Mereview perubahan.
- Membantu migrasi atau refactor bertahap.

## Hal yang Tidak Ideal untuk Codex

Codex tidak ideal untuk:

- Mengambil keputusan produk tanpa arahan.
- Menebak kebutuhan yang belum dijelaskan.
- Menjamin kode benar tanpa test atau verifikasi.
- Mengakses layanan eksternal tanpa izin.
- Mengubah file di luar workspace tanpa approval.
- Menjadi satu-satunya sumber kebenaran untuk topik yang sangat baru tanpa verifikasi.

Untuk informasi yang bisa berubah cepat, seperti versi library terbaru, harga, regulasi, atau dokumentasi API terbaru, sebaiknya minta Codex melakukan verifikasi dari sumber resmi jika tersedia.

## Sandbox dan Keamanan

Codex berjalan dengan pembatasan akses. Ini disebut sandbox.

Tujuannya:

- Membatasi file yang bisa dibaca atau ditulis.
- Mengurangi risiko command yang tidak diinginkan.
- Meminta approval untuk aksi tertentu.
- Menjaga perubahan tetap berada di workspace.

Pada Linux, sandbox bisa memakai `bubblewrap`. Jika `bubblewrap` tidak ditemukan, Codex bisa memakai versi bawaan jika tersedia. Setelah `bubblewrap` terpasang di sistem, Codex dapat memakai utilitas tersebut untuk isolasi proses.

## Cara Meminta Codex Mengedit dengan Aman

Gunakan instruksi yang jelas:

```text
ubah hanya file backend/memory.ts
```

```text
jangan ubah API response yang sudah ada
```

```text
tambahkan test tanpa refactor besar
```

```text
buat dokumentasi baru, jangan edit README dulu
```

Jika ada file penting, beri tahu:

```text
jangan ubah docker-compose.yaml
```

## Cara Meminta Codex Menjelaskan Perubahan

Contoh prompt:

```text
jelaskan perubahan yang barusan dibuat
```

```text
kenapa pendekatan ini dipilih?
```

```text
apa risiko dari implementasi ini?
```

```text
bagian mana yang perlu saya pelajari dulu?
```

## Peran Codex dalam Project Cyrene

Untuk project Cyrene, Codex bisa dipakai sebagai mentor pengembangan.

Peran Codex:

- Menjelaskan konsep AI lokal.
- Membantu desain arsitektur Cyrene.
- Membuat roadmap dan dokumentasi.
- Membantu implementasi frontend dan backend.
- Membantu membuat memory system.
- Membantu menghubungkan Ollama.
- Membantu membangun RAG.
- Membantu menulis test.
- Membantu review keamanan tools lokal.

Peran Cyrene:

- Menjadi personal AI lokal.
- Menyimpan pengetahuan user.
- Menggunakan memori dan knowledge base untuk menjawab.
- Berjalan sesuai aturan perilaku yang ditentukan user.

Peran user:

- Menentukan tujuan.
- Memberikan arahan.
- Memahami keputusan teknis.
- Mengontrol data yang disimpan.
- Memberi feedback atas jawaban dan perilaku AI.

## Roadmap Belajar Codex

### Tahap 1: Percakapan Dasar

Latihan:

- Minta Codex menjelaskan konsep.
- Minta Codex membuat ringkasan.
- Minta Codex mengubah penjelasan menjadi Markdown.

Target:

- Terbiasa memberi instruksi yang jelas.
- Paham perbedaan bertanya dan meminta aksi.

### Tahap 2: Membaca Project

Latihan:

- Minta Codex membaca struktur folder.
- Minta Codex menjelaskan fungsi setiap folder.
- Minta Codex mencari file tertentu.

Target:

- Paham bagaimana Codex mengambil konteks dari project.

### Tahap 3: Edit Kecil

Latihan:

- Minta Codex membuat file dokumentasi.
- Minta Codex menambahkan komentar teknis kecil.
- Minta Codex memperbaiki typo atau format.

Target:

- Percaya diri melihat perubahan file.
- Terbiasa meminta batasan edit.

### Tahap 4: Implementasi Fitur

Latihan:

- Minta Codex menambahkan endpoint sederhana.
- Minta Codex membuat komponen UI kecil.
- Minta Codex menambahkan validasi input.

Target:

- Memahami alur dari ide ke kode.
- Membiasakan test setelah perubahan.

### Tahap 5: Review dan Debug

Latihan:

- Minta Codex review `git diff`.
- Minta Codex menjalankan test.
- Minta Codex memperbaiki error build.

Target:

- Memakai Codex sebagai partner teknis, bukan hanya generator kode.

## Checklist Penggunaan Harian

Sebelum meminta Codex mengerjakan sesuatu:

- Jelaskan tujuan.
- Beri konteks.
- Sebutkan batasan.
- Minta verifikasi jika perlu.
- Review hasil sebelum lanjut.

Contoh prompt harian:

```text
saya ingin menambahkan fitur memory sederhana. Tolong baca struktur backend dulu, lalu jelaskan file mana yang perlu diubah sebelum implementasi
```

```text
implementasikan fitur itu, tapi jangan ubah frontend dulu
```

```text
jalankan test yang relevan dan beri ringkasan hasilnya
```

## Kesimpulan

Codex paling berguna jika dipakai sebagai partner kerja yang diberi tujuan jelas. Untuk project Cyrene, Codex dapat membantu dari tahap belajar, desain, implementasi, debugging, dokumentasi, sampai review.

Gunakan Codex secara bertahap:

```text
bertanya
  -> membaca project
  -> membuat rencana
  -> mengedit kecil
  -> implementasi fitur
  -> test
  -> review
```

Dengan pola ini, pengguna tetap memahami sistem yang dibangun, sementara Codex membantu mempercepat proses belajar dan pengembangan.
