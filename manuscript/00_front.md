# Pendahuluan {#pendahuluan .unnumbered}

## Untuk siapa panduan ini {.unnumbered}

Panduan ini ditulis untuk lulusan perguruan tinggi, profesional awal karier, pekerja terampil, orang yang sedang beralih karier, dan korban PHK di Indonesia. Fokusnya adalah pekerjaan remote dan freelance internasional yang **sah**. Panduan ini bukan janji penghasilan. Isinya peta kerja: di mana peluangnya, cara masuk, cara meningkatkan peluang, kesalahan yang harus dihindari, dan langkah yang perlu diambil berikutnya.

## Cara membaca label bukti {.unnumbered}

Setiap klaim penting di buku ini diberi label agar Anda tahu seberapa kuat dasarnya:

| Label | Arti | Contoh |
|---|---|---|
| **FAKTA RESMI** | Dinyatakan langsung oleh platform/lembaga di halaman resmi, dokumentasi, atau listing resminya | Mercor mencantumkan Indonesia dalam daftar negara pembayaran Stripe |
| **PENGALAMAN INDIVIDU** | Cerita satu orang di Reddit, Glassdoor, Trustpilot, Blind, atau forum. Bukan statistik | "Saya selesai AI interview lalu tidak ada kabar" |
| **PIHAK KETIGA** | Dilaporkan media, agregator lowongan, atau situs ulasan yang bisa dicek, bukan oleh platform itu sendiri | Laporan media soal restrukturisasi Scale AI (Des 2026) |
| **REKOMENDASI EDITORIAL** | Saran tim penulis berdasarkan pola yang berulang di beberapa sumber independen | "Siapkan dua versi CV: master dan versi per-JD" |
| **ASUMSI INDUSTRI** | Pembacaan tim penulis tentang cara kerja pasar AI training. Masuk akal, tetapi belum terbukti (dipakai di Bab 2 dan 3) | "Proyek yang ramai direkrut minggu ini kemungkinan masih punya kuota" |

Kekuatan bukti di direktori dan basis data bukti ditandai **Kuat / Sedang / Lemah**. *Kuat* berarti ada sumber resmi atau beberapa sumber independen yang konsisten. *Sedang* berarti ada sumber pihak ketiga yang kredibel atau listing yang bisa dicek. *Lemah* berarti hanya ada satu sumber pihak ketiga atau anekdot. Pola yang muncul dari cerita individu **bukan tingkat keberhasilan**. Buku ini tidak memuat angka "persentase diterima" yang tidak dipublikasikan secara resmi.

## Metodologi riset {.unnumbered}

