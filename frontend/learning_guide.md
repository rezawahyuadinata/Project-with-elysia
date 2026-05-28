# 📚 Panduan Belajar: Personal AI Dashboard

Panduan ini mengajarkan cara membangun AI Dashboard dari nol.
Kamu akan **menulis sendiri** setiap file — itu cara terbaik untuk belajar!

---

> [!IMPORTANT]
> **Urutan ini penting!** Ikuti dari Step 1 ke Step 12 secara berurutan.
> Setiap step bergantung pada step sebelumnya.

---

## 🗂️ Struktur Folder yang Akan Kita Buat

Sebelum mulai, buat folder-folder ini dulu di dalam `src/`:

```
src/
├── components/
│   ├── layout/      ← Sidebar, Header, Layout wrapper
│   ├── chat/        ← Chat bubble, input, typing indicator
│   ├── tools/       ← Kartu-kartu AI tool
│   └── ui/          ← Komponen kecil reusable (Button, Badge)
├── hooks/           ← Custom hooks (logika yang bisa dipakai ulang)
├── context/         ← Global state (data yang diakses semua komponen)
├── pages/           ← Halaman-halaman utama
└── utils/           ← Helper functions
```

**Cara buat folder di terminal:**
```bash
cd src
mkdir -p components/layout components/chat components/tools components/ui hooks context pages utils
```

---

## STEP 1 — `index.html` (Fondasi HTML & SEO)

**Konsep:** File HTML adalah "pintu masuk" aplikasi. React di-inject ke dalam `<div id="root">`.

```html
<!doctype html>
<html lang="id">
  <head>
    <meta charset="UTF-8" />

    <!-- SEO: Deskripsi yang muncul di Google -->
    <meta name="description" content="Personal AI Dashboard — chat, analisis, dan summarize dengan AI" />

    <!-- Viewport: Wajib untuk responsif di mobile -->
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <!-- Google Fonts: Import font Inter untuk typography premium -->
    <!-- preconnect = browser konek duluan ke Google sebelum download font, lebih cepat -->
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <!-- wght@400;500;600;700 = download 4 ketebalan font sekaligus -->
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
      rel="stylesheet"
    />

    <title>ZynAI — Personal AI Dashboard</title>
  </head>
  <body>
    <!-- React akan "mount" di dalam div ini -->
    <!-- Awalnya kosong, React yang mengisinya secara dinamis -->
    <div id="root"></div>

    <!-- Script utama React (tipe module = ES Modules modern) -->
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

**Yang kamu pelajari:**
- `<meta name="description">` → penting untuk SEO
- `preconnect` → optimasi loading font
- `type="module"` → JavaScript modern (ES Modules)

---

## STEP 2 — `src/index.css` (Design System / Token Warna)

**Konsep:** CSS Variables (`--nama`) adalah "token desain" — warna, ukuran, font didefinisikan sekali di `:root`, dipakai di mana saja. Ini membuat tema dark/light mudah dibuat.

```css
/* Import Tailwind v4 — satu baris ini sudah include semua utility Tailwind */
@import "tailwindcss";

/* ============================================================
   DESIGN TOKENS — Variabel CSS Global
   Didefinisikan di :root agar bisa diakses dari mana saja
   ============================================================ */
:root {
  /* --- Font --- */
  --font-sans: 'Inter', system-ui, sans-serif;

  /* --- Warna Light Mode --- */
  --color-bg:         #f4f5f9;   /* background halaman */
  --color-surface:    #ffffff;   /* background kartu/panel */
  --color-surface-2:  #f0f1f6;   /* background elemen dalam kartu */
  --color-border:     #e4e5ec;   /* warna garis border */
  --color-text:       #374151;   /* teks utama */
  --color-text-muted: #9ca3af;   /* teks sekunder (subtitle, placeholder) */
  --color-text-head:  #111827;   /* judul/heading */

  /* --- Warna Aksen (sama di dark & light) --- */
  /* Violet-Indigo gradient untuk elemen highlight */
  --color-accent:     #7c3aed;   /* violet-700 */
  --color-accent-2:   #4f46e5;   /* indigo-600 */
  --color-accent-bg:  rgba(124, 58, 237, 0.08); /* bg transparan untuk hover */

  /* --- Bayangan / Shadow --- */
  --shadow-sm:  0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.04);
  --shadow-md:  0 4px 12px rgba(0,0,0,0.08), 0 2px 6px rgba(0,0,0,0.04);
  --shadow-lg:  0 10px 30px rgba(0,0,0,0.10), 0 4px 12px rgba(0,0,0,0.05);
}

/* ============================================================
   DARK MODE — Timpa variabel yang sama
   Menggunakan prefers-color-scheme = mengikuti settingan OS
   ============================================================ */
@media (prefers-color-scheme: dark) {
  :root {
    --color-bg:         #0d0f14;   /* hampir hitam */
    --color-surface:    #161922;   /* surface sedikit lebih terang dari bg */
    --color-surface-2:  #1e2130;   /* surface level 2 */
    --color-border:     #2a2d3e;   /* border subtle di dark */
    --color-text:       #c9cdd8;   /* teks utama di dark (bukan putih penuh) */
    --color-text-muted: #6b7280;   /* teks muted di dark */
    --color-text-head:  #f1f3f9;   /* heading di dark */
    --color-accent-bg:  rgba(124, 58, 237, 0.15);

    /* Shadow lebih gelap di dark mode */
    --shadow-sm:  0 1px 3px rgba(0,0,0,0.3);
    --shadow-md:  0 4px 12px rgba(0,0,0,0.3);
    --shadow-lg:  0 10px 30px rgba(0,0,0,0.4);
  }
}

/* ============================================================
   GLOBAL STYLES — Reset & Base
   ============================================================ */
*, *::before, *::after {
  /* box-sizing: border-box — padding & border masuk ke dalam lebar elemen */
  /* Tanpa ini: width 200px + padding 20px = total 240px (membingungkan!) */
  /* Dengan ini: width 200px + padding 20px = tetap 200px (lebih intuitif) */
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  font-family: var(--font-sans);
  /* font-size: 16px default, scroll smooth untuk navigasi anchor */
  scroll-behavior: smooth;
}

body {
  background-color: var(--color-bg);
  color: var(--color-text);
  /* antialiased = font rendering lebih halus di layar HiDPI */
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  min-height: 100vh;
}

/* Reset default style link */
a {
  color: inherit;
  text-decoration: none;
}

/* Reset default style button */
button {
  cursor: pointer;
  border: none;
  background: none;
  font-family: inherit;
}

