# Materials Implementation Plan

Execution: inline; tanpa subagen.
Goal: materi yang dapat dibaca dan diuji pemahamannya, serta analisis yang jujur terhadap kelengkapan data.
Spec: ../specs/2026-12-15-materials-design.md.

- [x] Verifikasi fondasi dengan cargo test; 9 tes lulus.
- [x] Tulis feature test materi dan corpus (guest, key hidden, review ownership, admin import, empty state, recall excluded, dedup).
- [x] Jalankan tes gagal karena route belum ada.
- [x] Tambahkan katalog ajar orisinal dengan referensi, migrasi forward-only, model, handlers, kebijakan import dan agregasi.
- [x] Implementasikan menu Materi dan Analisis, reader, cek pemahaman, pencarian/filter/pagination dan error/empty state.
- [x] Jalankan cargo test penuh (14 lulus), cargo fmt, build frontend; migrasi database nyata, smoke HTTP login/list/detail/analysis. Review persisten diuji pada database tes terisolasi.
- [x] Restart backend lokal agar UI memuat fitur baru; dokumentasikan batas korpus yang tersedia.