- **Periode riset:** verifikasi awal dilakukan pada 21 Oktober 2026. Bab 2 (Strategi Melamar Pekerjaan AI) dan Bab 3 (Direktori Platform AI Training Bertingkat) ditambahkan dan diverifikasi ulang pada 22 Desember 2026. Sumber yang diprioritaskan berasal dari 2024–2026.
- **Metode:** pencarian web terarah atas halaman resmi (help center, dokumentasi, papan lowongan resmi seperti Lever/Greenhouse), media, agregator lowongan, dan diskusi komunitas (Reddit, Glassdoor, Trustpilot, Blind, Upwork Community). Lingkungan riset tidak mengizinkan pengunduhan halaman secara langsung. Karena itu, setiap URL diverifikasi lewat indeks mesin pencari dan cuplikan isinya. Keterbatasan ini dijelaskan di `FACT_CHECK.md`.
- **Aturan:** tidak ada lowongan, testimoni, angka gaji, atau pertanyaan wawancara yang dikarang. Informasi yang tidak bisa dikonfirmasi ditulis **"Belum terverifikasi"**. Contoh pertanyaan wawancara dan proposal di buku ini adalah **buatan tim editorial** untuk latihan, bukan bocoran assessment.
- **Rujukan metodologis:** prinsip informational interview, penulisan CV berbasis pencapaian, dan perencanaan karier mengacu pada materi publik dari kantor karier Harvard dan Stanford ([Harvard FAS Mignone Center](https://careerservices.fas.harvard.edu/resources/harvard-college-guide-to-making-connections-2/), [Harvard GSE](https://cso.gse.harvard.edu/resource/infointerviewingtipsheetpdf), [Stanford Alumni Career Connections](https://alumni.stanford.edu/career-connections/acing-the-career-conversation-what-to-do-before-during-and-after)). Materi itu dipakai sebagai acuan metode. Isinya tidak disalin, dan buku ini tidak berafiliasi dengan kedua universitas tersebut.

## Yang baru di edisi Desember 2026 {.unnumbered}

- **Fokus utama sekarang pekerjaan AI:** Bab 2 berisi sembilan strategi melamar AI training, AI evaluation, data annotation, human feedback, dan domain expert. Bab 3 berisi direktori bertingkat (Tier 1–3).
- **Fakta terbaru Desember 2026:** CrowdGen kini bernama Appen Experts; Mercor menjalankan program referral bagi hasil 20% dan fitur Instant Offer yang punya batas waktu; insiden keamanan Mercor dan penghentian sementara oleh sebagian klien; restrukturisasi tim frontier data Scale AI. Detail dan sumbernya ada di Bab 2–3.
- **Bagian lain tetap dipertahankan** sebagai jalur penghasilan alternatif: marketplace freelance, layanan jasa/BPO, kerja remote internasional, dan papan lowongan.
- Daftar perubahan lengkap ada di `EDITORIAL_CHANGELOG_ID.md`.

## Sepuluh temuan utama {.unnumbered}

1. **Kelayakan negara adalah filter pertama.** Dari {{TOTAL}} platform di direktori, hanya {{COUNT:Ya}} yang terkonfirmasi menerima Indonesia secara umum dan {{COUNT:Ya – per listing}} bergantung pada listing. Sisanya belum terverifikasi atau tidak menerima Indonesia. Contohnya, Prolific, Rev, dan User Interviews mempublikasikan daftar negara yang tidak mencakup Indonesia (FAKTA RESMI).
2. **Mercor adalah salah satu jalur yang paling jelas terdokumentasi untuk Indonesia.** Dokumentasi resminya mencantumkan Indonesia dalam daftar negara Stripe Connect, dan ada listing aktif berbahasa Indonesia dengan tarif yang dipublikasikan (FAKTA RESMI).
3. **Pekerjaan AI training berbahasa Indonesia ada, tetapi tarifnya sangat bervariasi.** Listing yang ditemukan berkisar dari US$2,43/jam (social media evaluator) sampai US$50/jam (audio evaluator). Faktor penentunya adalah keahlian, bukan sekadar kemampuan berbahasa.
4. **Diterima di platform tidak sama dengan mendapat pekerjaan.** "Empty queue", proyek dijeda, dan masa tunggu berminggu-minggu dilaporkan berulang kali untuk Outlier, Alignerr, dan DataAnnotation (PIHAK KETIGA + PENGALAMAN INDIVIDU).
5. **Menggunakan AI untuk mengerjakan tugas AI training adalah alasan pemutusan kontrak.** Laporan media tahun 2025 menyebut kontraktor dikeluarkan karena memakai LLM, Grammarly, atau penerjemah AI (PIHAK KETIGA, bukti kuat).
6. **AI interview kini menjadi gerbang utama.** Mercor, Alignerr ("Zara"), micro1 ("Zara"), dan Turing memakai wawancara yang direkam atau dipandu AI. Wellfound juga memperkenalkan panggilan percakapan terekam yang ikut terkirim bersama lamaran ([Wellfound](https://wellfound.com/candidates/remote)). Persiapan teknis (kamera, audio, koneksi) dan kemampuan menjelaskan isi CV secara mendalam paling sering disebut sebagai faktor penentu.
7. **Di marketplace freelance, spesialisasi mengalahkan harga murah.** Panduan resmi Upwork dan diskusi komunitas sama-sama menekankan niche, portofolio, dan dua kalimat pembuka proposal yang langsung membahas masalah klien.
8. **Biaya platform bisa memakan 10–20% pendapatan,** ditambah biaya penarikan dan konversi mata uang. Hitung pendapatan bersih, bukan pendapatan kotor.
9. **Penipuan lowongan "kerja online" di Indonesia memakai pola yang sama:** tugas like/subscribe, ajakan masuk grup Telegram, lalu permintaan deposit. OJK/Satgas PASTI telah memperingatkan modus ini (FAKTA RESMI).
10. **Penghasilan dari klien luar negeri tetap wajib dilaporkan pajaknya di Indonesia** (FAKTA RESMI DJP + PIHAK KETIGA). Siapkan NPWP dan catatan pendapatan sejak hari pertama.

## Peta panduan {.unnumbered}

| Bab | Pertanyaan yang dijawab | Hasil yang Anda dapat |
|---|---|---|
| 1. Direktori Peluang | Di mana pekerjaannya, dan apakah terbuka untuk Indonesia? | {{TOTAL}} platform terverifikasi + Matriks Kecocokan Karier |
| 2. Strategi Melamar Pekerjaan AI **(baru)** | Bagaimana menemukan proyek AI yang benar-benar aktif, mendapat referral, dan bertahan setelah diterima? | 9 strategi, template referral, 2 prompt riset dan CV, alur kerja harian/mingguan, tracker |
| 3. Direktori Platform AI Training Bertingkat **(baru)** | Platform AI mana yang mapan, mana yang spesialis, dan mana yang perlu dipantau? | {{AI_COUNT}} platform dalam 3 tier, dengan kelayakan Indonesia, tarif berlabel, dan info referral |
| 4. Cara Diterima & Memenangkan Proyek | Bagaimana proses seleksinya dan apa yang membedakan yang lolos? | Diagram alur, 15 faktor sukses, 15 pola gagal, 3 contoh proposal |
| 5. CV, LinkedIn & Portofolio dengan AI | Bagaimana menyesuaikan dokumen untuk setiap lowongan? | Workflow 7 langkah, 12 prompt, contoh sebelum/sesudah |
| 6. Persiapan Wawancara dengan AI | Bagaimana berlatih tanpa pelatih berbayar? | Perbandingan alat, prompt simulator, 44 soal latihan |
| 7. Networking & Coffee Chat | Bagaimana membangun relasi yang membuka pintu? | 10 template outreach, rencana 14 hari |
| 8. Rencana Aksi 30 Hari | Apa yang dikerjakan setiap hari? | Jadwal harian, tracker, panduan keamanan & ekspektasi penghasilan |

> **Direktori hidup.** Peluang berubah setiap minggu. Versi terbaru direktori ini akan diterbitkan di **[LIVE DIRECTORY URL]**. Data di buku ini adalah potret per 21 Oktober 2026, kecuali Bab 2–3 yang diverifikasi ulang per 22 Desember 2026.