/* Scrollbar custom agar lebih elegan */
::-webkit-scrollbar {
  width: 6px;
}
::-webkit-scrollbar-track {
  background: transparent;
}
::-webkit-scrollbar-thumb {
  background: var(--color-border);
  border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover {
  background: var(--color-text-muted);
}

/* ============================================================
   UTILITY CLASSES KUSTOM
   Dibuat dengan @layer utilities agar Tailwind tahu ini utility
   ============================================================ */
@layer utilities {
  /* Gradient teks — efek teks warna-warni */
  .text-gradient {
    background: linear-gradient(135deg, var(--color-accent), var(--color-accent-2));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }

  /* Glassmorphism card — efek kaca transparan blur */
  .glass {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.1);
  }
}
```

**Yang kamu pelajari:**
- CSS Variables (`--nama: nilai`) → fondasi design system
- `@media (prefers-color-scheme: dark)` → dark mode otomatis
- `box-sizing: border-box` → cara kerja box model CSS
- `@layer utilities` → cara extend Tailwind

---

## STEP 3 — `src/utils/mockAI.js` (Mock AI Response)

**Konsep:** Isolasi logika AI di satu tempat. Ini pola "Service" — komponen UI tidak tahu apakah data berasal dari API nyata atau mock.

```javascript
// utils/mockAI.js
// ==============================================================
// File ini mensimulasikan respons dari AI.
// Ketika backend sudah ada, ganti fungsi di sini — komponen
// UI tidak perlu diubah sama sekali. (Future-proof pattern!)
// ==============================================================

// Kumpulan respons mock yang dipilih acak
const AI_RESPONSES = [
  "Tentu! Saya bisa membantu dengan itu. Berdasarkan pertanyaan kamu, ada beberapa hal yang perlu dipertimbangkan...",
  "Pertanyaan yang menarik! Mari kita bahas dari sudut pandang yang berbeda.",
  "Baik, saya mengerti maksud kamu. Berikut adalah penjelasan yang saya bisa berikan:",
  "Berdasarkan konteks yang kamu berikan, solusi terbaik adalah dengan pendekatan bertahap.",
  "Tentu! Ada beberapa cara untuk menyelesaikan ini. Cara yang paling efisien adalah...",
];

// Respons berdasarkan kata kunci
const KEYWORD_RESPONSES = {
  halo: "Halo! Selamat datang di ZynAI 👋 Ada yang bisa saya bantu hari ini?",
  "apa kabar": "Saya baik-baik saja, siap membantu! Kamu sendiri bagaimana? 😊",
  terima: "Sama-sama! Senang bisa membantu. Ada hal lain yang ingin ditanyakan?",
  bye: "Sampai jumpa! Semoga hari kamu menyenangkan 👋",
};

/**
 * Fungsi utama untuk mendapat respons AI (mock)
 *
 * @param {string} userMessage - Pesan dari user
 * @returns {Promise<string>} - Promise yang resolve ke string respons
 *
 * KENAPA Promise?
 * Karena nantinya kita akan fetch() ke API — fetch() selalu async/Promise.
 * Dengan membuat mock pakai Promise dari awal, kita bisa langsung
 * ganti isinya dengan fetch() tanpa ubah cara memakainya.
 */
export async function getAIResponse(userMessage) {
  // Cek keyword dulu (case-insensitive = tidak peduli huruf besar/kecil)
  const lowerMsg = userMessage.toLowerCase();

  for (const [keyword, response] of Object.entries(KEYWORD_RESPONSES)) {
    if (lowerMsg.includes(keyword)) {
      // Simulasi delay network (300-800ms agar terasa realistis)
      await delay(300 + Math.random() * 500);
      return response;
    }
  }

  // Kalau tidak ada keyword, pilih respons acak
  const randomResponse = AI_RESPONSES[Math.floor(Math.random() * AI_RESPONSES.length)];
  await delay(500 + Math.random() * 1000); // Delay lebih panjang untuk "berpikir"
  return randomResponse;
}

/**
 * Fungsi untuk analisis teks (mock)
 * @param {string} text - Teks yang akan dianalisis
 * @returns {Promise<Object>} - Hasil analisis
 */
export async function analyzeText(text) {
  await delay(1000 + Math.random() * 500); // Simulasi proses analisis

  // Hitung beberapa metrik sederhana dari teks nyata
  const wordCount = text.trim().split(/\s+/).length;
  const charCount = text.length;
  const sentenceCount = text.split(/[.!?]+/).filter(Boolean).length;

  return {
    wordCount,
    charCount,
    sentenceCount,
    // Nilai mock untuk metrik yang perlu AI nyata
    sentiment: ["Positif 😊", "Netral 😐", "Negatif 😞"][Math.floor(Math.random() * 3)],
    tone: ["Formal", "Informal", "Persuasif", "Informatif"][Math.floor(Math.random() * 4)],
    readability: Math.floor(60 + Math.random() * 35), // Skor 60-95
    topics: ["Teknologi", "Bisnis", "Edukasi"].slice(0, Math.floor(1 + Math.random() * 3)),
  };
}

/**
 * Fungsi untuk summarize teks (mock)
 * @param {string} text - Teks panjang yang akan diringkas
 * @param {'brief'|'detailed'} length - Panjang ringkasan
 * @returns {Promise<string>} - Ringkasan teks
 */
export async function summarizeText(text, length = "brief") {
  await delay(1200 + Math.random() * 800);

  const wordCount = text.trim().split(/\s+/).length;

  if (length === "brief") {
    return `📝 **Ringkasan Singkat** (dari ${wordCount} kata):\n\nTeks ini membahas topik utama dengan beberapa poin kunci. Intinya adalah bahwa topik yang dibahas memiliki relevansi penting dalam konteks yang diberikan, dengan implikasi yang perlu dipertimbangkan lebih lanjut.`;
  }

  return `📄 **Ringkasan Lengkap** (dari ${wordCount} kata):\n\n**Poin Utama:**\n- Teks membahas topik yang relevan dengan konteks terkini\n- Terdapat beberapa argumen pendukung yang dikemukakan\n- Kesimpulan mengarah pada solusi praktis\n\n**Detail Tambahan:**\nAnalisis mendalam menunjukkan bahwa konten ini memiliki struktur yang baik dengan flow argumentasi yang jelas.`;
}

// ============================================================
// HELPER PRIVATE (tidak di-export, hanya untuk internal file ini)
// ============================================================

/**
 * Membuat jeda waktu (simulasi network delay)
 * @param {number} ms - Milidetik
 */
