# Materi dan analisis sumber

Permintaan: tampilkan materi yang perlu diprioritaskan, berdasarkan analisis soal terdahulu bila datanya tersedia. Eksekusi inline sesuai instruksi pengguna; tidak ada subagen. Instruksi langsung implementasi melanjutkan workflow yang sudah disepakati.

## Pendekatan

Dipilih: perpustakaan materi tersimpan di PostgreSQL, isi ajar orisinal, referensi resmi dan tahun terlihat, cek pemahaman tersimpan. Analisis memisahkan cakupan kisi-kisi dari frekuensi soal terverifikasi. Mengarang seluruh arsip soal atau memakai soal simulasi sebagai soal asli ditolak karena tidak dapat dipertanggungjawabkan.

Sumber BKN 2021/2024 mendukung kelompok kompetensi. Itu bukti cakupan materi, bukan frekuensi per topik, dan tidak menetapkan aturan 2026. BKN menyatakan simulasi menggunakan soal contoh. Arsip lengkap semua soal asli belum tersedia dalam proyek dan belum ditemukan sebagai dataset publik yang dapat diverifikasi.

## Perilaku

Peserta membuka menu Materi → filter TWK/TIU/TKP atau cari judul → baca konsep, langkah, contoh, kesalahan umum, referensi → jawab cek pemahaman → backend memeriksa jawaban dan menyimpan hasil miliknya. Membuka halaman tidak menandai penguasaan. Contoh dibuat untuk pembelajaran, bukan soal asli CPNS; TKP tidak diberi bobot resmi buatan.

Halaman Analisis menampilkan jumlah sampel layak, tahun, sumber, frekuensi dalam korpus tersedia, tren hanya jika sedikitnya dua tahun, serta batasnya. Dataset kosong menghasilkan data belum cukup, tanpa peluang kemunculan atau klaim kelulusan. Ambang heuristik 30 sampel total dan 5 sampel topik hanya menentukan kecukupan peringkasan deskriptif, bukan confidence statistik atau probabilitas. Persentase frekuensi tidak ditafsirkan sebagai peluang ujian mendatang.

Rekomendasi awal mengikuti cakupan resmi dan estimasi pribadi onboarding yang dilabeli. Hasil satu cek pemahaman tidak menjadi diagnosis kemampuan. Admin dapat memasukkan arsip dengan tahun, sumber, lokasi bukti, jenis dan pernyataan verifikasi; hanya jenis released_exam yang diverifikasi admin dihitung, recall/practice dikecualikan. Deduplikasi SHA-256 teks ternormalisasi+tahun. Atribusi verifikasi selalu admin, bukan otomatis BKN.

## Data dan API

materials(id, slug unique, subject, title, summary, minutes, body text JSON, timestamps).
material_reviews(id, user_id FK, material_id FK, selected_option, is_correct, timestamps), unik pasangan user/material; cek terbaru bukan kumpulan sampel soal independen.
historical_questions(id, fingerprint unique, material_id FK, year, statement, source_url, source_title, source_locator, source_kind, verified, timestamps).

GET /materials?subject=&search=&page=, GET /materials/{material}, POST /materials/{material}/review, GET /material-analysis, POST /admin/historical-questions. Seluruhnya autentikasi; review milik user aktif; import hanya super admin; kunci/pembahasan cek tidak dikirim sebelum jawaban diserahkan.

## Referensi

- https://www.bkn.go.id/wp-content/uploads/2021/09/Pengumuman-Jadwal-SKD-CPNS-BKN-2021.pdf
- https://www.bkn.go.id/unggahan/2024/10/00-Pengumuman-Jadwal-SKD-CPNS-BKN-T.A.-2024.pdf
- https://jdih.menpan.go.id/dokumen-hukum/keputusan-menteri-pendayagunaan-aparatur-negara-dan-reformasi-birokrasi-nomor-321-tahun-2024-tentang-1851
- https://cat.bkn.go.id/simulasi/register/syarat_ketentuan
- https://jdih.dpr.go.id/index/uu1945

## Verifikasi

Jalankan suite fondasi terlebih dahulu. Uji autentikasi materi, filter, penyembunyian kunci, jawaban benar/salah, isolasi review, izin import, deduplikasi, exclusion recall, dataset kosong dan statistik corpus. Uji build TypeScript dan HTTP nyata setelah migrasi tanpa menyentuh akun/profil yang ada.
