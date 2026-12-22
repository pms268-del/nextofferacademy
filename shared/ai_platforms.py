# -*- coding: utf-8 -*-
"""Tiered AI training & data-service platform directory, shared by both editions.

Single source of truth for:
  - the tiered directory chapter in the English (US) edition  -> render(lang="en")
  - the tiered directory chapter in the Indonesian edition     -> render(lang="id")
  - us/AI_PLATFORM_DIRECTORY.csv and AI_PLATFORM_DIRECTORY_ID.csv

Rules
  * Every entry cites sources. Facts re-checked on 2026-12-22 are dated 2026-12-22.
    Entries carried over from the October 2026 research without a fresh check keep
    their October date and say so.
  * Pay is only quoted as published by the platform, or as reported by the cited
    source, and is labelled as such. No contributor counts are invented; counts that
    appear are company claims and are labelled as claims.
  * Tiers are a qualitative editorial ranking (see METHOD_EN / METHOD_ID), not a
    popularity ranking and not a measure of your chance of finding work.
"""
import csv

CHECKED = "2026-12-22"
OCT_US = "2026-10-22 (not re-checked in Dec)"
OCT_ID = "2026-10-21 (tidak dicek ulang Des)"

TIER_LABEL = {
    "en": {1: "Tier 1", 2: "Tier 2", 3: "Tier 3"},
    "id": {1: "Tier 1", 2: "Tier 2", 3: "Tier 3"},
}

METHOD_EN = """**How the tiers were assigned (qualitative method).** No independent source publishes reliable contributor counts or popularity rankings for these platforms, and company figures are marketing claims. So the tiers use four observable indicators, each checked against the cited sources: (1) **public disclosures**: a company statement about network size, funding, or revenue reported by a credible outlet; (2) **recruitment reach**: how many listings, countries, and domains we found in official job boards and aggregators; (3) **industry presence**: press coverage, named AI-lab clients, and years of operation; (4) **diversity of opportunities**: generalist and specialist, language and STEM, beginner and expert. **Tier 1** scores high on most indicators. **Tier 2** is established or fast-growing but narrower (specialist, language-led, or expert-only). **Tier 3** is smaller, newer, or has thin and conflicting public information. A platform's tier says nothing about whether it has a project for *you* right now. A Tier 3 platform with an open project in your exact field beats a Tier 1 platform with an empty queue."""

METHOD_ID = """**Cara menentukan tier (metode kualitatif).** Tidak ada sumber independen yang menerbitkan jumlah kontributor atau peringkat popularitas yang andal untuk platform-platform ini, dan angka dari perusahaan adalah klaim pemasaran. Karena itu tier ditentukan dari empat indikator yang bisa diamati, masing-masing dicek terhadap sumber yang dikutip: (1) **pengungkapan publik**, yaitu pernyataan perusahaan tentang ukuran jaringan, pendanaan, atau pendapatan yang dilaporkan media kredibel; (2) **jangkauan rekrutmen**, yaitu jumlah listing, negara, dan bidang yang kami temukan di papan lowongan resmi dan agregator; (3) **kehadiran di industri**, yaitu liputan media, klien lab AI yang disebut, dan lama beroperasi; (4) **keragaman peluang**: generalis dan spesialis, bahasa dan STEM, pemula dan ahli. **Tier 1** unggul di sebagian besar indikator. **Tier 2** sudah mapan atau tumbuh cepat tetapi lebih sempit (spesialis, berbasis bahasa, atau khusus ahli). **Tier 3** lebih kecil, lebih baru, atau informasinya tipis dan saling bertentangan. Tier sebuah platform **tidak** menunjukkan apakah ada proyek untuk *Anda* saat ini. Platform Tier 3 yang sedang membuka proyek persis di bidang Anda lebih berharga daripada platform Tier 1 dengan antrean kosong."""


def P(**kw):
    return kw