function delay(ms) {
  // Promise + setTimeout = cara paling umum untuk "tunggu X milidetik"
  return new Promise(resolve => setTimeout(resolve, ms));
}
```

**Yang kamu pelajari:**
- `async/await` dan `Promise` — cara kerja operasi async di JS
- `export` vs tidak di-export — visibility control
- Isolasi logika agar mudah diganti (Service Pattern)

---

## STEP 4 — `src/context/AppContext.jsx` (Global State)

**Konsep:** Context API = "toko data global". Data disimpan di satu tempat, semua komponen bisa akses tanpa prop drilling (kirim data lewat props berlapis-lapis).

```jsx
// context/AppContext.jsx
import { createContext, useContext, useState, useCallback } from 'react';

// ============================================================
// 1. BUAT CONTEXT
// createContext() membuat "wadah" data global
// null = nilai default jika Context dipakai di luar Provider
// ============================================================
const AppContext = createContext(null);

// ============================================================
// 2. BUAT PROVIDER COMPONENT
// Provider = komponen yang "menyediakan" data ke semua anak-cucunya
// Semua komponen di dalam <AppProvider> bisa akses datanya
// ============================================================
export function AppProvider({ children }) {
  // State untuk halaman yang sedang aktif
  // Opsi: 'dashboard' | 'chat' | 'analyze' | 'summarize'
  const [activePage, setActivePage] = useState('dashboard');

  // State untuk model AI yang dipilih
  const [activeModel, setActiveModel] = useState('ZynAI Pro');

  // State sidebar (collapsed atau tidak, untuk mobile)
  const [sidebarOpen, setSidebarOpen] = useState(false);

  // useCallback = "ingat" fungsi ini, jangan buat ulang setiap render
  // Penting saat fungsi ini dipakai sebagai prop ke komponen yang di-memo
  const toggleSidebar = useCallback(() => {
    setSidebarOpen(prev => !prev);
  }, []); // [] = dependency kosong, fungsi tidak pernah berubah

  const closeSidebar = useCallback(() => {
    setSidebarOpen(false);
  }, []);

  // Kumpulkan semua "data & fungsi" yang akan dibagikan
  const value = {
    activePage,
    setActivePage,
    activeModel,
    setActiveModel,
    sidebarOpen,
    toggleSidebar,
    closeSidebar,
  };

  // children = semua komponen yang dibungkus AppProvider
  return (
    <AppContext.Provider value={value}>
      {children}
    </AppContext.Provider>
  );
}

// ============================================================
// 3. BUAT CUSTOM HOOK untuk memudahkan penggunaan
// Daripada import AppContext + useContext di setiap file,
// cukup import useApp() saja. Lebih rapi!
// ============================================================
export function useApp() {
  const context = useContext(AppContext);

  // Safety check: pastikan dipakai di dalam Provider
  if (!context) {
    throw new Error('useApp() harus dipakai di dalam <AppProvider>!');
  }

  return context;
}
```

**Yang kamu pelajari:**
- `createContext` + `useContext` → React Context API
- `useCallback` → optimasi performa
- Custom hook pattern (`useApp`) → cara reuse logic

---

## STEP 5 — `src/hooks/useChat.js` (Logic Chat)

**Konsep:** Custom Hook = fungsi yang menyimpan state dan logika terkait. Diawali dengan `use`. Ini membuat ChatPage bersih (hanya UI), logika di hook.

```javascript
// hooks/useChat.js
import { useState, useCallback, useRef, useEffect } from 'react';
import { getAIResponse } from '../utils/mockAI';

/**
 * Custom Hook untuk logika chat
 * Mengelola: daftar pesan, status loading, dan pengiriman pesan
 */
export function useChat() {
  // State daftar pesan
  // Setiap pesan: { id, role: 'user'|'ai', content, timestamp }
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: 'ai',
      content: 'Halo! Saya ZynAI, asisten AI pribadimu. Ada yang bisa saya bantu? 😊',
      timestamp: new Date(),
    }
  ]);

  // State loading: true saat menunggu respons AI
  const [isLoading, setIsLoading] = useState(false);

  // useRef = referensi ke elemen DOM tanpa memicu re-render
  // Digunakan untuk auto-scroll ke pesan terbaru
  const bottomRef = useRef(null);

  // useEffect: jalankan kode ketika `messages` berubah
  // Auto-scroll ke bawah setiap ada pesan baru
  useEffect(() => {
    // scrollIntoView: scroll sampai elemen terlihat di viewport
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]); // [messages] = jalankan ulang ketika messages berubah

  /**
   * Fungsi kirim pesan
   * useCallback agar fungsi tidak dibuat ulang setiap render
   */
  const sendMessage = useCallback(async (text) => {
    // Trim = hapus spasi di awal & akhir
    const content = text.trim();
    if (!content || isLoading) return; // Guard clause: abaikan jika kosong/loading

    // 1. Tambahkan pesan user ke daftar
    const userMessage = {
      id: Date.now(),          // ID unik menggunakan timestamp
      role: 'user',
      content,
      timestamp: new Date(),
    };

    // Cara update state array: jangan mutate langsung!
    // Selalu buat array baru dengan spread operator (...)
    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // 2. Tunggu respons dari AI (async)
      const aiContent = await getAIResponse(content);

      // 3. Tambahkan respons AI ke daftar pesan
      const aiMessage = {
        id: Date.now() + 1,
        role: 'ai',
        content: aiContent,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, aiMessage]);
    } catch (error) {
      // Error handling: tampilkan pesan error dari AI
      console.error('Error getting AI response:', error);
      setMessages(prev => [...prev, {
        id: Date.now() + 1,
        role: 'ai',
        content: 'Maaf, terjadi kesalahan. Silakan coba lagi.',
        timestamp: new Date(),
      }]);
    } finally {
      // finally: selalu dijalankan, baik try berhasil maupun gagal
      setIsLoading(false);
    }
  }, [isLoading]); // Dependency: isLoading (agar guard clause menggunakan nilai terbaru)

  // Fungsi clear chat
  const clearChat = useCallback(() => {
    setMessages([{
      id: Date.now(),
      role: 'ai',
      content: 'Chat dibersihkan! Ada yang bisa saya bantu? 😊',
      timestamp: new Date(),
    }]);
  }, []);

  // Return semua yang dibutuhkan komponen
  return { messages, isLoading, sendMessage, clearChat, bottomRef };
}
```

**Yang kamu pelajari:**
- Custom Hook (`use` prefix) — reusable stateful logic
- `useRef` — referensi DOM tanpa re-render
- `useEffect` dependency array — kapan efek dijalankan
- Immutable state update (`[...prev, newItem]`)
- `try/catch/finally` — error handling async

---

## STEP 6 — `src/components/ui/Button.jsx` (Komponen Primitif)

**Konsep:** Buat komponen reusable kecil dulu. Button dipakai di mana-mana, jadi harus fleksibel tapi konsisten.

```jsx
// components/ui/Button.jsx

