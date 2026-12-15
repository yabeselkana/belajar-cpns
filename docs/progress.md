# Progress — foundation 2026-12-15

## Status terbaru — revisi konten penalaran v2, 15 Desember 2026

Audit mencakup 330 soal dan 21 modul. V1 terlalu dangkal (69–108 kata/modul) dan memiliki petunjuk panjang opsi TKP (108/135 kunci paling panjang). Edisi reasoning-v2 memperbarui seluruh butir, memperluas materi menjadi 410–447 kata inti per modul, menyediakan 42 contoh pembahasan, dan menautkan sumber primer lengkap pada reader/perpustakaan sumber. Modul LAN dan framework AKM diberi konteks Latsar/numerasi, bukan soal asli SKD. Kerangka 110 keluarga/3 variasi dipertahankan dan tidak diklaim 330 konstruk independen.

Tiga tes revisi mula-mula gagal (isi/versi lama dan kolom versi belum ada), kemudian lulus. Suite final `.tools/revision-final-suite.log`: **26 lulus, 0 gagal** dengan RUST_TEST_THREADS=2. Clippy semua target dengan -D warnings dan format check bersih. `python scripts/verify_content_revision.py`: 330 butir, 21 modul, 99 pemeriksaan model/hitung eksak, 12/135 kunci TKP terpanjang. Manifest per butir docs/content-audit-v2.json mencatat metode dan batasnya.

Frontend menampilkan contoh bertahap, referensi beserta konteks/edisi, library sumber, edisi sesi serta pembahasan sumber. Renderer memakai isian dan penanda orientasi yang terlihat; `npm run check:figures` lulus untuk 15 gambar soal dan 75 opsi termasuk matriks 3×3. Ini pemeriksaan markup, bukan pemeriksaan visual browser. Build TypeScript/Vite diperiksa terpisah.

Migrasi `2026_12_15_000004_revise_learning_content` berhasil diterapkan di database lokal dan backend kembali aktif pada port8000 (PID9104 saat verifikasi). Tidak menulis ulang sesi/arsip historis atau menghapus akun/profil. Material ID dipertahankan; review lama diberi versi foundation-v1 dan tidak disajikan sebagai hasil cek reasoning-v2. Smoke HTTP melalui origin5173: policy reasoning-v2, bank330, materi Pancasila445 kata/7bagian/2contoh, referensi lengkap, figural matriks3×3 tersedia, kunci checkpoint tersembunyi; mutasi tanpaCSRF403, logout204, akses sesudahlogout401. Tidak membuat sesi atau hasil latihan palsu pada akun peserta.

Tidak ada pengakuan bahwa rubrik TKP adalah kunci BKN, tingkat kesulitan sudah dikalibrasi, atau semua soal lama telah diperoleh. Lihat cat-content.md untuk sumber dan batas audit. Perpustakaan juga menautkan buku Paragraf Badan Bahasa (2014,114halaman) dan OpenStax bab logika berbahasa Inggris; bukan soal asli SKD.

## Status terbaru — Tryout CAT, 15 Desember 2026

Tiga paket aktif, masing-masing 110 soal (TWK 30/TIU 35/TKP 45), total 330 butir editorial termasuk variasi keluarga soal. Policy struktur/poin/ambang bersumber Kepmen PANRB 674/2026. Rubrik opsi TKP editorial; arsip historis terverifikasi tetap kosong. Distribusi dan kesulitan tidak diklaim mewakili frekuensi atau kesulitan ujian sebenarnya. Lihat cat-content.md.

Menu Tryout CAT mencakup petunjuk/pengakuan rubrik, kategori pembanding, durasi 100/130, sesi aktif/resume, autosave pilihan/tanda ragu/kosongkan, navigasi 110 soal, timer server, konfirmasi selesai, hasil dan pembahasan. Dashboard memiliki tautan latihan. Soal figural memakai SVG terstruktur.

Verifikasi aktual:

