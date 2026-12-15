# CPNS Foundation Implementation Plan

> Execution: inline, sesi utama; pengguna melarang delegasi tanpa izin tersendiri.

**Goal:** Fondasi Laravel Rust dan React API yang berjalan dengan autentikasi, peran dan onboarding persisten.
**Architecture:** React SPA terpisah, Vite same-origin API proxy, Laravel Rust native session/CSRF, PostgreSQL.
**Tech Stack:** Laravel Rust 0.3.x, Rust >=1.99, Node 24.11, React, TypeScript, Tailwind, Axios, TanStack Query.
**Spec:** ../../architecture.md, ../../erd.md, ../../api.md, ../../roadmap.md; spesifikasi asli tersimpan di docs/requirements.txt.

## Global Constraints
- Tidak menggunakan subagen atau sesi model lain.
- Tidak ada kunci jawaban, data histori, aturan seleksi atau statistik buatan di UI.
- API dan validasi backend; frontend terpisah.
- Fase 1 harus lolos sebelum fase 2.

## Review Focus
- Registrasi tidak dapat menaikkan peran dari payload publik.
- Email dengan kapital berbeda tetap unik.
- Data onboarding selalu milik pengguna aktif.
- Password tidak muncul dalam respons.
- Cookie mutasi memerlukan CSRF dan logout memutus akses.

### Task 1: Toolchain dan skeleton
- [x] Pasang Rust; unduh skeleton resmi dan dependensi versi terkunci. MSVC/SDK sempat menjalankan tes tetapi installer Windows belum lengkap karena disk penuh.
- [x] Siapkan konfigurasi contoh PostgreSQL dan database tes terpisah; tanpa rahasia dalam git.
- [ ] Verifikasi skeleton dapat dikompilasi sebelum fitur ditambahkan.

### Task 2: Identitas dan profil
Files: backend/database/migrations/*, backend/src/models/{user,role,participant_profile}.rs, backend/src/http/handlers/{registrations,sessions,profiles,participants,dashboard}.rs, backend/src/routes/web.rs, backend/tests/identity.rs.
Interfaces: JSON /api/v1 endpoints dalam docs/api.md; authenticated User native guard.
- [x] Tulis feature tests register (201, participant paksa), email duplikat (422), profil guest (401), admin participant (403), simpan profil sendiri dan input invalid (422).
- [x] Jalankan tes dan lihat gagal karena route/fitur belum ada.
- [x] Implementasikan migrasi roles/profil/audit, model, input tervalidasi, handler, policy dan throttle. Tujuh tes fitur lulus.
- [ ] Jalankan cargo test, cargo fmt --check, cargo clippy --all-targets; koreksi kegagalan.

### Task 3: Frontend
Files: frontend/src/{App,api,types}.tsx/ts, frontend/src/styles.css, frontend/vite.config.ts.
Interfaces: kontrak Task 2, Axios credentials/XSRF dan TanStack Query cache.
- [x] Buat login/register, shell responsif, onboarding, profil dan dashboard dengan empty/error/loading state.
- [ ] Verifikasi types dan build; smoke test alur register, simpan onboarding, logout/login dengan backend nyata.
- [ ] Review diff sendiri, catat batas dan hasil aktual di docs/progress.md dan README.