/**
 * Komponen Button reusable
 *
 * Props:
 * - variant: 'primary' | 'secondary' | 'ghost' | 'danger'
 * - size: 'sm' | 'md' | 'lg'
 * - children: konten di dalam button
 * - className: class tambahan dari luar
 * - ...props: semua props HTML button lainnya (onClick, disabled, dll)
 */
export function Button({
  variant = 'primary',  // default value jika prop tidak diberikan
  size = 'md',
  children,
  className = '',
  ...props              // rest operator: tangkap semua props lain
}) {
  // Kelas base yang selalu ada di semua button
  const baseClasses = `
    inline-flex items-center justify-center gap-2
    font-medium rounded-lg
    transition-all duration-200 ease-in-out
    focus:outline-none focus:ring-2 focus:ring-offset-2
    disabled:opacity-50 disabled:cursor-not-allowed
    active:scale-[0.97]
  `;

  // Kelas berdasarkan variant (tampilan berbeda)
  const variantClasses = {
    primary: `
      bg-violet-600 text-white
      hover:bg-violet-700
      focus:ring-violet-500
    `,
    secondary: `
      bg-[var(--color-surface-2)] text-[var(--color-text)]
      border border-[var(--color-border)]
      hover:bg-[var(--color-border)]
      focus:ring-violet-500
    `,
    ghost: `
      text-[var(--color-text-muted)]
      hover:bg-[var(--color-accent-bg)] hover:text-violet-600
      focus:ring-violet-500
    `,
    danger: `
      bg-red-500/10 text-red-500
      hover:bg-red-500/20
      focus:ring-red-500
    `,
  };

  // Kelas berdasarkan size
  const sizeClasses = {
    sm: 'px-3 py-1.5 text-sm',
    md: 'px-4 py-2 text-sm',
    lg: 'px-6 py-3 text-base',
  };

  return (
    <button
      // Template literal untuk gabungkan semua class
      className={`${baseClasses} ${variantClasses[variant]} ${sizeClasses[size]} ${className}`}
      // Spread ...props agar onClick, disabled, type, dll tetap berfungsi
      {...props}
    >
      {children}
    </button>
  );
}
```

---

## STEP 7 — `src/components/layout/Sidebar.jsx`

**Konsep:** Sidebar adalah navigasi utama. Menggunakan `useApp()` untuk tahu halaman aktif dan mengubahnya.

```jsx
// components/layout/Sidebar.jsx
import { useApp } from '../../context/AppContext';

// Data navigasi — definisikan di luar komponen agar tidak dibuat ulang setiap render
const NAV_ITEMS = [
  {
    id: 'dashboard',
    label: 'Dashboard',
    // Emoji sebagai icon sederhana (kamu bisa ganti dengan SVG icon)
    icon: '⊞',
  },
  {
    id: 'chat',
    label: 'Chat AI',
    icon: '💬',
  },
  {
    id: 'analyze',
    label: 'Analisis Teks',
    icon: '🔍',
  },
  {
    id: 'summarize',
    label: 'Summarize',
    icon: '📝',
  },
];

export function Sidebar() {
  // Destructuring: ambil yang kita butuhkan dari Context
  const { activePage, setActivePage, sidebarOpen, closeSidebar } = useApp();

  const handleNavClick = (pageId) => {
    setActivePage(pageId);
    closeSidebar(); // Tutup sidebar di mobile setelah klik
  };

  return (
    <>
      {/* ── OVERLAY ── Hanya muncul di mobile ketika sidebar terbuka */}
      {/* Klik overlay = tutup sidebar */}
      {sidebarOpen && (
        <div
          className="fixed inset-0 z-20 bg-black/50 lg:hidden"
          onClick={closeSidebar}
        />
      )}

      {/* ── SIDEBAR PANEL ── */}
      <aside
        className={`
          fixed top-0 left-0 z-30 h-full w-64
          flex flex-col
          bg-[var(--color-surface)] border-r border-[var(--color-border)]
          transition-transform duration-300 ease-in-out
          lg:relative lg:translate-x-0 lg:z-auto
          ${sidebarOpen ? 'translate-x-0' : '-translate-x-full'}
        `}
      >
        {/* ── LOGO / BRAND ── */}
        <div className="flex items-center gap-3 px-6 py-5 border-b border-[var(--color-border)]">
          {/* Logo bulat dengan gradient */}
          <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-violet-500 to-indigo-600 flex items-center justify-center">
            <span className="text-white text-sm font-bold">Z</span>
          </div>
          <div>
            <p className="font-semibold text-[var(--color-text-head)] text-sm">ZynAI</p>
            <p className="text-xs text-[var(--color-text-muted)]">Personal Assistant</p>
          </div>
        </div>

        {/* ── NAVIGASI ── */}
        <nav className="flex-1 p-3 space-y-1">
          <p className="px-3 py-2 text-xs font-semibold text-[var(--color-text-muted)] uppercase tracking-wider">
            Menu
          </p>

          {/* Map: render satu elemen untuk setiap item di array */}
          {NAV_ITEMS.map((item) => {
            // Cek apakah item ini yang sedang aktif
            const isActive = activePage === item.id;

            return (
              <button
                key={item.id}  // key: wajib di dalam map(), bantu React track perubahan
                onClick={() => handleNavClick(item.id)}
                className={`
                  w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm
                  transition-all duration-200
                  ${isActive
                    // Conditional class: style berbeda jika aktif
                    ? 'bg-violet-500/10 text-violet-600 font-medium'
                    : 'text-[var(--color-text)] hover:bg-[var(--color-surface-2)]'
                  }
                `}
              >
                <span className="text-lg">{item.icon}</span>
                <span>{item.label}</span>

                {/* Indikator aktif: garis kecil di kanan */}
                {isActive && (
                  <div className="ml-auto w-1.5 h-1.5 rounded-full bg-violet-500" />
                )}
              </button>
            );
          })}
        </nav>

        {/* ── FOOTER SIDEBAR ── */}
        <div className="p-4 border-t border-[var(--color-border)]">
          <div className="flex items-center gap-3 px-2">
            {/* Avatar user */}
            <div className="w-8 h-8 rounded-full bg-gradient-to-br from-emerald-400 to-teal-500 flex items-center justify-center flex-shrink-0">
              <span className="text-white text-xs font-bold">R</span>
            </div>
            <div className="min-w-0">
              <p className="text-sm font-medium text-[var(--color-text-head)] truncate">Reza</p>
              <p className="text-xs text-[var(--color-text-muted)] truncate">Pro Plan</p>
            </div>
          </div>
        </div>
      </aside>
    </>
  );
}
```

---

## STEP 8 — `src/components/layout/Header.jsx`

```jsx
// components/layout/Header.jsx
import { useApp } from '../../context/AppContext';

