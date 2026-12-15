# CPNS Smart Learning — rancangan sistem

Tanggal: 15 Desember 2026. Stack dipilih pengguna: Laravel Rust, React + TypeScript, PostgreSQL. Pelaksanaan langsung dalam sesi utama, tanpa subagen.

## Kebutuhan dan keputusan

Platform untuk peserta, mentor, dan super admin; belajar, latihan, monitoring, dan strategi personal berbasis aktivitas tersimpan. Laravel Rust adalah backend utama. Alternatif Laravel PHP dengan layanan Rust terpisah ditolak pengguna. Inertia bawaan skeleton tidak dipakai untuk komunikasi aplikasi karena spesifikasi meminta frontend dan REST API terpisah.

Browser → React SPA → `/api/v1/*` → Laravel Rust → PostgreSQL.
Saat pengembangan Vite memproksikan `/api` dan `/up` ke backend. Produksi menggunakan reverse proxy dengan satu origin, cookie HttpOnly dan CSRF. Tidak menyimpan token autentikasi di localStorage. Autentikasi sesi native framework menggantikan permintaan Sanctum PHP; API sesi didaftarkan dalam grup middleware web supaya sesi dan CSRF aktif. API stateless tetap terpisah.

## Batas modul

- Identitas: register peserta saja, login, logout, profil pengguna, RBAC; peran tidak dapat dipilih saat registrasi.
- Profil belajar: onboarding milik pengguna aktif, target dan waktu belajar tervalidasi. Target merupakan sasaran pribadi, bukan ketentuan seleksi resmi.
- Kurikulum: subjects → topics → materials; penyelesaian aktivitas terpisah dari penguasaan kemampuan.
- Latihan: bank soal terverifikasi → snapshot soal sesi → jawaban → hasil. Kunci, bobot, dan pembahasan disembunyikan sampai finalisasi. Finalisasi atomik dan idempoten.
- Monitoring: agregasi data aktual; belum ada latihan ditampilkan sebagai belum tersedia, bukan skor contoh.
- Intelligence: statistik dengan jumlah sampel, periode, sumber; tidak memberi kesimpulan dari data tidak cukup. Rekomendasi deterministik tetap dapat berjalan sebelum AI aktif.
- AI: backend-only API key; structured output tervalidasi, job antrean, snapshot input dan versi model tercatat. Tidak mengirim email atau data pribadi yang tidak perlu.

## Keamanan dan integritas

Mentor hanya boleh melihat peserta penugasannya. Peserta hanya mengakses profil dan hasil sendiri. Super admin ditetapkan melalui command lokal, bukan input publik. Password memakai tipe Password/PasswordHash framework. Login dan registrasi dibatasi. Mutasi memerlukan CSRF. Query terparameterisasi dan foreign key menjaga data. Audit menyimpan pelaku, aksi dan target, tanpa password/token.

Tryout saat ini memakai policy kode berversi `skd-2026-editorial-v1`, dengan sumber Kepmen PANRB 674/2026. Policy dan soal dibekukan dalam snapshot setiap sesi. Pengelolaan periode melalui tabel/admin exam_periods masih rancangan lanjutan. Bank latihan editorial dibedakan dari arsip soal historis. Perbandingan ambang tidak menyatakan kelulusan atau kesetaraan skor dengan CAT BKN.

Implementasi CAT: handler resource tipis memanggil actions/practice. Pembuatan sesi mengambil lock pengguna; baca/mutasi/finalisasi mengambil lock sesi dalam transaksi. Satu peserta memiliki satu sesi aktif. PUT setelah deadline memfinalisasi dalam transaksi lalu handler mengembalikan 409 setelah commit. Skor dihitung dari snapshot privat, bukan input klien; finalisasi berulang mengembalikan hasil yang sama. Payload aktif memakai allowlist tanpa poin/pembahasan. localStorage hanya menyimpan ID sesi untuk navigasi, bukan kredensial atau jawaban/kunci.

## Tahap pertama

Fondasi yang dapat diuji: migrasi identitas dan profil, autentikasi API, RBAC, onboarding tersimpan, UI login/register/onboarding/dashboard kosong dengan data profil aktual. Menu fase selanjutnya tidak berpura-pura berfungsi. PostgreSQL utama dan database pengujian terpisah. Toolchain dan dependensi dikunci ke versi yang terverifikasi.

## Sumber teknis

- https://github.com/laravel/rust/tree/v0.3.0 — skeleton aplikasi, commit fbfe5334914f8dcb3808d6ca4233a80dc5bbc2a2.
- https://laravel.com/rust/docs — dokumentasi resmi; implementasi mengikuti docs yang dibundel crate terpasang.

Framework masih beta. Kompatibilitas tidak diasumsikan dari API Laravel PHP. Fase berikutnya dimulai setelah fungsi pokok fase pertama lolos pengujian.
