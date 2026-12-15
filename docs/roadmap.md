# Roadmap

1. Foundation: toolchain, PostgreSQL, API sesi + CSRF, roles, profil, UI terintegrasi, test register/login/akses/profil. Gate: cargo test, cargo clippy, frontend typecheck dan production build berhasil, smoke test cookie/CSRF nyata.
2. Core learning: katalog kurikulum, bank soal terverifikasi, snapshot sesi, timer server, jawaban, finalisasi dan skor berbasis konfigurasi periode. Gate: integrasi practice end-to-end, isolasi peserta, tidak ada bocoran kunci, submission idempoten.
3. Monitoring: agregat jawaban, grafik, streak berbasis aktivitas selesai, mentor assignments, filter dan pagination. Gate: agregat cocok dengan fixture jawaban dan akses mentor terisolasi.
4. Intelligence: provenance historis, sample-aware weakness, prioritas, jadwal adaptif, queue AI dengan output terstruktur. Gate: insufficient-data state, output AI invalid ditolak, tidak memakai soal demo sebagai histori.
5. Optimization: reminder, PDF/Excel, backup/restore teruji, audit, beban, keamanan dan operasional produksi. Gate: restore pada database terpisah, pengujian ekspor dan evaluasi performa.

Setiap fase menambah migrasi forward-only, endpoint, integrasi frontend, pengujian dan dokumentasi. Tidak melanjutkan fase berikutnya bila gate fase sebelumnya belum lolos. Tidak ada data historis/peraturan/skor contoh yang dibuat seolah resmi.