- Tes awal CAT: 5 gagal 404 sebelum endpoint ada (`.tools/cat-red.log`).
- Suite penuh: **23 lulus, 0 gagal** (`.tools/cat-final-tests.log`), RUST_TEST_THREADS=2. Satu percobaan paralel sebelumnya mengalami timeout acquire koneksi PostgreSQL; pembatasan dua tes menghasilkan suite berhasil. Validator awal juga menemukan pembahasan pendek, kemudian pembahasannya dilengkapi.
- Sembilan tes CAT meliputi komposisi/keunikan bank, key hiding, kepemilikan, validasi, penyimpanan/pengosongan, maksimum 550 dan idempotensi, deadline, akomodasi, skor parsial TKP, batas tiap kategori, dua start bersamaan, dan sesi baru setelah kedaluwarsa. Setelah perbaikan saran lint, sembilan tes CAT lulus kembali (`.tools/cat-postlint-tests.log`).
- `cargo clippy --all-targets -- -D warnings` **berhasil tanpa warning** (argumen diteruskan lewat parameter CargoArgs helper). Format Rust dicek; build frontend TypeScript + Vite berhasil, JS 380.74 kB/gzip 118.14 kB.
- Migrasi `2026_12_15_000003_create_tryouts` diterapkan pada database development, tanpa menghapus akun/profil/materi. Backend lokal dinyalakan kembali di 8000; frontend 5173.
- Smoke HTTP melalui origin5173: health200; login cookie/CSRF berhasil; katalog330, paket3, policy2026, komposisi30/35/45 dan durasi100; mutasi tanpaCSRF403; logout204; katalog sesudahlogout401. Tidak membuat sesi latihan palsu pada akun peserta lokal.
- Pemeriksaan visual browser belum berhasil: CUA gagal menulis kernel assets (os error3). Build dan alur HTTP bukan bukti pemeriksaan visual desktop/mobile.

Catatan di bawah adalah riwayat fase sebelumnya; pernyataan kendala lama tidak menggantikan status terbaru ini.

## Status terbaru — modul materi, 15 Desember 2026

Fondasi kini lolos seluruh suite sebelumnya (9 tes), dan smoke HTTP: login dengan CSRF berhasil, tanpa CSRF ditolak 403, logout 204, GET /me sesudah logout 401. Kendala disk sebelumnya sudah tidak menghalangi pengujian ini.

Materi: 21 modul tersimpan melalui migrasi forward-only 2026_12_15_000002_create_learning_materials, beserta tabel review dan arsip historis. Modul TWK 7, TIU 8, TKP 6. Katalog bukan kumpulan soal asli; label orisinal dan belum ditelaah ahli ditampilkan.

Empat tes baru mula-mula gagal karena route belum tersedia, lalu lulus. Ditambah pengujian statistik 60 fixture terisolasi (tidak masuk aplikasi nyata), suite penuh terbaru: **14 tes lulus, 0 gagal**. Cakupan: filter/search, kunci disembunyikan, review terisolasi dan upsert, input pilihan invalid, izin admin, deduplikasi, recall dikecualikan, empty state, frekuensi dan tren.

Frontend: TypeScript + production build berhasil; 1799 modul; bundle JS 362.21 kB (gzip 113.14 kB). Format Rust diperiksa. `scripts/cargo.ps1 clippy --all-targets` berhasil tanpa warning (13.23 detik pada pemeriksaan akhir). Pemeriksaan melalui proxy frontend port 5173 juga berhasil: cookie/CSRF, login, katalog 21 materi (12 pada halaman pertama), dan logout.

Migrasi sudah diterapkan pada database aplikasi tanpa menghapus akun. Backend lokal sudah direstart dengan executable baru; frontend Vite merespons HTTP 200. Smoke HTTP akun peserta lokal: login berhasil, 8 materi TIU tersedia, Deret Angka terbaca, kunci tidak dikirim. Korpus historis nyata = **0**; analisis menampilkan insufficient_data. Tidak ada klaim analisis seluruh soal terdahulu.

Browser tool masih gagal inisialisasi kernel, sehingga pemeriksaan visual interaktif desktop/mobile belum dilakukan. Hasil build dan HTTP tidak disamakan dengan verifikasi visual.

Bagian di bawah merupakan catatan kondisi sebelumnya; kendala fondasi yang sudah ditangani dicatat di status terbaru ini.

Pelaksanaan inline. Blueprint: architecture.md, erd.md, api.md, roadmap.md.
Ruling: “gas lah” merupakan instruksi lanjut eksekusi; tidak menambahkan persetujuan proses atau delegasi.
Ruling: gunakan native session guard Laravel Rust, bukan paket Sanctum PHP; same-origin proxy mempertahankan CSRF tanpa token di localStorage.
Ruling: API REST dan frontend terpisah mengesampingkan Inertia skeleton.
## Hasil implementasi

