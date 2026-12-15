# CPNS Smart Learning

Platform persiapan CPNS. Backend **Laravel Rust resmi**, frontend React + TypeScript terpisah dan PostgreSQL. Pengerjaan mengikuti fase dalam spesifikasi pengguna; belum seluruh platform selesai.

## Struktur

```
backend/       Laravel Rust v0.3.0, migrasi, API, policy dan feature tests
frontend/      React SPA, Axios, TanStack Query, Tailwind, Vite
docs/          kebutuhan, arsitektur, ERD, kontrak API, roadmap dan hasil verifikasi
scripts/       helper PowerShell untuk Cargo dan database lokal
.tools/        data PostgreSQL/log lokal (diabaikan git)
```

## Persiapan

Rust >=1.99, Cargo, compiler C++ MSVC + Windows SDK pada Windows, Node.js >=24.11 dan PostgreSQL. Laravel Rust masih beta; dependensi terkunci di Cargo.lock/package-lock.json. CLI Laravel PHP dari Laragon tidak digunakan untuk menjalankan backend Rust.

Konfigurasi rahasia berada di `backend/.env` dan `backend/.env.testing`, keduanya tidak masuk git. Pada mesin sesi ini database khusus proyek berada di port **55432**, tidak memakai akun/kredensial database lain. Database development `cpns_smart`, database tes `cpns_smart_test`.

Pada mesin lain: salin `backend/.env.example` ke `.env`, isi DATABASE_URL ke database yang tersedia, buat `.env.testing` dengan database berbeda, lalu jalankan key:generate dan migrate. Pengujian membutuhkan izin membuat database terisolasi milik test runner; jangan arahkan tes ke database produksi.

## Menjalankan

PowerShell dari root proyek:

```powershell
./scripts/start-db.ps1
./scripts/cargo.ps1 run -- key:generate
./scripts/cargo.ps1 run -- migrate
./scripts/cargo.ps1 run
```

Terminal kedua:

```powershell
cd frontend
npm ci
npm run dev
```

Buka http://127.0.0.1:5173. Vite meneruskan `/api` ke backend port 8000. Hindari mencampur hostname localhost dan 127.0.0.1 agar cookie konsisten. Build frontend menghasilkan `frontend/dist`; preview frontend sendiri tidak memiliki proxy API sehingga tidak dipakai untuk login. Produksi harus memasang reverse proxy satu origin: `/api/*` dan `/up` ke backend, path lain ke SPA, HTTPS, APP_DEBUG=false, cookie secure, dan backup database terjadwal.

Helper cargo.ps1 menambahkan toolchain ke PATH proses saja dan memilih compiler MSVC Windows. Di Linux/macOS gunakan `cd backend` lalu perintah `cargo` biasa. Helper tidak mengubah PATH global.

## Verifikasi

```powershell
./scripts/cargo.ps1 test
./scripts/cargo.ps1 clippy --all-targets
./scripts/cargo.ps1 fmt -- --check
cd frontend
npm run typecheck
npm run build
```

Lihat [hasil aktual](docs/progress.md). Berhasil build frontend tidak membuktikan backend atau autentikasi sudah berjalan.

## Pengelolaan akses

Registrasi publik hanya menghasilkan peserta. Command `users:role EMAIL ROLE` dijalankan lokal oleh operator untuk menetapkan mentor/super_admin pada akun yang sudah terdaftar, setelah backend lolos kompilasi. Tidak ada akun admin atau kata sandi demo bawaan.

```powershell
./scripts/cargo.ps1 run -- users:role admin@example.com super_admin
```

## Dokumen

- [Arsitektur](docs/architecture.md)
- [ERD](docs/erd.md)
- [Kontrak API](docs/api.md)
- [Roadmap dan gate setiap fase](docs/roadmap.md)
- [Spesifikasi asli](docs/requirements.txt)

Target onboarding adalah sasaran pribadi. Materi dan tryout CAT sudah tersedia; monitoring lintas peserta dan AI berada pada tahap lanjutan. Soal latihan tidak diperlakukan sebagai soal historis asli.

## Materi belajar dan analisis