// Label halaman yang tampil di header
const PAGE_LABELS = {
  dashboard: 'Dashboard',
  chat: 'Chat AI',
  analyze: 'Analisis Teks',
  summarize: 'Summarize',
};

// Model AI yang tersedia (mock)
const AI_MODELS = ['ZynAI Lite', 'ZynAI Pro', 'ZynAI Max'];

export function Header() {
  const { activePage, activeModel, setActiveModel, toggleSidebar } = useApp();

  return (
    <header className="
      sticky top-0 z-10
      flex items-center justify-between
      h-14 px-4 md:px-6
      bg-[var(--color-surface)]/80
      backdrop-blur-md
      border-b border-[var(--color-border)]
    ">
      {/* ── KIRI: Hamburger + Judul halaman ── */}
      <div className="flex items-center gap-3">
        {/* Hamburger button, hanya tampil di mobile (lg:hidden) */}
        <button
          onClick={toggleSidebar}
          className="lg:hidden p-2 rounded-lg hover:bg-[var(--color-surface-2)] text-[var(--color-text-muted)] transition-colors"
          aria-label="Toggle sidebar"
        >
          {/* SVG icon hamburger */}
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <line x1="3" y1="6" x2="21" y2="6" />
            <line x1="3" y1="12" x2="21" y2="12" />
            <line x1="3" y1="18" x2="21" y2="18" />
          </svg>
        </button>

        <h1 className="text-base font-semibold text-[var(--color-text-head)]">
          {/* Lookup objek berdasarkan key */}
          {PAGE_LABELS[activePage]}
        </h1>
      </div>

      {/* ── KANAN: Model selector + Status ── */}
      <div className="flex items-center gap-2 md:gap-3">
        {/* Model selector dropdown */}
        <select
          value={activeModel}
          onChange={(e) => setActiveModel(e.target.value)}
          className="
            text-xs md:text-sm px-2 md:px-3 py-1.5 rounded-lg
            bg-[var(--color-surface-2)] text-[var(--color-text)]
            border border-[var(--color-border)]
            focus:outline-none focus:ring-2 focus:ring-violet-500/50
            cursor-pointer transition-colors
          "
        >
          {AI_MODELS.map(model => (
            <option key={model} value={model}>{model}</option>
          ))}
        </select>

        {/* Indikator status online */}
        <div className="flex items-center gap-1.5 px-2 py-1.5 rounded-lg bg-emerald-500/10">
          {/* Titik hijau beranimasi (pulse) */}
          <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
          <span className="text-xs font-medium text-emerald-600 hidden sm:inline">Online</span>
        </div>
      </div>
    </header>
  );
}
```

---

## STEP 9 — `src/components/layout/MainLayout.jsx`

```jsx
// components/layout/MainLayout.jsx
import { Sidebar } from './Sidebar';
import { Header } from './Header';

/**
 * Layout utama yang membungkus semua halaman
 * Struktur: Sidebar (kiri) | Main Content (kanan)
 */
export function MainLayout({ children }) {
  return (
    // Flex horizontal: sidebar di kiri, konten di kanan
    <div className="flex h-screen overflow-hidden bg-[var(--color-bg)]">

      {/* Sidebar — lebar tetap 256px (w-64) */}
      <Sidebar />

      {/* Area konten utama — flex-1 = ambil sisa ruang yang ada */}
      <div className="flex-1 flex flex-col min-w-0 overflow-hidden">

        {/* Header selalu di atas */}
        <Header />

        {/* Konten halaman — overflow-y-auto agar bisa scroll */}
        <main className="flex-1 overflow-y-auto">
          {children}
        </main>

      </div>
    </div>
  );
}
```

---

## STEP 10 — `src/components/chat/ChatMessage.jsx`

```jsx
// components/chat/ChatMessage.jsx

/**
 * Satu gelembung pesan dalam chat
 *
 * Props:
 * - message: { id, role, content, timestamp }
 */
export function ChatMessage({ message }) {
  // Shorthand: apakah pesan ini dari user?
  const isUser = message.role === 'user';

  // Format waktu: jam:menit (00:00)
  const timeStr = message.timestamp.toLocaleTimeString('id-ID', {
    hour: '2-digit',
    minute: '2-digit',
  });

  return (
    <div className={`
      flex gap-3 mb-4
      ${isUser ? 'flex-row-reverse' : 'flex-row'}
    `}>

      {/* Avatar */}
      <div className={`
        w-8 h-8 rounded-full flex-shrink-0 flex items-center justify-center text-sm font-bold text-white
        ${isUser
          ? 'bg-gradient-to-br from-emerald-400 to-teal-500'
          : 'bg-gradient-to-br from-violet-500 to-indigo-600'
        }
      `}>
        {isUser ? 'R' : 'Z'}
      </div>

      {/* Konten pesan */}
      <div className={`flex flex-col max-w-[75%] ${isUser ? 'items-end' : 'items-start'}`}>

        {/* Gelembung pesan */}
        <div className={`
          px-4 py-3 rounded-2xl text-sm leading-relaxed
          ${isUser
            ? 'bg-violet-600 text-white rounded-tr-sm'
            : 'bg-[var(--color-surface)] text-[var(--color-text)] border border-[var(--color-border)] rounded-tl-sm'
          }
        `}>
          {/* Tampilkan newline sebagai baris baru */}
          {message.content.split('\n').map((line, i) => (
            <span key={i}>
              {line}
              {/* Tambah <br> di semua baris kecuali yang terakhir */}
              {i < message.content.split('\n').length - 1 && <br />}
            </span>
          ))}
        </div>

        {/* Timestamp */}
        <span className="text-xs text-[var(--color-text-muted)] mt-1 px-1">
          {timeStr}
        </span>

      </div>
    </div>
  );
}
```

---

## STEP 11 — `src/components/chat/ChatInput.jsx`

```jsx
// components/chat/ChatInput.jsx
import { useState, useRef, useCallback } from 'react';
import { Button } from '../ui/Button';

/**
 * Input area untuk mengirim pesan
 *
 * Props:
 * - onSend: fungsi callback saat user kirim pesan
 * - isLoading: boolean, true saat AI sedang "berpikir"
 */
