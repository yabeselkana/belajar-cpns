# Tryout CAT SKD 2026

Pengguna meminta simulasi CAT dengan jumlah soal resmi, bank soal banyak, bobot sesuai ketentuan, dan analisis yang akurat. Pelaksanaan inline; tidak menggunakan subagen. Lanjut implementasi sesuai instruksi pengguna, tanpa menambah persetujuan proses.

## Acuan yang diverifikasi

Kepmen PANRB 674/2026, Lampiran I bagian F halaman 15–19 dan Lampiran II halaman 23–24. PDF resmi: https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf . PDF bertanggal 20 November 2026; metadata portal sempat mencantumkan 19 November, sehingga UI tidak menambahkan tanggal yang berpotensi keliru.

SKD 110 soal: TWK30/TIU35/TKP45. Durasi umum100 menit; mode130 menit untuk konteks disabilitas sensorik netra pada kebutuhan khusus disabilitas. TWK/TIU benar5 salah/kosong0; TKP opsi1..5 kosong0. Maksimum550:150/175/225. Ambang umum65/80/166; cumlaude/diaspora total311 dan TIU85; disabilitas/Papua total286 dan TIU60; olahragawan bergantung nilai terendah peserta kelompok sehingga tidak disimpulkan dari satu simulasi.

2026 memasukkan penalaran induktif dan penalaran matriks pada TIU. Bank mengikuti cakupan ini. Dokumen tidak memuat komposisi soal per subtopik, bobot per opsi soal asli TKP, kalibrasi kesulitan, atau probabilitas kemunculan. Tidak mengklaim menganalisis seluruh soal asli; dataset historis terverifikasi aplikasi masih0.

## Pendekatan

Dipilih: 3 paket awal, masing-masing110soal, total330 latihan orisinal. Paket memiliki campuran topik lintas kompetensi, bukan alokasi prediksi. Variasi numerik dan keluarga skenario ditandai sebagai variasi, bukan330kompetensi independen. Kunci TWK/TIU dihitung atau dijelaskan; bobot opsi TKP berdasarkan rubrik editorial yang eksplisit dan belum ditelaah ahli. Alternatif menganggap bobot TKP buatan sebagai bobot resmi ditolak. Tidak mengambil soal bocoran atau menyamakan bank ini dengan arsip historis.

Alur: katalog paket → petunjuk dan pengakuan batas rubrik → mulai/resume → layar CAT dengan navigasi nomor, kategori, timer, simpan dan lanjut, hapus jawaban, tanda ragu → konfirmasi akhiri → hasil per kategori dan pembahasan semua opsi. Reload memulihkan sesi dari backend. Jawaban belum tersimpan ditandai; navigasi tidak membuangnya diam-diam. Tidak ada klaim lulus seleksi.

## Integritas

Deadline absolut disimpan server, tidak direset reload. Setiap baca/mutasi sesi memeriksa deadline; kedaluwarsa difinalisasi tanpa menerima jawaban terlambat. Sesi aktif satu per peserta, pembuatan memakai lock pengguna. Jawaban dan finalisasi memakai transaction+row lock sesi yang selalu difilter owner; akses silang404. Finalisasi idempoten dan skor dihitung dari snapshot backend, bukan payload klien.

Snapshot menyimpan versi kebijakan, soal, urutan opsi, poin dan pembahasan; field private tidak diserialisasi. Sebelum selesai hanya teks/diagram/opsi/nomor yang dikirim. TKP dibedakan antara jawaban terbaik dan poin parsial. Status pemenuhan ambang simulasi sesuai kelompok pilihan; bukan jaminan peringkat/kelulusan. Timer frontend hanya tampilan; server menentukan penerimaan jawaban.

## Data/API

tryout_questions: id, package_index, subject, topic, prompt, content_hash unique, body private JSON, timestamps.
practice_sessions: id, user_id FK, package_index, status, duration_minutes, started_at, deadline_at, finished_at nullable, snapshot private JSON, policy private JSON, result private JSON nullable, timestamps.
practice_answers: id, practice_session_id FK, position, selected_option nullable, flagged, timestamps; unik(session,position).

GET /tryouts: kebijakan, bank/paket dan riwayat milik peserta. POST /practice-sessions {package_index, accommodation, category, acknowledge_rubric:true}; GET /practice-sessions/{id}; PUT /practice-sessions/{id}/answers/{position} {selected_option:0..4|null,flagged:boolean}; POST /practice-sessions/{id}/submission. Seluruh API auth/CSRF. Mutasi hanya peserta; daftar paket boleh dibaca semua peran.

## Verifikasi

TDD:110 dan komposisi,3paket/330 dan opsi valid/unik, tanpa kunci aktif, isolasi owner, input invalid, sesi aktif tidak ganda, maksimum550 dan TKP parsial, deadline100/130, late answer ditolak, reload tidak mereset, submission idempoten, hasil hanya setelah selesai. Suite lama tetap berjalan. Build frontend, Clippy, migrasi preserve akun, smoke HTTP melalui proxy, restart backend lokal.