- Skeleton resmi aplikasi v0.3.0 dan crate laravel-rust =0.3.0. Rust 1.100.1 dipasang tanpa mengubah PATH global; helper Cargo mengatur environment hanya untuk prosesnya.
- Migrasi roles, users, profil peserta, audit, sessions/cache/jobs. Peran fixed: 1 participant, 2 mentor, 3 super_admin, ditetapkan oleh migrasi; registrasi publik selalu participant.
- API /api/v1: csrf-cookie, register, login, logout, me, profile, dashboard, admin/participants. Native session dan CSRF dalam middleware web; policy dan throttle.
- Command lokal users:role, tidak ada admin/password demo.
- UI React terpisah: login/register, onboarding/profil, dashboard profil aktual, daftar peserta bagi super admin. Materi/latihan/AI berstatus tahap lanjutan, tanpa statistik contoh.

## Bukti pengujian

1. `scripts/cargo.ps1 test --test identity` sebelum endpoint: 0 lulus, 7 gagal karena endpoint belum tersedia (Not Found). Log lokal `.tools/identity-red.log`.
2. Setelah implementasi, perintah yang sama: **7 lulus, 0 gagal**, test profile selesai 47.15 detik, eksekusi 2.47 detik. Log `.tools/identity-green.log`.
3. Cakupan: role injection registrasi, email unik lowercase, password tidak bocor, guest tidak mengakses profil, kredensial, peserta ditolak dari admin, profil owner terisolasi dan upsert, input invalid tidak disimpan.
4. `npm run typecheck` dan `npm run build`: berhasil; Vite 8.4.3, 1797 modul, bundle JS 344.65 kB (gzip 108.89 kB).
5. Pemeriksaan seluruh suite `scripts/cargo.ps1 test`: **belum berhasil**, linker MSVC gagal saat disk penuh. Ini kegagalan environment, bukan suite hijau. Log `.tools/test-suite.log`. Tes boilerplate resmi api.rs/welcome.rs tetap ada; tidak dihapus untuk mengecilkan suite.
6. `cargo metadata --no-deps`: manifest valid, aplikasi cpns-smart-learning 0.1.0, minimum Rust 1.99. Format Rust dijalankan lalu dicek.

## Kendala dan pemulihan

Instalasi MSVC Build Tools via winget berhenti dengan 0x80070070 (disk penuh). Compiler dan SDK yang terpasang sempat berhasil mengompilasi aplikasi dan menjalankan tujuh feature test, tetapi status instalasi Windows belum lengkap. Toolchain/registry sempat dikompresi untuk mengurangi penggunaan disk; tidak ada berkas pribadi/proyek lain yang dihapus.

Suite penuh kembali menghabiskan C: sampai 0 byte. Percobaan penulisan manifest pada kondisi itu menghasilkan berkas kosong; manifest telah dipulihkan dan `cargo metadata` membuktikan valid. Build aplikasi yang gagal dibersihkan dengan `cargo clean -p cpns-smart-learning` (266.2 MiB), dependensi tetap tersimpan. Source, lockfiles, konfigurasi rahasia dan database tetap ada.

Database khusus proyek (PostgreSQL 18, SCRAM, password acak, loopback port 55432) sudah disiapkan. Kredensial hanya dalam .env lokal; database utama belum dimigrasi untuk penggunaan aplikasi. Database dan dev server dihentikan setelah pengujian. Tidak ada aplikasi yang dinyatakan sedang berjalan.

Browser inspection belum terlaksana: browser tool gagal inisialisasi kernel. Alur HTTP cookie/CSRF nyata, pemeriksaan clippy dan suite penuh masih tertunda. Fase 1 **belum dinyatakan selesai**, fase 2 belum dimulai.

## Lanjutan setelah ruang disk tersedia

Kosongkan setidaknya 5 GB di C: (lebih lega untuk compiler dan cache). Periksa/repair instalasi MSVC bila diperlukan. Jalankan start-db, cargo test penuh, clippy, migrasi database utama, lalu smoke test HTTP register → me → onboarding → logout → 401; periksa permintaan tanpa CSRF ditolak. Setelah itu verifikasi UI desktop/mobile dan baru lanjut fase core learning.