export function ChatInput({ onSend, isLoading }) {
  const [text, setText] = useState('');

  // useRef ke textarea untuk akses DOM langsung
  const textareaRef = useRef(null);

  const handleSubmit = useCallback(() => {
    if (!text.trim() || isLoading) return;
    onSend(text);
    setText('');         // Clear input setelah kirim
    textareaRef.current?.focus(); // Fokus balik ke textarea
  }, [text, isLoading, onSend]);

  // Kirim dengan Enter (tapi bukan Shift+Enter yang untuk baris baru)
  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault(); // Cegah default behavior (newline)
      handleSubmit();
    }
  };

  // Auto-resize textarea berdasarkan konten
  const handleChange = (e) => {
    setText(e.target.value);
    // Reset dulu baru set ke scrollHeight agar bisa mengecil juga
    e.target.style.height = 'auto';
    e.target.style.height = Math.min(e.target.scrollHeight, 160) + 'px';
  };

  return (
    <div className="p-4 border-t border-[var(--color-border)] bg-[var(--color-surface)]">
      <div className="flex items-end gap-3 max-w-4xl mx-auto">

        {/* Textarea auto-resize */}
        <div className="flex-1 relative">
          <textarea
            ref={textareaRef}
            value={text}
            onChange={handleChange}
            onKeyDown={handleKeyDown}
            placeholder="Ketik pesan... (Enter untuk kirim, Shift+Enter untuk baris baru)"
            disabled={isLoading}
            rows={1}
            className="
              w-full px-4 py-3 pr-4 rounded-xl resize-none
              bg-[var(--color-surface-2)] text-[var(--color-text)]
              border border-[var(--color-border)]
              placeholder:text-[var(--color-text-muted)]
              focus:outline-none focus:ring-2 focus:ring-violet-500/50 focus:border-violet-500/50
              disabled:opacity-60
              text-sm leading-relaxed
              transition-all duration-200
              overflow-hidden
            "
            style={{ maxHeight: '160px' }}
          />
        </div>

        {/* Tombol kirim */}
        <Button
          onClick={handleSubmit}
          disabled={!text.trim() || isLoading}
          variant="primary"
          size="md"
          className="rounded-xl flex-shrink-0"
          aria-label="Kirim pesan"
        >
          {isLoading ? (
            /* Spinner animasi saat loading */
            <svg className="animate-spin w-4 h-4" viewBox="0 0 24 24" fill="none">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.37 0 0 5.37 0 12h4z" />
            </svg>
          ) : (
            /* Icon kirim */
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <line x1="22" y1="2" x2="11" y2="13" />
              <polygon points="22 2 15 22 11 13 2 9 22 2" />
            </svg>
          )}
          <span className="hidden sm:inline">{isLoading ? 'Berpikir...' : 'Kirim'}</span>
        </Button>

      </div>
    </div>
  );
}
```

---

## STEP 12 — Semua Pages & `App.jsx`

### `src/pages/ChatPage.jsx`

```jsx
// pages/ChatPage.jsx
import { useChat } from '../hooks/useChat';
import { ChatMessage } from '../components/chat/ChatMessage';
import { ChatInput } from '../components/chat/ChatInput';
import { Button } from '../components/ui/Button';