PLATFORMS = [
    # ============================================================ TIER 1
    P(name="Outlier (Scale AI)", tier=1, website="https://outlier.ai", apply="https://outlier.ai/experts/all",
      cats={"en": "Generalist prompt writing and response rating; coding; STEM and other expert tracks; language and voice evaluation",
            "id": "Menulis prompt dan menilai respons (generalis); coding; jalur ahli STEM dan bidang lain; evaluasi bahasa dan suara"},
      reqs={"en": "Clear writing, strict guideline-following; expert tracks need a degree or proven experience; ID verification",
            "id": "Menulis jelas, disiplin mengikuti pedoman; jalur ahli butuh gelar atau pengalaman terbukti; verifikasi identitas"},
      geo={"en": "US: yes. Elsewhere: per project",
           "id": "Indonesia: per proyek. Listing Indonesian writer dan voice evaluator pernah terlihat (2024–2025); posting 'Indonesian Voice AI Evaluator' beredar di LinkedIn (tanpa tanggal)"},
      langs={"en": "English plus many language projects", "id": "Inggris plus banyak proyek bahasa, termasuk Bahasa Indonesia (per listing)"},
      pay={"en": "Reported, not official: generalist listings up to ~$15/hr; contributors report $12–30/hr; expert pages advertise more (Oct 2026 data)",
           "id": "Dilaporkan, bukan resmi: listing Indonesian writer rata-rata US$7,50/jam (dihapus Jul 2025); voice evaluator Indonesia US$8/jam (Des 2024)"},
      referral={"en": "A referral program is reported by third-party sites; terms not officially published. Check your dashboard",
                "id": "Program referral dilaporkan situs pihak ketiga; syarat resmi tidak dipublikasikan. Cek dashboard Anda"},
      process={"en": "Account → choose expertise → skill screening → ID check → unpaid project qualifiers. Weekly pay via PayPal, Airtm or ACH",
               "id": "Buat akun → pilih keahlian → skill screening → verifikasi identitas → kualifikasi proyek (tidak dibayar). Pembayaran mingguan via PayPal, Airtm, atau ACH"},
      classif={"en": "Independent contractor", "id": "Kontraktor independen"},
      latest={"en": "Dec 4, 2026: Scale confirmed restructuring of its frontier-data team (dozens of roles) and said it still invests in the business. A $12.5M California class settlement (McKinney v. Scale AI) covers Outlier/Remotasks contributors. Empty queues remain the top complaint",
              "id": "4 Des 2026: Scale mengonfirmasi restrukturisasi tim frontier data (puluhan posisi) dan menyatakan tetap berinvestasi di bisnis itu. Settlement class action US$12,5 juta di California (McKinney v. Scale AI) mencakup kontributor Outlier/Remotasks. Antrean kosong tetap keluhan utama"},
      verified=CHECKED,
      sources=["https://outlier.ai/blog/your-first-steps-on-outlier-what-to-expect-from-onboarding",
               "https://www.newsbytesapp.com/news/business/scale-ai-lays-off-dozens-of-employees-amid-restructuring/story",
               "https://www.aitrainingpay.com/platforms/outlier",
               "https://builtin.com/job/remote-ai-training-indonesian-writers/2687946"]),

    P(name="DataAnnotation (Surge AI)", tier=1, website="https://www.dataannotation.tech", apply="https://www.dataannotation.tech",
      cats={"en": "Generalist writing and rating; coding; STEM; professional domains; bilingual tracks",
            "id": "Menulis dan menilai (generalis); coding; STEM; bidang profesional; jalur bilingual"},
      reqs={"en": "Excellent written English and careful reasoning; coding track needs real coding skill",
            "id": "Bahasa Inggris tulis sangat baik dan penalaran cermat; jalur coding butuh kemampuan coding nyata"},
      geo={"en": "US: yes (reported eligible: US, UK, CA, AU, NZ, IE)",
           "id": "Indonesia: tidak (negara yang dilaporkan: AS, UK, Kanada, Australia, Selandia Baru, Irlandia)"},
      langs={"en": "English; bilingual tracks for some languages", "id": "Inggris; jalur bilingual untuk sebagian bahasa"},
      pay={"en": "Generalist from ~$20+/hr; coding/specialist ~$40+/hr (official FAQ as quoted by reviews). Aggregators show $30–125/hr on listed roles (unverified)",
           "id": "Generalis mulai ±US$20+/jam; coding/spesialis ±US$40+/jam (FAQ resmi menurut ulasan). Agregator menampilkan US$30–125/jam (belum terverifikasi)"},
      referral={"en": "Referral payments exist (contributor reports); amount not published",
                "id": "Pembayaran referral ada (laporan kontributor); nominal tidak dipublikasikan"},
      process={"en": "One unpaid Starter Assessment (~1 hr, no retake) → silent wait → paid qualifications → projects on dashboard. PayPal",
               "id": "Satu Starter Assessment tanpa bayaran (±1 jam, tidak bisa diulang) → menunggu tanpa kabar → kualifikasi berbayar → proyek muncul di dashboard. PayPal"},
      classif={"en": "Independent contractor (contract with Surge Labs, Inc.)", "id": "Kontraktor independen (kontrak dengan Surge Labs, Inc.)"},
      latest={"en": "Work droughts and sudden account closures are the most common 2026 complaints. Reported: Mercor, Scale AI and Surge AI agreed to pay $25.9M combined to settle California classification suits, with no ruling on employee status",
              "id": "Kekeringan tugas dan penutupan akun mendadak adalah keluhan paling umum 2026. Dilaporkan: Mercor, Scale AI, dan Surge AI sepakat membayar total US$25,9 juta untuk menyelesaikan gugatan klasifikasi pekerja di California, tanpa putusan soal status karyawan"},
      verified=CHECKED,
      sources=["https://trainearn.ai/platforms/surge-ai/", "https://www.trustpilot.com/review/www.dataannotation.tech",
               "https://aitrainer.work/news/ai-training-contractor-status-settlements-2026/",
               "https://uk.indeed.com/cmp/Dataannotation/about/updates"]),

    P(name="Mercor", tier=1, website="https://mercor.com", apply="https://work.mercor.com",
      cats={"en": "Domain experts (law, finance, medicine, STEM, software), writing, audio, operations, language experts",
            "id": "Ahli domain (hukum, keuangan, medis, STEM, software), menulis, audio, operasional, ahli bahasa"},
      reqs={"en": "Resume that proves domain expertise; ~20-min AI video interview; ID verification; some roles need degrees or licenses",
            "id": "CV yang membuktikan keahlian domain; AI video interview ±20 menit; verifikasi identitas; sebagian peran butuh gelar atau lisensi"},
      geo={"en": "US: many listings (US/UK/CA common). Check each listing",
           "id": "Indonesia: ya. Indonesia ada di daftar negara Stripe yang didukung Mercor; listing bahasa Indonesia terlihat Okt 2026"},
      langs={"en": "English plus language-expert listings", "id": "Inggris plus listing ahli bahasa, termasuk Bahasa Indonesia"},
      pay={"en": "Listings seen: Expert Model Trainer $50–140/hr; Concierge AI Trainer (US) $65–75/hr (Oct 2026)",
           "id": "Listing Indonesia (Okt 2026): Indonesian Language Expert US$10–14/jam; Bilingual Indonesian Generalist – AI Safety US$18–22/jam; Indonesian Audio Generalist Evaluator US$50/jam"},
      referral={"en": "Official: since Jan 14, 2026 referrers earn 20% of a referral's work earnings up to a cap; referrals can be for a specific listing or general; payout requires ID verification",
                "id": "Resmi: sejak 14 Jan 2026 pereferensi mendapat 20% dari penghasilan kerja orang yang direferensikan hingga batas tertentu; referral bisa untuk listing tertentu atau umum; pencairan butuh verifikasi identitas"},
      process={"en": "Profile → AI interview → assessment → sometimes human call → contract. 'Instant Offers' can arrive without applying and expire. Weekly pay via Stripe to a bank account in your name",
               "id": "Profil → AI interview → assessment → kadang wawancara manusia → kontrak. 'Instant Offer' bisa datang tanpa melamar dan punya batas waktu. Pembayaran mingguan via Stripe ke rekening bank atas nama sendiri"},
      classif={"en": "Hourly contractor (1099 in the US)", "id": "Kontraktor per jam"},
      latest={"en": "Reported Nov 2026: $750M Series D at a $20B valuation. CEO confirmed a security incident on Dec 17, 2026; Google and Anthropic reportedly paused work, with most projects expected to resume. Business Insider (Dec 18) reported unpaid Project Dawn contractors. Each client project runs in its own Slack workspace",
              "id": "Dilaporkan Nov 2026: Series D US$750 juta dengan valuasi US$20 miliar. CEO mengonfirmasi insiden keamanan pada 17 Des 2026; Google dan Anthropic dilaporkan menghentikan sementara pekerjaan, dan sebagian besar proyek diperkirakan dilanjutkan. Business Insider (18 Des) melaporkan kontraktor Project Dawn yang belum dibayar. Tiap proyek klien berjalan di workspace Slack tersendiri"},
      verified=CHECKED,
      sources=["https://talent.docs.mercor.com/how-to/referrals", "https://talent.docs.mercor.com/policies/referral-terms-and-conditions",
               "https://talent.docs.mercor.com/new-releases/instant-offer", "https://talent.docs.mercor.com/policies/supported-countries",
               "https://slack.com/customer-stories/mercor-story", "https://www.ipcrime.com/cyber-incident/mercor-ai-training-data-supplier-incident-december-2026/",
               "https://startupfortune.com/mercor-contractors-on-project-dawn-say-they-werent-paid-and-some-payouts-dropped-to-0/"]),

    P(name="TELUS Digital AI Community", tier=1, website="https://www.telusdigital.com", apply="https://www.telusdigital.com/careers",
      cats={"en": "Search and ads rating, content review, data collection, annotation, language tasks",
            "id": "Penilaian hasil pencarian dan iklan, review konten, pengumpulan data, anotasi, tugas bahasa"},
      reqs={"en": "Country-specific; language fluency and local knowledge; beginner-friendly listings exist",
            "id": "Tergantung negara; kefasihan bahasa dan pengetahuan lokal; ada listing ramah pemula"},
      geo={"en": "US: per listing (US Content Reviewer listing open to Nov 27, 2026)",
           "id": "Indonesia: ya, per listing (Quality Assurance Rater Indonesian). TELUS Digital mengumumkan ekspansi di Indonesia (Mei 2026)"},
      langs={"en": "Many languages", "id": "Banyak bahasa, termasuk Bahasa Indonesia"},
      pay={"en": "US Content Reviewer est. $14/hr ($0.2333 per task) (Oct 2026 listing)",
           "id": "±US$5/jam (pihak ketiga, belum terverifikasi resmi)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Apply to a country listing → qualification exam → ID → work as projects open",
               "id": "Lamar listing negara Anda → ujian kualifikasi → verifikasi identitas → bekerja saat proyek buka"},
      classif={"en": "Varies by country and listing; check the contract", "id": "Bervariasi per negara dan listing; cek kontrak"},
      latest={"en": "May 2026 company release: AI Community of 1M+ contributors (company claim); operations in 35+ countries",
              "id": "Rilis perusahaan Mei 2026: AI Community berisi 1 juta+ kontributor (klaim perusahaan); beroperasi di 35+ negara, termasuk ekspansi di Indonesia"},
      verified=CHECKED,
      sources=["https://www.telusdigital.com/about/newsroom/telus-digital-expands-in-asia-and-argentina-to-meet-growing-demand-for-ai-and-cx-solutions",
               "https://remotejobs.org/remote-jobs/quality-assurance-rater-indonesian-id-jobs-for-humanity"]),

    P(name="Appen Experts (ex-CrowdGen)", tier=1, website="https://www.appen.com", apply="https://experts.appen.com",
      cats={"en": "Annotation, AI evaluation, writing, transcription, search and social-media evaluation, language projects",
            "id": "Anotasi, evaluasi AI, menulis, transkripsi, evaluasi hasil pencarian dan media sosial, proyek bahasa"},
      reqs={"en": "Varies by project; qualification exams; ID verification",
            "id": "Bervariasi per proyek; ujian kualifikasi; verifikasi identitas"},
      geo={"en": "US: yes, per project", "id": "Indonesia: ya, per proyek (listing Social Media Evaluator Indonesia terlihat Okt 2026)"},
      langs={"en": "Many languages", "id": "Banyak bahasa, termasuk Bahasa Indonesia"},
      pay={"en": "Not published centrally; varies widely by project",
           "id": "Listing Social Media Evaluator Indonesia: US$2,43/jam, ±20 jam/minggu (Okt 2026)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Existing CrowdGen users set a new password and MFA on the new account → apply to projects → exams → work",
               "id": "Pengguna CrowdGen lama membuat password baru dan MFA di akun baru → lamar proyek → ujian → kerja"},
      classif={"en": "Independent contractor", "id": "Kontraktor independen"},
      latest={"en": "Nov 2026: CrowdGen migration to Appen Experts completed (second rebrand in ~2 years). Domains reported as experts.appen.com and appenexperts.com; type the address yourself. Appen says it has 1M+ contributors (company claim)",
              "id": "Nov 2026: migrasi CrowdGen ke Appen Experts selesai (ganti nama kedua dalam ±2 tahun). Domain yang dilaporkan: experts.appen.com dan appenexperts.com; ketik alamatnya sendiri. Appen mengklaim 1 juta+ kontributor"},
      verified=CHECKED,
      sources=["https://app.crowdgen.com/", "https://remowork.life/companies/appen-experts",
               "https://remotive.com/remote/jobs/marketing/social-media-evaluator-4985979"]),

    P(name="RWS TrainAI", tier=1, website="https://www.rws.com/artificial-intelligence/train-ai-data-services/trainai-community/", apply="https://jobs.lever.co/rws",
      cats={"en": "Language data annotation, search evaluation, STEM annotation, data collection",
            "id": "Anotasi data bahasa, evaluasi hasil pencarian, anotasi STEM, pengumpulan data"},
      reqs={"en": "18+; no experience required for the community; some listings require a STEM master's degree",
            "id": "Usia 18+; komunitas tidak mensyaratkan pengalaman; sebagian listing mensyaratkan S2 STEM"},
      geo={"en": "US: per listing (e.g., Language Data Annotator (US))",
           "id": "Indonesia: ya, per listing (mis. AI Data Annotators – Indonesian, STEM)"},
      langs={"en": "Many language variants", "id": "Banyak varian bahasa, termasuk Bahasa Indonesia"},
      pay={"en": "US Search Engine Evaluator 'up to $15.8/hr' (Oct 2, 2026 listing)",
           "id": "Listing Indonesia (Okt 2026): US$4/jam (search evaluator); US$5/jam (AI Data Specialist); US$14/jam (Annotator STEM S2)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Join the community or a listing → email project invitations → training and tests unlock more projects",
               "id": "Gabung komunitas atau listing → undangan proyek via email → pelatihan dan tes membuka lebih banyak proyek"},
      classif={"en": "Freelance / temporary contract", "id": "Freelance / kontrak sementara"},
      latest={"en": "Official: joining is free and RWS 'will never ask for any payments'. Genuine emails come from rws.com or moravia.com",
              "id": "Resmi: bergabung gratis dan RWS 'tidak akan pernah meminta pembayaran'. Email asli berasal dari rws.com atau moravia.com"},
      verified=CHECKED,
      sources=["https://www.rws.com/artificial-intelligence/train-ai-data-services/trainai-community/",
               "https://community.rws.com/community-hub/resources/rws-services-train-ai-others/trainai/w/faq/6805/recruiting-process",
               "https://jobs.lever.co/rws/65af587c-729f-4fa4-a477-e22174718378"]),

    P(name="Handshake AI (Fellowship / MOVE)", tier=1, website="https://joinhandshake.com", apply="https://joinhandshake.com/fellowship-program",
      cats={"en": "Academic-domain prompt design and evaluation; generalist AI evaluation; some language roles",
            "id": "Desain dan evaluasi prompt di bidang akademik; evaluasi AI generalis; sebagian peran bahasa"},
      reqs={"en": "Academic expertise (grad students, PhDs, professionals); no prior AI experience; valid work authorization",
            "id": "Keahlian akademik (mahasiswa pascasarjana, doktor, profesional); tidak perlu pengalaman AI; izin kerja yang sah"},
      geo={"en": "US: yes (incl. F-1/OPT, J-1, H-1B holders within visa rules)",
           "id": "Indonesia: terbatas. Situs pihak ketiga melaporkan peran bahasa untuk Indonesia (Okt 2026); belum terverifikasi resmi"},
      langs={"en": "English; some language roles", "id": "Inggris; sebagian peran bahasa"},
      pay={"en": "Varies by project (hourly, per task, or staged). Official FAQs have cited $30–125/hr; a pay dashboard (from Oct 14, 2026) itemises base pay, incentives and referral pay",
           "id": "Bervariasi per proyek (per jam, per tugas, atau bertahap). FAQ resmi pernah menyebut US$30–125/jam; dashboard pembayaran (sejak 14 Okt 2026) merinci gaji pokok, insentif, dan bayaran referral"},
      referral={"en": "Yes: referral pay appears on the official pay dashboard", "id": "Ya: bayaran referral tercantum di dashboard pembayaran resmi"},
      process={"en": "Apply → next-steps emails → assessments → competitive project selection",
               "id": "Lamar → email langkah berikutnya → assessment → seleksi proyek yang kompetitif"},
      classif={"en": "Contractor (fellowship)", "id": "Kontraktor (fellowship)"},
      latest={"en": "Reported: Handshake's annualised revenue passed $1B in April 2026 after pivoting to AI data work in 2025",
              "id": "Dilaporkan: pendapatan tahunan Handshake melewati US$1 miliar pada April 2026 setelah beralih ke pekerjaan data AI pada 2025"},
      verified=CHECKED,
      sources=["https://support.joinhandshake.com/hc/en-us/articles/31620022060055-Introduction-to-the-MOVE-Program",
               "https://gradcareers.cornell.edu/opportunities/put-ai-to-the-test-and-get-paid",
               "https://aitrainer.work/guides/handshake-ai-fellowship-guide",
               "https://www.thestar.com.my/tech/tech-news/2026/08/08/the-work-of-helping-ai-destroy-work"]),

    # ============================================================ TIER 2
    P(name="Alignerr (Labelbox)", tier=2, website="https://www.alignerr.com", apply="https://job-boards.greenhouse.io/alignerr",
      cats={"en": "Domain experts and PhDs, English writers, generalists, niche domains (e.g., fashion), transcription",
            "id": "Ahli domain dan doktor, penulis bahasa Inggris, generalis, bidang khusus (mis. fashion), transkripsi"},
      reqs={"en": "Exact match to the listed expertise; AI interview; assessment", "id": "Kecocokan persis dengan keahlian di listing; AI interview; assessment"},
      geo={"en": "US: yes (US-based pay band on PhD listing)", "id": "Indonesia: belum terverifikasi; cek tiap listing"},
      langs={"en": "Mostly English", "id": "Sebagian besar Inggris"},
      pay={"en": "AI Trainer (PhD): $30–150/hr for US-based (official listing, Oct 2026)",
           "id": "Rata-rata listing US$91/jam (rentang US$15–250), pihak ketiga, Okt 2026"},
      referral={"en": "Project-specific referral bonuses reported ($25 to $500 depending on project and structure); third-party sources, not official terms",
                "id": "Bonus referral per proyek dilaporkan (US$25 hingga US$500 tergantung proyek dan skemanya); sumber pihak ketiga, bukan syarat resmi"},
      process={"en": "Greenhouse application → AI interview → assessment → onboarding",
               "id": "Lamar lewat Greenhouse → AI interview → assessment → onboarding"},
      classif={"en": "Contractor", "id": "Kontraktor"},
      latest={"en": "A BBB complaint describes small referral payouts ($25 each). Keep records of hours and task IDs",
              "id": "Sebuah keluhan BBB menyebut pencairan referral kecil (US$25 per orang). Simpan catatan jam dan ID tugas"},
      verified=CHECKED,
      sources=["https://job-boards.greenhouse.io/alignerr", "https://aitrainer.work/guides/alignerr-active-projects-may-2026",
               "https://www.bbb.org/us/ca/san-francisco/profile/artificial-intelligence/alignerr-1116-975409/complaints"]),

    P(name="Turing (AGI Advancement)", tier=2, website="https://www.turing.com", apply="https://www.turing.com/jobs",
      cats={"en": "Coding evaluation (SWE-bench style), agentic-coding annotation, STEM, domain experts",
            "id": "Evaluasi kode (gaya SWE-bench), anotasi agentic coding, STEM, ahli domain"},
      reqs={"en": "Strong coding (Python, Java, JavaScript, Git); familiarity with coding agents for some roles",
            "id": "Coding kuat (Python, Java, JavaScript, Git); sebagian peran butuh pengalaman memakai coding agent"},
      geo={"en": "US: yes; pay varies by country", "id": "Indonesia: per listing; tarif bervariasi per negara"},
      langs={"en": "English", "id": "Inggris"},
      pay={"en": "Recruiting page $50–250/hr; listings $25–55/hr (LLM trainer) to $200–300/hr (senior, US) (Oct 2026)",
           "id": "US$25–55/jam (bervariasi per negara) hingga US$200–300/jam (khusus AS) (Okt 2026)"},
      referral={"en": "Referral-style links are circulated; terms not verified", "id": "Tautan bergaya referral beredar; syaratnya belum terverifikasi"},
      process={"en": "Profile → coding assessments and vetting → project match",
               "id": "Profil → tes coding dan vetting → dicocokkan ke proyek"},
      classif={"en": "Contractor (some listings say full-time remote)", "id": "Kontraktor (sebagian listing menyebut full-time remote)"},
      latest={"en": "Third-party guide (Jun 2026): Turing is recruiting more domain experts (e.g., doctors, CPAs) alongside coders",
              "id": "Panduan pihak ketiga (Jun 2026): Turing makin banyak merekrut ahli domain (mis. dokter, akuntan) selain programmer"},
      verified=CHECKED,
      sources=["https://www.turing.com/advance", "https://job-boards.greenhouse.io/turing/jobs/5703798004",
               "https://aitrainer.work/guides/turing-ai-training-review/"]),

    P(name="micro1", tier=2, website="https://www.micro1.ai", apply="https://jobs.micro1.ai",
      cats={"en": "Domain experts (healthcare, legal, engineering), software-engineer AI trainers, data annotators",
            "id": "Ahli domain (kesehatan, hukum, teknik), software engineer AI trainer, data annotator"},
      reqs={"en": "AI interview ('Zara') testing domain knowledge and communication; sometimes a technical task",
            "id": "AI interview ('Zara') yang menguji pengetahuan domain dan komunikasi; kadang ada tugas teknis"},
      geo={"en": "US: yes, per listing", "id": "Indonesia: belum terverifikasi; cek tiap listing"},
      langs={"en": "English", "id": "Inggris"},
      pay={"en": "Official portal (Oct 2026): AI Trainer & Data Annotator $20–98/hr; Software Engineer AI Trainer $30–80/hr",
           "id": "Listing US$21–70/jam; tipikal US$30–135+/jam (pihak ketiga, Okt 2026)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Apply → Zara AI interview (~1 hr reported) → match to paid projects. Long queues are the common complaint",
               "id": "Lamar → AI interview Zara (dilaporkan ±1 jam) → dicocokkan ke proyek berbayar. Antrean panjang adalah keluhan umum"},
      classif={"en": "Contractor", "id": "Kontraktor"},
      latest={"en": "Company claim: hired 1,400+ specialised experts in one month (vendor case study, not independently verified)",
              "id": "Klaim perusahaan: merekrut 1.400+ ahli dalam satu bulan (studi kasus vendor, belum diverifikasi independen)"},
      verified=CHECKED,
      sources=["https://www.micro1.ai/case-study/micro1", "https://www.straight.com/advisor/micro1-review/",
               "https://www.glassdoor.com.au/Interview/Micro1-Interview-E7558526-RVW104871364.htm"]),

    P(name="Invisible Technologies (Meridial marketplace)", tier=2, website="https://www.invisible.co", apply="https://job-boards.greenhouse.io/agency",
      cats={"en": "AI training generalists, specialists (e.g., litigation), language specialists, video data collection",
            "id": "AI training generalis, spesialis (mis. litigasi), spesialis bahasa, pengumpulan data video"},
      reqs={"en": "Varies; own equipment; no visa sponsorship", "id": "Bervariasi; perangkat sendiri; tidak ada sponsor visa"},
      geo={"en": "US: many listings for US residents; some LATAM-only", "id": "Indonesia: per listing; kompensasi di luar AS disesuaikan pasar lokal"},
      langs={"en": "English plus language-specialist listings", "id": "Inggris plus listing spesialis bahasa"},
      pay={"en": "Listings: $20/hr generalist; $50–75/hr litigation specialist (2026)",
           "id": "Agregator: US$8–65/jam; listing spesialis litigasi US$50–75/jam (2026)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Apply to a Meridial listing → assessment → project onboarding",
               "id": "Lamar listing Meridial → assessment → onboarding proyek"},
      classif={"en": "Contractor, no benefits", "id": "Kontraktor, tanpa tunjangan"},
      latest={"en": "Mar 2026: agreed to acquire WeCP to strengthen expert validation",
              "id": "Mar 2026: sepakat mengakuisisi WeCP untuk memperkuat validasi ahli"},
      verified=CHECKED,
      sources=["https://job-boards.greenhouse.io/agency/jobs/4864010101", "https://simplify.jobs/p/d499b3a6-33e5-437d-81b6-7865a521fb5c/AI-Training-Generalist",
               "https://job-boards.eu.greenhouse.io/invisibletech/jobs/4832490101"]),

    P(name="Welo Data (Welocalize)", tier=2, website="https://www.welocalize.com", apply="https://jobs.lever.co/weloglobal",
      cats={"en": "Language talent hubs: annotation, search/ad/chatbot evaluation, prompt creation, RLHF, red teaming, search quality rating",
            "id": "Talent hub per bahasa: anotasi, evaluasi search/iklan/chatbot, pembuatan prompt, RLHF, red teaming, penilaian kualitas pencarian"},
      reqs={"en": "Native or near-native target language plus English", "id": "Bahasa target native atau mendekati native, plus bahasa Inggris"},
      geo={"en": "US: yes (e.g., AI Trainers Network – English (US))", "id": "Indonesia: ya, per listing (mis. 'Project Epsilon – Indonesian Data Trainer')"},
      langs={"en": "Dozens of languages", "id": "Puluhan bahasa, termasuk Bahasa Indonesia"},
      pay={"en": "Scout Search Quality Rater – English (US): $14.50/hr, W-2 part-time (Oct 2026 data)",
           "id": "Translation Validator Indonesian: US$5/jam (kontrak 2 minggu, data Okt 2026)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Join a language talent hub → invitation to a short qualification (training, assessments, onboarding)",
               "id": "Gabung talent hub bahasa → undangan ke kualifikasi singkat (pelatihan, assessment, onboarding)"},
      classif={"en": "Freelance; some US rater roles are W-2 part-time", "id": "Freelance; sebagian peran rater di AS berstatus karyawan paruh waktu (W-2)"},
      latest={"en": "Talent hubs act as standing talent pools: joining one is not the same as an active project",
              "id": "Talent hub berfungsi sebagai talent pool tetap: bergabung belum berarti ada proyek aktif"},
      verified=CHECKED,
      sources=["https://jobs.lever.co/weloglobal/b8146850-c5c7-45d9-ad5a-93d20b88c2a0", "https://jobs.lever.co/weloglobal/22a55dc7-ddd8-4448-9c85-8203eac4b60d",
               "https://jobs.lever.co/weloglobal/7fb8b7be-2f14-4587-b11f-3019be8f87a2"]),

    P(name="OneForma (Centific)", tier=2, website="https://www.oneforma.com", apply="https://www.oneforma.com",
      cats={"en": "Transcription, speech annotation, translation, localization QA, data collection",
            "id": "Transkripsi, anotasi ucapan, penerjemahan, QA lokalisasi, pengumpulan data"},
      reqs={"en": "Language skills; project qualification tests", "id": "Kemampuan bahasa; tes kualifikasi proyek"},
      geo={"en": "US: per project", "id": "Indonesia: ya, per proyek (Centific Localization QA Tester (Indonesian), Sep 2026)"},
      langs={"en": "Many languages", "id": "Banyak bahasa, termasuk Bahasa Indonesia"},
      pay={"en": "Reported $7–13/hr equivalent; transcription $0.50–1.25 per audio minute (Oct 2026 data)",
           "id": "Localization QA Tester (Indonesian): USD 25+ (agregator, Sep 2026); ulasan: US$9–12/jam"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Profile → apply to a project → qualification → work. Some roles go through Centific's Workday portal",
               "id": "Profil → lamar proyek → kualifikasi → kerja. Sebagian peran lewat portal Workday Centific"},
      classif={"en": "Freelance contractor", "id": "Kontraktor freelance"},
      latest={"en": "Long-form audio transcription project advertised Jul 2026 (aggregator)",
              "id": "Proyek transkripsi audio panjang diiklankan Jul 2026 (agregator)"},
      verified=CHECKED,
      sources=["https://www.oneforma.com/", "https://www.leadnear.com/jobs/localization-qa-tester-indonesian-28312449",
               "https://remowork.life/blog/oneforma-review-is-it-legit-pay-rates-and-how-it-works"]),

    P(name="Mindrift (Toloka)", tier=2, website="https://mindrift.ai", apply="https://mindrift.ai",
      cats={"en": "AI tutor and expert tasks, freelance annotation, STEM", "id": "Tugas AI tutor dan ahli, anotasi freelance, STEM"},
      reqs={"en": "Project-specific; ID check before paid work", "id": "Tergantung proyek; verifikasi identitas sebelum kerja berbayar"},
      geo={"en": "Each project carries a country-eligibility tag", "id": "Indonesia: per proyek (tiap proyek punya tag kelayakan negara)"},
      langs={"en": "English plus language projects", "id": "Inggris plus proyek bahasa"},
      pay={"en": "Project-specific. One posting: 'up to $9/hr equivalent'; third-party claims of $15–100+/hr are unverified",
           "id": "Tergantung proyek. Satu posting: 'hingga setara US$9/jam'; klaim pihak ketiga US$15–100+/jam belum terverifikasi"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Apply to a project → qualification → ID check → tasks while the project is active. Tipalti payouts",
               "id": "Lamar proyek → kualifikasi → verifikasi identitas → tugas selama proyek aktif. Pembayaran via Tipalti"},
      classif={"en": "Freelance", "id": "Freelance"},
      latest={"en": "Tasks exist only while a project is active; Toloka's contributor work has reportedly moved to Mindrift",
              "id": "Tugas hanya ada selama proyek aktif; pekerjaan kontributor Toloka dilaporkan pindah ke Mindrift"},
      verified=CHECKED,
      sources=["https://jobs.workable.com/jobs/cef0d5bf-9146-4ecd-8f86-7a476b872d3b.md", "https://app.cyberyozh.com/blog/mindrift-ai-freelancing-guide/"]),

    P(name="Prolific", tier=2, website="https://www.prolific.com", apply="https://www.prolific.com/participants",
      cats={"en": "Paid research studies; 'AI Taskers' (top performers); verified domain experts",
            "id": "Studi riset berbayar; 'AI Taskers' (peserta berkinerja terbaik); ahli domain terverifikasi"},
      reqs={"en": "Join the participant pool (waitlists common); AI Taskers are selected from top performers and tested",
            "id": "Gabung pool peserta (sering ada waitlist); AI Taskers dipilih dari peserta terbaik lalu dites"},
      geo={"en": "US: yes", "id": "Indonesia: tidak didukung (data Okt 2026)"},
      langs={"en": "80+ languages claimed", "id": "Klaim 80+ bahasa"},
      pay={"en": "Researchers must pay at least $8/hr; Prolific recommends $12/hr (official)",
           "id": "Peneliti wajib membayar minimal US$8/jam; rekomendasi US$12/jam (resmi)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Sign up → waitlist → studies appear on dashboard; AI tasker invitations for strong performers",
               "id": "Daftar → waitlist → studi muncul di dashboard; undangan AI tasker untuk peserta berkinerja baik"},
      classif={"en": "Participant (not an employee)", "id": "Partisipan (bukan karyawan)"},
      latest={"en": "Company claim: 200k+ verified AI taskers in 40+ countries",
              "id": "Klaim perusahaan: 200 ribu+ AI tasker terverifikasi di 40+ negara"},
      verified=CHECKED,
      sources=["https://www.prolific.com/ai-taskers", "https://participant-help.prolific.com/en/article/628d72", "https://sacra.com/research/prolific"]),

    P(name="Snorkel AI Expert Community", tier=2, website="https://snorkel.ai/expert-community/", apply="https://job-boards.greenhouse.io/snorkelai",
      cats={"en": "STEM reasoning, law, expert quality review, 'AI stumper' question writing",
            "id": "Penalaran STEM, hukum, review kualitas oleh ahli, penulisan soal 'AI stumper'"},
      reqs={"en": "Advanced domain expertise; some roles expect a predictable 20–30 hrs/week schedule",
            "id": "Keahlian domain tingkat lanjut; sebagian peran mengharapkan jadwal tetap 20–30 jam/minggu"},
      geo={"en": "Per listing", "id": "Indonesia: per listing"},
      langs={"en": "English", "id": "Inggris"},
      pay={"en": "Per task: e.g., $100 per accepted 'AI Stumper' with a daily cap; $10–100 per high-quality task (law listing)",
           "id": "Per tugas: mis. US$100 per 'AI Stumper' yang diterima dengan batas harian; US$10–100 per tugas berkualitas (listing hukum)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Greenhouse application → screening → contract",
               "id": "Lamar lewat Greenhouse → seleksi → kontrak"},
      classif={"en": "Contract", "id": "Kontrak"},
      latest={"en": "Posting dates were not visible in search results; confirm each listing is open",
              "id": "Tanggal posting tidak terlihat di hasil pencarian; pastikan listing masih buka"},
      verified=CHECKED,
      sources=["https://job-boards.greenhouse.io/snorkelai/jobs/5387938004", "https://builtin.com/job/expert-contributor-law-and-legal-contract/4531758"]),

    P(name="Sigma AI", tier=2, website="https://sigma.ai", apply="https://sigma.ai",
      cats={"en": "Linguistic projects, speech analysis, translation, language data", "id": "Proyek linguistik, analisis ucapan, penerjemahan, data bahasa"},
      reqs={"en": "Native language skills plus English", "id": "Kemampuan bahasa native plus bahasa Inggris"},
      geo={"en": "Per listing, often country-specific", "id": "Indonesia: ya, per listing (Indonesian linguistic projects)"},
      langs={"en": "Many languages", "id": "Banyak bahasa, termasuk Bahasa Indonesia"},
      pay={"en": "Not verified", "id": "Belum terverifikasi"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Apply to a project listing → language test → contract", "id": "Lamar listing proyek → tes bahasa → kontrak"},
      classif={"en": "Contract", "id": "Kontrak"},
      latest={"en": "~73 open roles on one aggregator, dated into Nov 2026", "id": "±73 lowongan di satu agregator, bertanggal hingga Nov 2026"},
      verified=CHECKED,
      sources=["https://remowork.life/companies/sigma-ai/jobs?page=1", "https://jobgether.com/remote-jobs/company-sigmaai"]),

    P(name="DataForce (TransPerfect)", tier=2, website="https://www.dataforce.ai", apply="https://www.dataforce.ai",
      cats={"en": "Image, audio and text annotation; language data collection", "id": "Anotasi gambar, audio, dan teks; pengumpulan data bahasa"},
      reqs={"en": "Join the DataForce community; project tests", "id": "Gabung komunitas DataForce; tes proyek"},
      geo={"en": "Worldwide remote listings exist; some roles on-site in Europe", "id": "Indonesia: belum terverifikasi; ada listing remote global, sebagian on-site di Eropa"},
      langs={"en": "Many languages", "id": "Banyak bahasa"},
      pay={"en": "$15–30/hr on a May 2026 worldwide annotator listing (aggregator)", "id": "US$15–30/jam pada listing annotator global Mei 2026 (agregator)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Community sign-up → project match → tests", "id": "Daftar komunitas → dicocokkan proyek → tes"},
      classif={"en": "Contract", "id": "Kontrak"},
      latest={"en": "Check the work location on every listing", "id": "Cek lokasi kerja di setiap listing"},
      verified=CHECKED,
      sources=["https://alignlist.com/jobs/transperfect-ai-data-annotator", "https://www.dataforce.ai/platform"]),

    P(name="xAI (AI Tutor)", tier=2, website="https://x.ai", apply="https://job-boards.greenhouse.io/xai",
      cats={"en": "Specialist AI tutors (model behavior, 3D, STEM, languages); text, voice and video annotation",
            "id": "AI tutor spesialis (perilaku model, 3D, STEM, bahasa); anotasi teks, suara, dan video"},
      reqs={"en": "Higher entry bar than most platforms; specialist experience", "id": "Standar masuk lebih tinggi dari kebanyakan platform; pengalaman spesialis"},
      geo={"en": "US and international listings; check each", "id": "Indonesia: per listing (listing AI Tutor Indonesian pernah terlihat)"},
      langs={"en": "English plus language-tutor listings", "id": "Inggris plus listing tutor bahasa"},
      pay={"en": "Listings: $50–70/hr model behavior tutor; $60–100/hr 3D tutor (2026)",
           "id": "Listing: US$50–70/jam model behavior tutor; US$60–100/jam 3D tutor (2026)"},
      referral={"en": "Not applicable (direct employer hiring)", "id": "Tidak berlaku (rekrutmen langsung perusahaan)"},
      process={"en": "Greenhouse application → assessment → interview", "id": "Lamar lewat Greenhouse → assessment → wawancara"},
      classif={"en": "Varies by listing; work is done for hire and owned by xAI", "id": "Bervariasi per listing; hasil kerja menjadi milik xAI"},
      latest={"en": "A single AI lab hiring directly, so openings depend on one company's plans",
              "id": "Satu lab AI yang merekrut langsung, jadi lowongan bergantung pada rencana satu perusahaan"},
      verified=CHECKED,
      sources=["https://job-boards.greenhouse.io/xai/jobs/5040344007", "https://selfmadesuccess.com/xai-tutor-review/"]),

    # ============================================================ TIER 3
    P(name="Rex.zone (RemoExperts)", tier=3, website="https://rex.zone", apply="https://rex.zone",
      cats={"en": "Subject-matter expert training, evaluation and annotation", "id": "Pelatihan, evaluasi, dan anotasi oleh ahli bidang"},
      reqs={"en": "Profile plus domain assessments", "id": "Profil plus tes domain"},
      geo={"en": "Not verified", "id": "Belum terverifikasi"},
      langs={"en": "Not verified", "id": "Belum terverifikasi"},
      pay={"en": "Inconsistent: $25–45/hr headline in one review; $60–140/hr on a legal listing in another",
           "id": "Tidak konsisten: US$25–45/jam di satu ulasan; US$60–140/jam di listing hukum di ulasan lain"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Profile → assessments → campaign-based matching; expect dry periods",
               "id": "Profil → tes → pencocokan per kampanye proyek; siap menghadapi masa kosong"},
      classif={"en": "Independent contractor (reported)", "id": "Kontraktor independen (dilaporkan)"},
      latest={"en": "Founding year and headquarters differ across sources", "id": "Tahun berdiri dan kantor pusat berbeda antar sumber"},
      verified=CHECKED,
      sources=["https://selfmadesuccess.com/remoexperts-review/", "https://aitrainer.work/platforms/rex"]),

    P(name="Pareto AI", tier=3, website="https://pareto.ai", apply="https://pareto.ai",
      cats={"en": "Expert AI training (e.g., licensed lawyers)", "id": "AI training oleh ahli (mis. pengacara berlisensi)"},
      reqs={"en": "Professional licence for expert roles", "id": "Lisensi profesional untuk peran ahli"},
      geo={"en": "Not verified", "id": "Belum terverifikasi"}, langs={"en": "English", "id": "Inggris"},
      pay={"en": "Not verified", "id": "Belum terverifikasi"}, referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Listing application", "id": "Lamar listing"}, classif={"en": "Not verified", "id": "Belum terverifikasi"},
      latest={"en": "No fresh information found in Dec 2026", "id": "Tidak ada informasi baru per Des 2026"},
      verified=OCT_US,
      sources=["https://pareto.ai", "https://jobs.macventurecapital.com/companies/pareto/jobs/38967539-licensed-lawyers-ai-training-fully-remote"]),

    P(name="LILT", tier=3, website="https://lilt.com", apply="https://lilt.com",
      cats={"en": "Translation and AI-assisted linguistic work", "id": "Penerjemahan dan pekerjaan linguistik berbantuan AI"},
      reqs={"en": "Professional translation skills", "id": "Kemampuan menerjemahkan profesional"},
      geo={"en": "Per listing", "id": "Indonesia: per listing (listing 'Indonesian linguists needed')"},
      langs={"en": "Many language pairs", "id": "Banyak pasangan bahasa, termasuk Indonesia"},
      pay={"en": "Not verified", "id": "Belum terverifikasi"}, referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Linguist application → test", "id": "Lamar sebagai linguis → tes"}, classif={"en": "Freelance", "id": "Freelance"},
      latest={"en": "Not re-checked in Dec 2026", "id": "Tidak dicek ulang Des 2026"},
      verified=OCT_US, sources=["https://careers.redpoint.com/companies/lilt/jobs/63046305-indonesian-linguists-needed"]),

    P(name="iMerit", tier=3, website="https://imerit.net", apply="https://imerit.net",
      cats={"en": "Video and image annotation; language experts", "id": "Anotasi video dan gambar; ahli bahasa"},
      reqs={"en": "Per listing", "id": "Per listing"}, geo={"en": "Per listing", "id": "Indonesia: belum terverifikasi"},
      langs={"en": "Including Southeast Asian languages", "id": "Termasuk bahasa Asia Tenggara"},
      pay={"en": "SE Asian language listings from $5/hr (aggregator, Oct 2026)", "id": "Listing bahasa Asia Tenggara mulai US$5/jam (agregator, Okt 2026)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"}, process={"en": "Listing application", "id": "Lamar listing"},
      classif={"en": "Not verified", "id": "Belum terverifikasi"},
      latest={"en": "Not re-checked in Dec 2026", "id": "Tidak dicek ulang Des 2026"},
      verified=OCT_US, sources=["https://weworkremotely.com/remote-jobs/imerit-video-data-annotator"]),

    P(name="LXT", tier=3, website="https://www.lxt.ai", apply="https://www.lxt.ai",
      cats={"en": "Speech recording and language data collection", "id": "Perekaman suara dan pengumpulan data bahasa"},
      reqs={"en": "Native speaker; recording equipment", "id": "Penutur asli; perangkat rekam"},
      geo={"en": "Per project", "id": "Indonesia: belum terverifikasi"}, langs={"en": "Many languages", "id": "Banyak bahasa"},
      pay={"en": "Not verified", "id": "Belum terverifikasi"}, referral={"en": "Not verified", "id": "Belum terverifikasi"},
      process={"en": "Project sign-up", "id": "Daftar per proyek"}, classif={"en": "Not verified", "id": "Belum terverifikasi"},
      latest={"en": "Not re-checked in Dec 2026", "id": "Tidak dicek ulang Des 2026"},
      verified=OCT_US, sources=["https://dailyremote.com/remote-company/lxt"]),

    P(name="Defined.ai (Neevo)", tier=3, website="https://defined.ai", apply="https://defined.ai",
      cats={"en": "Micro-tasks: speech, text and image data", "id": "Tugas mikro: data suara, teks, dan gambar"},
      reqs={"en": "App sign-up", "id": "Daftar lewat aplikasi"}, geo={"en": "Not verified", "id": "Belum terverifikasi"},
      langs={"en": "Many languages", "id": "Banyak bahasa"}, pay={"en": "Per task; not verified", "id": "Per tugas; belum terverifikasi"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"}, process={"en": "App → tasks", "id": "Aplikasi → tugas"},
      classif={"en": "Not verified", "id": "Belum terverifikasi"},
      latest={"en": "Not re-checked in Dec 2026", "id": "Tidak dicek ulang Des 2026"},
      verified=OCT_US, sources=["https://defined.ai/press-room/definedcrowd-launches-neevo-app"]),

    P(name="Clickworker / UHRS", tier=3, website="https://www.clickworker.com", apply="https://www.clickworker.com",
      cats={"en": "Micro-tasks, search rating via UHRS", "id": "Tugas mikro, penilaian hasil pencarian via UHRS"},
      reqs={"en": "Assessments per task type", "id": "Tes per jenis tugas"}, geo={"en": "Not verified per country", "id": "Belum terverifikasi"},
      langs={"en": "Many languages", "id": "Banyak bahasa"},
      pay={"en": "Effective $2–9/hr typical (third-party)", "id": "Per tugas (rendah); belum terverifikasi"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"}, process={"en": "Sign up → assessments → tasks", "id": "Daftar → tes → tugas"},
      classif={"en": "Freelance", "id": "Freelance"},
      latest={"en": "Low pay; useful only as a filler", "id": "Bayaran rendah; hanya cocok sebagai pengisi"},
      verified=OCT_US, sources=["https://support-workplace.clickworker.com/support/solutions/articles/80000671469"]),

    P(name="Uber AI Solutions", tier=3, website="https://www.uber.com/us/en/ai-solutions/", apply="https://www.uber.com/us/en/ai-solutions/",
      cats={"en": "Data labelling and AI tasks via Uber's gig platform", "id": "Pelabelan data dan tugas AI lewat platform gig Uber"},
      reqs={"en": "Not verified", "id": "Belum terverifikasi"}, geo={"en": "Not verified", "id": "Indonesia: tidak (data Okt 2026)"},
      langs={"en": "Not verified", "id": "Belum terverifikasi"}, pay={"en": "Not verified", "id": "Per tugas, dibayar bulanan (data Okt 2026)"},
      referral={"en": "Not verified", "id": "Belum terverifikasi"}, process={"en": "Not verified", "id": "Belum terverifikasi"},
      classif={"en": "Not verified", "id": "Belum terverifikasi"},
      latest={"en": "Not re-checked in Dec 2026", "id": "Tidak dicek ulang Des 2026"},
      verified=OCT_US, sources=["https://techcrunch.com/2024/11/26/uber-is-building-a-fleet-of-gig-workers-to-label-data-for-ai-models"]),
]


# ----------------------------------------------------------------- rendering
COLS = {
    "en": ["Platform", "Tier", "Apply", "Job categories", "Requirements", "Geography (US focus)", "Languages",
           "Compensation (verified or labelled)", "Referrals", "Application & assessment", "Classification",
           "Latest developments", "Last verified", "Sources"],
    "id": ["Platform", "Tier", "Tautan lamar", "Kategori pekerjaan", "Persyaratan", "Geografi (fokus Indonesia)", "Bahasa",
           "Kompensasi (terverifikasi atau berlabel)", "Referral", "Proses lamar & assessment", "Klasifikasi kerja",
           "Perkembangan terbaru", "Terakhir diverifikasi", "Sumber"],
}

FIELD_LABELS = {
    "en": [("cats", "Job categories"), ("reqs", "Requirements"), ("geo", "Geography"), ("langs", "Languages"),
           ("pay", "Compensation"), ("referral", "Referrals"), ("process", "Application & assessment"),
           ("classif", "Classification"), ("latest", "Latest developments")],
    "id": [("cats", "Kategori pekerjaan"), ("reqs", "Persyaratan"), ("geo", "Geografi"), ("langs", "Bahasa"),
           ("pay", "Kompensasi"), ("referral", "Referral"), ("process", "Proses lamar & assessment"),
           ("classif", "Klasifikasi kerja"), ("latest", "Perkembangan terbaru")],
}


def _verified(p, lang):
    v = p["verified"]
    if lang == "id" and v == OCT_US:
        return OCT_ID
    return v


def _cell(s):
    return s.replace("|", "/").replace("\n", " ")


def summary_table(lang, tier):
    """Compact overview table for one tier."""
    if lang == "en":
        head = "| Platform | Main categories | US access | Referrals | Verified |\n|---|---|---|---|---|"
    else:
        head = "| Platform | Kategori utama | Akses dari Indonesia | Referral | Diverifikasi |\n|---|---|---|---|---|"
    rows = [head]
    for p in PLATFORMS:
        if p["tier"] != tier:
            continue
        rows.append(f"| [{p['name']}]({p['apply']}) | {_cell(p['cats'][lang])} | {_cell(p['geo'][lang])} | "
                    f"{_cell(p['referral'][lang])} | {_verified(p, lang)[:10]} |")
    return "\n".join(rows)


def cards(lang, tier):
    out = []
    for p in PLATFORMS:
        if p["tier"] != tier:
            continue
        site_lbl, apply_lbl, ver_lbl, src_lbl = (("Website", "Apply", "Last verified", "Sources") if lang == "en"
                                                 else ("Situs resmi", "Tautan lamar", "Terakhir diverifikasi", "Sumber"))
        lines = [f"**{site_lbl}:** <{p['website']}> · **{apply_lbl}:** <{p['apply']}>"]
        for key, label in FIELD_LABELS[lang]:
            lines.append(f"**{label}:** {p[key][lang]}")
        srcs = " · ".join(f"[{i + 1}]({u})" for i, u in enumerate(p["sources"]))
        lines.append(f"**{ver_lbl}:** {_verified(p, lang)} · **{src_lbl}:** {srcs}")
        body = "\n\n".join(lines)
        out.append(f"::: {{.card}}\n**{p['name']} · {TIER_LABEL[lang][p['tier']]}**\n\n{body}\n:::\n")
    return "\n".join(out)


def render(md, lang):
    """Fill {{AI_TIER_TABLE:n}}, {{AI_TIER_CARDS:n}}, {{AI_METHOD}}, {{AI_COUNT}} placeholders."""
    md = md.replace("{{AI_METHOD}}", METHOD_EN if lang == "en" else METHOD_ID)
    md = md.replace("{{AI_COUNT}}", str(len(PLATFORMS)))
    for t in (1, 2, 3):
        md = md.replace(f"{{{{AI_TIER_TABLE:{t}}}}}", summary_table(lang, t))
        md = md.replace(f"{{{{AI_TIER_CARDS:{t}}}}}", cards(lang, t))
        md = md.replace(f"{{{{AI_TIER_COUNT:{t}}}}}", str(sum(1 for p in PLATFORMS if p["tier"] == t)))
    return md


def write_csv(path, lang):
    keys = ["name", "tier", "website", "apply", "cats", "reqs", "geo", "langs", "pay", "referral",
            "process", "classif", "latest", "verified", "sources"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["platform", "tier", "website", "apply_link", "job_categories", "requirements",
                    "geography", "languages", "compensation", "referrals", "application_process",
                    "classification", "latest_developments", "last_verified", "sources"])
        for p in PLATFORMS:
            row = []
            for k in keys:
                v = p[k]
                if isinstance(v, dict):
                    v = v[lang]
                elif k == "sources":
                    v = " | ".join(v)
                elif k == "verified":
                    v = _verified(p, lang)
                row.append(v)
            w.writerow(row)


if __name__ == "__main__":
    for t in (1, 2, 3):
        print(t, [p["name"] for p in PLATFORMS if p["tier"] == t])
    print(len(PLATFORMS), "platforms")