Menu **Materi belajar** menyediakan 21 modul (TWK 7, TIU 8, TKP 6), pencarian/filter, referensi, dan cek pemahaman yang tersimpan per peserta. Edisi `reasoning-v2` memperluas tiap modul menjadi 410–447 kata penjelasan inti, dua contoh pembahasan, dan tautan naskah sumber lengkap. Ada modul LAN, konstitusi/UU, EYD V dan framework AKM; konteks Latsar/numerasi umum dibedakan dari soal SKD. Contoh disusun mandiri dan belum ditelaah ahli independen. Cakupan terbaru memakai Kepmen PANRB 674/2026; analogi verbal juga dipertahankan sebagai latihan relasi dari cakupan terdahulu.

Menu **Analisis materi** membedakan cakupan resmi, frekuensi korpus arsip terverifikasi admin, dan estimasi pribadi profil. Korpus historis awal kosong; aplikasi tidak mengarang peluang soal keluar. Admin dapat memasukkan arsip melalui formulir yang memerlukan sumber/tahun/lokasi bukti. Recall dan soal latihan tidak masuk hitungan soal asli terverifikasi. Lihat desain dan batas lengkap pada [rancangan materi](docs/superpowers/specs/2026-12-15-materials-design.md).

Migrasi tambahan dijalankan dengan `./scripts/cargo.ps1 run -- migrate`; mempertahankan akun dan profil yang sudah ada. Kredensial akun peserta lokal yang dibuat sebelumnya tetap berlaku. Setelah perubahan kode backend, hentikan proses lama dengan Ctrl+C lalu jalankan kembali backend.

## Tryout CAT

Menu **Tryout CAT** menyediakan **3 paket × 110 soal = 330 butir latihan orisinal**, termasuk variasi konteks/parameter dari 110 keluarga soal. Setiap paket: TWK 30, TIU 35, TKP 45; waktu 100 menit atau mode latihan akomodasi netra 130 menit. Struktur dan skema poin mengacu pada [Kepmen PANRB 674/2026](https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf). TWK/TIU benar 5, lainnya 0; TKP 1–5, kosong 0; maksimum 550.

Pilih kategori pembanding, baca dan centang pengakuan rubrik, lalu mulai paket. Pilihan jawaban dan tanda ragu langsung disimpan di server. Kembali melalui sesi aktif/riwayat; muat ulang tidak mereset deadline. Setelah selesai tersedia nilai per bagian, perbandingan ambang, prioritas topik dari sesi tersebut, dan pembahasan setiap opsi. Kunci tidak dikirim selama sesi aktif.

**Bobot opsi TKP bersifat editorial, bukan kunci resmi BKN.** Edisi penalaran v2 memakai kasus konstitusional, hitungan bertahap, logika bersyarat, pilihan respons yang lebih berdekatan, dan gambar multiatribut/matriks 3×3. Target menengah–lanjut belum dikalibrasi dengan respons peserta/soal BKN. Korpus soal historis terverifikasi saat penyusunan kosong sehingga tidak ada klaim telah menganalisis semua soal lampau atau peluang soal mendatang. [Dasar konten dan audit](docs/cat-content.md).

Konten aktif: `backend/resources/content/tryouts_v2.json` dan `materials_v2.json`, dibangun melalui `python scripts/build_content_revision.py`; periksa dengan `python scripts/verify_content_revision.py` dan `npm run check:figures` di frontend. Pemeriksa independen memakai aritmetika rasional/model berhingga untuk 99 soal TIU serta menghasilkan manifest seluruh 330 butir di docs/content-audit-v2.json. Pemeriksaan struktur/model tidak mensertifikasi makna bahasa, rubrik TKP, atau kesetaraan kesulitan ujian. Dua contoh tiap modul menggunakan butir bank latihan yang sama, tidak dihitung sebagai soal tambahan independen.

Migrasi revisi `2026_12_15_000004_revise_learning_content` memperbarui bank dan isi materi dengan mempertahankan ID, akun, arsip serta snapshot sesi. Cek pemahaman edisi lama diberi versi dan tidak ditampilkan sebagai hasil cek terbaru. Sesi yang sudah dimulai tetap memakai konten sebelumnya; selesaikan sesi tersebut sebelum memulai edisi baru. Berkas JSON dan generator v1 tetap dipertahankan untuk reproduksi migrasi lama. Revisi berikutnya harus memakai migrasi baru. Untuk mesin lokal ini, pengujian database dapat dibatasi dua tes paralel: `$env:RUST_TEST_THREADS='2'` sebelum `./scripts/cargo.ps1 test`.
