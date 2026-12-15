# Revisi mutu materi dan soal

Eksekusi inline, tanpa subagen. Pengguna meminta audit seluruh isi, bahan belajar sungguhan, soal lebih menantang dan kunci yang dapat diperiksa. Perbaikan memakai Laravel Rust/React yang ada.

- [x] Audit semua 330 butir dan 21 modul; simpan temuan dan sumber primer yang dibaca.
- [x] Tes terlebih dahulu: materi substansial dan bersumber, bank edisi baru, kunci numerik/logis teruji, versi review dan snapshot sesi lama aman.
- [x] Susun ulang 330 soal menjadi aplikasi/analisis bertahap; opsi TKP lebih berdekatan dengan tradeoff spesifik, petunjuk panjang jawaban diperiksa. Tetap label editorial, tidak mengaku soal asli.
- [x] Perdalam 21 materi: penjelasan terstruktur, contoh bertahap, kesalahan umum, sumber lengkap yang dapat dibuka. Modul LAN/AKM diberi konteks Latsar/numerasi, bukan sumber soal asli SKD.
- [x] Migrasi forward-only memperbarui bank/materi, mempertahankan ID materi, akun, arsip dan snapshot sesi; review lama diberi versi.
- [x] Tampilkan contoh, rujukan per bagian dan status edisi di reader/CAT; verifikasi matematika, suite backend, build, lint dan HTTP.

Bukti: 26 tes backend lulus; 99 model/hitungan dan 330 struktur konten lolos verifier; markup15soal/75opsi figural lolos; Clippy -D warnings, fmt check, build frontend dan migrasi/HTTP berhasil. Pemeriksaan visual browser tidak diklaim. Batas psikometrik, tinjauan ahli dan keaslian ujian tetap dijelaskan di cat-content.md.

Tidak ada klaim tingkat kesulitan empiris, akurasi prediksi, seluruh arsip telah dianalisis, atau rubrik TKP setara BKN. Pendalaman orisinal tidak menyalin buku/modul berhak cipta; sumber lengkap ditautkan. Tinjauan inline atas setiap keluarga tidak menggantikan validasi psikometrik/ahli.
