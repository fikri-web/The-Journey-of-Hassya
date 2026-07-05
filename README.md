# The Journey of Hassya 🎓✨
> **Sebuah Game Visual Novel Interaktif & Simulasi Logika Kehidupan Mahasiswa Rantau**

![The Journey of Hassya Banner](logiclabs_banner.jpg)

[![Ren'Py Version](https://img.shields.io/badge/Engine-Ren'Py%208.x-blueviolet?style=for-the-badge&logo=python)](https://www.renpy.org/)
[![Game Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)](https://github.com/)
[![Genre](https://img.shields.io/badge/Genre-Visual%20Novel%20%2F%20Logic-orange?style=for-the-badge)](https://github.com/)
[![Language](https://img.shields.io/badge/Language-Bahasa%20Indonesia-red?style=for-the-badge)](https://github.com/)

---

## 📖 Sinopsis

**The Journey of Hassya** mengisahkan tentang **Hassya**, seorang mahasiswi baru (maba) asal Jakarta yang harus memulai lembaran hidup baru sebagai anak rantau di Semarang. Menjadi mahasiswa mandiri ternyata tidak semudah membalikkan telapak tangan. Dari urusan memilih bus, mengatur keuangan makan sehari-hari, hingga menghadapi dosen di kampus baru, semua membutuhkan keputusan yang logis dan matang.

Apakah kamu bisa membantu Hassya bertahan hidup di kota rantauan dan lulus tantangan akademis, atau justru terjebak dalam keputusan impulsif yang berakhir dengan kegagalan (*Game Over*)?

---

## 🎮 Fitur Utama & Mekanik Game

Game ini menggabungkan elemen cerita visual novel tradisional dengan mekanik simulasi pengambilan keputusan berbasis logika:

*   💖 **Nyawa System (HP Tracker)**: Kamu memulai permainan dengan **3 Nyawa**. Setiap kali kamu mengambil keputusan yang tidak logis atau berisiko tinggi, nyawa kamu akan berkurang $1$. Jika nyawa mencapai $0$, kamu akan mendapatkan **Game Over** di chapter tersebut!
*   🏆 **Score & Points**: Poin dihitung berdasarkan ketepatan keputusanmu.
    *   **Jawaban Benar / Logis**: $+10$ Poin.
    *   **Jawaban Salah / Impulsif**: $-5$ Poin (skor minimal $0$).
*   🧠 **Interactive Logic Quizzes**: Kuis bertema kehidupan sehari-hari anak kos yang menantang logika berpikir kritis, manajemen finansial, navigasi rute jalan, hingga etika sosial di kampus.
*   🎭 **Branching Choice & Ambience**: Diiringi musik latar (*SFX* & *BGM*) yang dinamis dan visual yang menggambarkan realita kehidupan kos-kosan secara detail.

---

## 🗺️ Gambaran Chapter

Permainan ini dibagi menjadi **3 Babak Utama**:

### 🌅 Chapter 1: Langkah Pertama (Keberangkatan & Perjalanan)
*   **Misi**: Membantu Hassya berangkat tepat waktu dari rumah, memilih rute perjalanan bus yang aman menuju Semarang, dan menggunakan sisa anggaran dengan bijak.
*   **Kuis Logika**: Pemilihan rute bus yang efektif, alokasi dana darurat di perjalanan, dan memilih moda transportasi ojek saat sampai terminal.

### 🏡 Chapter 2: Adaptasi & Bertahan Hidup (Dunia Kos-Kosan)
*   **Misi**: Mengelola kehidupan mandiri pertama kali di kos. Menghindari kelaparan tapi tetap menjaga isi dompet agar tidak kering sebelum akhir bulan.
*   **Kuis Logika**: Memilih makanan yang bergizi dan ekonomis (Warung Lokal vs Restoran Franchise), beradaptasi dengan Ibu Kos, dan menjaga stabilitas keuangan harian.

### 🏫 Chapter 3: Dunia Baru (Kehidupan Kampus)
*   **Misi**: Menghadapi hari pertama kuliah. Berinteraksi dengan Satpam Kampus, Dosen, Kakak Senior, serta teman baru (**Karin** dan **Raka**).
*   **Kuis Logika**: Menjawab pertanyaan akademis dosen, menghadapi situasi sosial di lorong kampus, dan menyelesaikan ujian logika dari Pak Anton.

---

## 🛠️ Struktur Proyek

Berikut adalah struktur folder utama dari proyek game ini:

```bash
The-Journey-of-Hassya/ (LogicLabs/)
│
├── game/                    # Seluruh aset game dan script Ren'Py
│   ├── audio/               # Musik latar (BGM) & Sound Effects (SFX)
│   ├── images/              # Gambar latar belakang (BG) & Sprite Karakter
│   ├── gui/                 # Aset Antarmuka Pengguna (UI) game
│   ├── options.rpy          # Konfigurasi proyek & metadata
│   ├── screens.rpy          # Layout layar menu & UI nyawa
│   └── script.rpy           # Script cerita utama dan logika quiz (2400+ baris)
│
├── android.json             # Konfigurasi build untuk platform Android
├── bundle.keystore          # Kunci keamanan build
└── README.md                # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan Game

Untuk memainkan atau memodifikasi game ini di komputer kamu, ikuti langkah-langkah berikut:

1.  **Unduh Ren'Py SDK**:
    Download dan install versi terbaru dari [Ren'Py Official Website](https://www.renpy.org/).
2.  **Clone / Ekstrak Repositori**:
    Letakkan folder `LogicLabs` ke dalam direktori proyek Ren'Py kamu (biasanya dikonfigurasi di Ren'Py Launcher).
3.  **Buka Ren'Py Launcher**:
    Buka aplikasi Ren'Py, secara otomatis game `The Journey of Hassya` (atau nama foldernya `LogicLabs`) akan terdeteksi di daftar proyek.
4.  **Jalankan Game**:
    Pilih proyek tersebut, lalu klik **Launch Project** untuk mulai bermain.

---

## 🎨 Aset & Karakter

Berikut adalah tokoh-tokoh yang akan kamu temui dalam perjalanan Hassya:
*   👤 **Hassya**: Karakter utama, mahasiswi baru yang penuh semangat namun kadang ceroboh.
*   👵 **Ibu**: Ibu kandung Hassya yang selalu memberi nasihat hangat dari rumah.
*   🏠 **Ibu Kos**: Pemilik kos tempat Hassya tinggal yang memiliki kepribadian unik.
*   🍲 **Ibu Warung**: Penyelamat perut lapar Hassya dengan masakan rumahannya yang terjangkau.
*   👩‍🎓 **Karin & Raka**: Teman kuliah baru yang membantu Hassya beradaptasi di kampus.
*   👨‍🏫 **Pak Anton / Dosen**: Pengajar yang menguji logika berpikir akademis mahasiswa baru.

---

## 📝 Lisensi & Catatan

*   Game ini dikembangkan menggunakan mesin game open-source **Ren'Py**.
*   Seluruh musik, suara, dan gambar karakter digunakan untuk tujuan edukasi dan pengembangan game visual novel interaktif.

---
*Dibuat dengan 💖 untuk mendukung kreativitas game indie lokal. Selamat bermain dan asah logikamu bersama Hassya!*