export function ChatPage() {
  // Semua logika dari custom hook
  const { messages, isLoading, sendMessage, clearChat, bottomRef } = useChat();

  return (
    <div className="flex flex-col h-full">

      {/* Toolbar atas */}
      <div className="flex items-center justify-between px-4 md:px-6 py-3 border-b border-[var(--color-border)]">
        <div>
          <p className="text-sm text-[var(--color-text-muted)]">
            {messages.length - 1} pesan dalam sesi ini
          </p>
        </div>
        <Button variant="ghost" size="sm" onClick={clearChat}>
          🗑 Clear Chat
        </Button>
      </div>

      {/* Area pesan — flex-1 agar mengisi sisa ruang, overflow scroll */}
      <div className="flex-1 overflow-y-auto px-4 md:px-6 py-6">
        <div className="max-w-3xl mx-auto">

          {/* Render semua pesan */}
          {messages.map((msg) => (
            <ChatMessage key={msg.id} message={msg} />
          ))}

          {/* Typing indicator saat loading */}
          {isLoading && (
            <div className="flex gap-3 mb-4">
              <div className="w-8 h-8 rounded-full bg-gradient-to-br from-violet-500 to-indigo-600 flex items-center justify-center text-white text-sm font-bold flex-shrink-0">
                Z
              </div>
              <div className="px-4 py-3 rounded-2xl rounded-tl-sm bg-[var(--color-surface)] border border-[var(--color-border)]">
                {/* Animasi 3 titik "AI sedang mengetik" */}
                <div className="flex gap-1 items-center h-4">
                  {[0, 1, 2].map(i => (
                    <div
                      key={i}
                      className="w-1.5 h-1.5 rounded-full bg-[var(--color-text-muted)] animate-bounce"
                      style={{ animationDelay: `${i * 0.15}s` }}
                    />
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* Elemen tak terlihat di bawah, auto-scroll ke sini */}
          <div ref={bottomRef} />
        </div>
      </div>

      {/* Input di bawah — sticky */}
      <ChatInput onSend={sendMessage} isLoading={isLoading} />

    </div>
  );
}
```

### `src/pages/DashboardPage.jsx`

```jsx
// pages/DashboardPage.jsx
import { useApp } from '../context/AppContext';

// Data kartu fitur AI
const AI_TOOLS = [
  {
    id: 'chat',
    icon: '💬',
    title: 'Chat AI',
    description: 'Percakapan natural dengan AI. Tanya apa saja, dapatkan jawaban cerdas.',
    color: 'from-violet-500 to-purple-600',
    stats: 'Selalu tersedia',
  },
  {
    id: 'analyze',
    icon: '🔍',
    title: 'Analisis Teks',
    description: 'Analisis sentimen, tone, keterbacaan, dan topik utama dari teks kamu.',
    color: 'from-blue-500 to-indigo-600',
    stats: 'Akurasi tinggi',
  },
  {
    id: 'summarize',
    icon: '📝',
    title: 'Summarize',
    description: 'Ringkas teks panjang menjadi poin-poin penting dengan cepat.',
    color: 'from-emerald-500 to-teal-600',
    stats: 'Hemat waktu',
  },
];

// Komponen statistik kecil
function StatCard({ label, value, icon }) {
  return (
    <div className="bg-[var(--color-surface)] border border-[var(--color-border)] rounded-xl p-4">
      <div className="flex items-center justify-between mb-2">
        <span className="text-2xl">{icon}</span>
        <span className="text-xs text-[var(--color-text-muted)] bg-[var(--color-surface-2)] px-2 py-1 rounded-full">
          Hari ini
        </span>
      </div>
      <p className="text-2xl font-bold text-[var(--color-text-head)]">{value}</p>
      <p className="text-sm text-[var(--color-text-muted)] mt-0.5">{label}</p>
    </div>
  );
}

export function DashboardPage() {
  const { setActivePage } = useApp();

  return (
    <div className="p-4 md:p-6 lg:p-8 max-w-6xl mx-auto">

      {/* ── HERO SECTION ── */}
      <div className="mb-8">
        <h2 className="text-2xl md:text-3xl font-bold text-[var(--color-text-head)] mb-2">
          Selamat datang kembali, <span className="text-gradient">Reza</span> 👋
        </h2>
        <p className="text-[var(--color-text-muted)]">
          Apa yang ingin kamu kerjakan hari ini?
        </p>
      </div>

      {/* ── STATISTIK ── */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-8">
        <StatCard icon="💬" label="Total Chat" value="142" />
        <StatCard icon="🔍" label="Teks Dianalisis" value="38" />
        <StatCard icon="📝" label="Ringkasan Dibuat" value="27" />
        <StatCard icon="⚡" label="Waktu Dihemat" value="4.2j" />
      </div>

      {/* ── TOOL CARDS ── */}
      <h3 className="text-lg font-semibold text-[var(--color-text-head)] mb-4">
        Pilih Fitur AI
      </h3>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {AI_TOOLS.map((tool) => (
          <button
            key={tool.id}
            onClick={() => setActivePage(tool.id)}
            className="
              group text-left p-5 rounded-2xl
              bg-[var(--color-surface)] border border-[var(--color-border)]
              hover:border-violet-500/30 hover:shadow-lg hover:-translate-y-1
              transition-all duration-300 ease-out
            "
          >
            {/* Icon dengan gradient background */}
            <div className={`
              w-12 h-12 rounded-xl mb-4 flex items-center justify-center text-2xl
              bg-gradient-to-br ${tool.color} bg-opacity-10
            `}>
              {tool.icon}
            </div>

            <h4 className="font-semibold text-[var(--color-text-head)] mb-1">
              {tool.title}
            </h4>
            <p className="text-sm text-[var(--color-text-muted)] leading-relaxed mb-3">
              {tool.description}
            </p>

            {/* Tombol "Mulai" yang muncul saat hover */}
            <div className="flex items-center justify-between">
              <span className="text-xs text-[var(--color-text-muted)]">{tool.stats}</span>
              <span className="
                text-xs font-medium text-violet-600
                opacity-0 group-hover:opacity-100
                translate-x-2 group-hover:translate-x-0
                transition-all duration-200
              ">
                Buka →
              </span>
            </div>
          </button>
        ))}
      </div>

    </div>
  );
}
```

### `src/pages/AnalyzePage.jsx`

```jsx
// pages/AnalyzePage.jsx
import { useState } from 'react';
import { analyzeText } from '../utils/mockAI';
import { Button } from '../components/ui/Button';

// Komponen progress bar
function ScoreBar({ label, value, max = 100, color = 'bg-violet-500' }) {
  const percent = Math.round((value / max) * 100);
  return (
    <div>
      <div className="flex justify-between text-sm mb-1.5">
        <span className="text-[var(--color-text-muted)]">{label}</span>
        <span className="font-medium text-[var(--color-text-head)]">{value}/{max}</span>
      </div>
      <div className="h-2 bg-[var(--color-surface-2)] rounded-full overflow-hidden">
        {/* Width dinamis berdasarkan persentase */}
        <div
          className={`h-full ${color} rounded-full transition-all duration-700 ease-out`}
          style={{ width: `${percent}%` }}
        />
      </div>
    </div>
  );
}

export function AnalyzePage() {
  const [inputText, setInputText] = useState('');
  const [result, setResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleAnalyze = async () => {
    if (!inputText.trim() || isLoading) return;
    setIsLoading(true);
    setResult(null); // Reset hasil sebelumnya

    try {
      const data = await analyzeText(inputText);
      setResult(data);
    } catch (err) {
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="p-4 md:p-6 lg:p-8 max-w-4xl mx-auto">
      <div className="mb-6">
        <h2 className="text-xl font-bold text-[var(--color-text-head)]">Analisis Teks</h2>
        <p className="text-sm text-[var(--color-text-muted)] mt-1">
          Paste atau ketik teks yang ingin dianalisis
        </p>
      </div>

      {/* Input area */}
      <div className="bg-[var(--color-surface)] border border-[var(--color-border)] rounded-2xl overflow-hidden mb-4">
        <textarea
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          placeholder="Masukkan teks yang ingin dianalisis di sini..."
          rows={8}
          className="
            w-full p-4 resize-none
            bg-transparent text-[var(--color-text)] text-sm
            placeholder:text-[var(--color-text-muted)]
            focus:outline-none
          "
        />
        <div className="flex items-center justify-between px-4 py-3 border-t border-[var(--color-border)]">
          <span className="text-xs text-[var(--color-text-muted)]">
            {inputText.trim().split(/\s+/).filter(Boolean).length} kata
          </span>
          <Button onClick={handleAnalyze} disabled={!inputText.trim() || isLoading}>
            {isLoading ? '⏳ Menganalisis...' : '🔍 Analisis'}
          </Button>
        </div>
      </div>

      {/* Hasil analisis — hanya tampil jika result ada */}
      {result && (
        <div className="bg-[var(--color-surface)] border border-[var(--color-border)] rounded-2xl p-5 space-y-5 animate-fade-in">
          <h3 className="font-semibold text-[var(--color-text-head)]">Hasil Analisis</h3>

          {/* Statistik angka */}
          <div className="grid grid-cols-3 gap-3">
            {[
              { label: 'Kata', value: result.wordCount },
              { label: 'Karakter', value: result.charCount },
              { label: 'Kalimat', value: result.sentenceCount },
            ].map(stat => (
              <div key={stat.label} className="text-center p-3 rounded-xl bg-[var(--color-surface-2)]">
                <p className="text-2xl font-bold text-[var(--color-text-head)]">{stat.value}</p>
                <p className="text-xs text-[var(--color-text-muted)]">{stat.label}</p>
              </div>
            ))}
          </div>

          {/* Sentiment & Tone */}
          <div className="grid grid-cols-2 gap-3">
            {[
              { label: 'Sentimen', value: result.sentiment },
              { label: 'Tone', value: result.tone },
            ].map(item => (
              <div key={item.label} className="p-3 rounded-xl bg-[var(--color-surface-2)]">
                <p className="text-xs text-[var(--color-text-muted)] mb-1">{item.label}</p>
                <p className="font-medium text-[var(--color-text-head)]">{item.value}</p>
              </div>
            ))}
          </div>

          {/* Score bar */}
          <ScoreBar label="Keterbacaan" value={result.readability} />

          {/* Topics */}
          <div>
            <p className="text-sm text-[var(--color-text-muted)] mb-2">Topik Utama</p>
            <div className="flex flex-wrap gap-2">
              {result.topics.map(topic => (
                <span
                  key={topic}
                  className="px-3 py-1 rounded-full text-xs font-medium bg-violet-500/10 text-violet-600 border border-violet-500/20"
                >
                  {topic}
                </span>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
```

### `src/pages/SummarizePage.jsx`

```jsx
// pages/SummarizePage.jsx
import { useState } from 'react';
import { summarizeText } from '../utils/mockAI';
import { Button } from '../components/ui/Button';

export function SummarizePage() {
  const [inputText, setInputText] = useState('');
  const [summaryLength, setSummaryLength] = useState('brief');
  const [result, setResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleSummarize = async () => {
    if (!inputText.trim() || isLoading) return;
    setIsLoading(true);
    setResult(null);
    try {
      const summary = await summarizeText(inputText, summaryLength);
      setResult(summary);
    } catch (err) {
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="p-4 md:p-6 lg:p-8 max-w-4xl mx-auto">
      <div className="mb-6">
        <h2 className="text-xl font-bold text-[var(--color-text-head)]">Summarize Teks</h2>
        <p className="text-sm text-[var(--color-text-muted)] mt-1">Paste teks panjang, dapatkan ringkasan instan</p>
      </div>

      {/* Pilihan panjang ringkasan */}
      <div className="flex gap-2 mb-4">
        {['brief', 'detailed'].map(opt => (
          <button
            key={opt}
            onClick={() => setSummaryLength(opt)}
            className={`
              px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200
              ${summaryLength === opt
                ? 'bg-violet-600 text-white'
                : 'bg-[var(--color-surface-2)] text-[var(--color-text)] border border-[var(--color-border)] hover:border-violet-500/30'
              }
            `}
          >
            {opt === 'brief' ? '⚡ Singkat' : '📄 Lengkap'}
          </button>
        ))}
      </div>

      {/* Input */}
      <div className="bg-[var(--color-surface)] border border-[var(--color-border)] rounded-2xl overflow-hidden mb-4">
        <textarea
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          placeholder="Paste teks panjang yang ingin diringkas..."
          rows={10}
          className="w-full p-4 resize-none bg-transparent text-[var(--color-text)] text-sm placeholder:text-[var(--color-text-muted)] focus:outline-none"
        />
        <div className="flex justify-end px-4 py-3 border-t border-[var(--color-border)]">
          <Button onClick={handleSummarize} disabled={!inputText.trim() || isLoading}>
            {isLoading ? '⏳ Meringkas...' : '📝 Ringkas Sekarang'}
          </Button>
        </div>
      </div>

      {/* Hasil ringkasan */}
      {result && (
        <div className="bg-[var(--color-surface)] border border-violet-500/30 rounded-2xl p-5">
          <div className="flex items-center gap-2 mb-3">
            <span className="text-lg">✨</span>
            <h3 className="font-semibold text-[var(--color-text-head)]">Ringkasan</h3>
          </div>
          <p className="text-sm text-[var(--color-text)] leading-relaxed whitespace-pre-line">
            {result}
          </p>
        </div>
      )}
    </div>
  );
}
```

### `src/App.jsx` (Perakit Semua Komponen)

```jsx
// App.jsx — File utama yang merakit semua bagian
import { AppProvider, useApp } from './context/AppContext';
import { MainLayout } from './components/layout/MainLayout';
import { DashboardPage } from './pages/DashboardPage';
import { ChatPage } from './pages/ChatPage';
import { AnalyzePage } from './pages/AnalyzePage';
import { SummarizePage } from './pages/SummarizePage';
import './index.css';

// Router sederhana berbasis state (tanpa library seperti React Router)
function AppRouter() {
  const { activePage } = useApp();

  // Object lookup (lebih rapi daripada switch/if-else panjang)
  const pages = {
    dashboard: <DashboardPage />,
    chat: <ChatPage />,
    analyze: <AnalyzePage />,
    summarize: <SummarizePage />,
  };

  // Render halaman yang aktif, fallback ke dashboard
  return pages[activePage] ?? <DashboardPage />;
}

// Komponen App utama
function App() {
  return (
    // Provider membungkus segalanya agar semua komponen bisa akses Context
    <AppProvider>
      <MainLayout>
        <AppRouter />
      </MainLayout>
    </AppProvider>
  );
}

export default App;
```

### `src/main.jsx` (Entry Point)

```jsx
// main.jsx — Entry point, tidak perlu diubah banyak
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'

createRoot(document.getElementById('root')).render(
  // StrictMode: aktifkan warning ekstra saat development
  // Komponen dipanggil 2x di dev mode untuk deteksi side effects
  <StrictMode>
    <App />
  </StrictMode>,
)
```

---

## 🚀 Cara Jalankan

```bash
# Di folder frontend
npm run dev
```

Buka `http://localhost:5173`

---

## 📋 Urutan Implementasi yang Disarankan

| # | File | Konsep Utama |
|---|------|-------------|
| 1 | `index.html` | SEO, Google Fonts |
| 2 | `src/index.css` | CSS Variables, Design Tokens |
| 3 | `src/utils/mockAI.js` | async/await, Service Pattern |
| 4 | `src/context/AppContext.jsx` | Context API, useCallback |
| 5 | `src/hooks/useChat.js` | Custom Hook, useRef, useEffect |
| 6 | `src/components/ui/Button.jsx` | Reusable Component, Props |
| 7 | `src/components/layout/Sidebar.jsx` | Array.map, Conditional Class |
| 8 | `src/components/layout/Header.jsx` | select element, SVG |
| 9 | `src/components/layout/MainLayout.jsx` | Layout Pattern |
| 10 | `src/components/chat/ChatMessage.jsx` | Conditional Rendering |
| 11 | `src/components/chat/ChatInput.jsx` | Event Handling, useRef |
| 12 | Semua Pages + `App.jsx` | Assembly, Routing |

> [!TIP]
> Setelah setiap file, jalankan `npm run dev` dan cek apakah error. Jangan tunggu sampai semua selesai baru dicek!

> [!NOTE]
> Kalau ada yang bingung di bagian tertentu, tanyakan! Saya siap jelaskan lebih dalam.
