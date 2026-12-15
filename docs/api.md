# API v1

JSON; `Accept: application/json`; URI `/api/v1`. Frontend dan API menggunakan origin yang sama melalui proxy. Cookie sesi HttpOnly dikelola browser. Sebelum mutasi pertama, GET csrf-cookie; Axios mengirim cookie XSRF-TOKEN sebagai header X-XSRF-TOKEN. Token diperbarui setelah login/logout.

## Fase 1

| Method | Path | Akses | Respons |
|---|---|---|---|
| GET | /csrf-cookie | publik | 200 status ready + cookie CSRF |
| POST | /register | publik, throttle | 201 data user; sesi login |
| POST | /login | publik, throttle | 200 data user; sesi login |
| POST | /logout | autentikasi | 204; sesi dibatalkan |
| GET | /me | autentikasi | 200 data user, role, profile |
| PUT | /profile | peserta | 200 profil onboarding tersimpan |
| GET | /admin/participants | super_admin | 200 pagination peserta |
| GET | /dashboard | peserta | 200 profil + status tahap belajar |

Register: `{name,email,password,password_confirmation}`. Peran selalu participant; field role/role_id tambahan diabaikan. Email dinormalisasi lowercase. Password minimal 8 karakter sesuai validator framework.
Login: `{email,password}`. Kredensial salah 422 pada field email (mengikuti framework).
Profile: `{education,major,target_institution,target_formation,exam_type,target_score,daily_study_minutes,exam_date?,initial_twk?,initial_tiu?,initial_tkp?}`. Target 1..1000 sebagai aspirasi pribadi, menit 5..480, estimasi awal persentase 0..100. Tidak ditafsirkan sebagai skor/aturan resmi SKD. Backend tidak menerima user_id dari klien.

401 belum login; 403 akses ditolak/CSRF; 422 validation `{message,errors}`; 429 rate limit. Produksi APP_DEBUG=false. Dashboard fase 1 hanya profil dan status onboarding; statistik hasil latihan belum tersedia.

## Kontrak tahap lanjutan (belum diimplementasikan)

Pembaruan 15 Desember 2026: materi dan tryout CAT di bawah ini sudah diimplementasikan. Kontrak monitoring/AI tetap tahap lanjutan.

| Method | Path | Fungsi |
|---|---|---|
| GET | /materials?subject=TWK&search=&page=1 | Daftar 12 materi per halaman, tanpa body/kunci |
| GET | /materials/{slug} | Isi materi, referensi, opsi cek tanpa kunci, cek terakhir milik pengguna |
| POST | /materials/{slug}/review | `{selected_option:0..4}`; simpan cek milik user aktif, kembalikan hasil dan pembahasan |
| GET | /material-analysis | Statistik korpus terverifikasi, tahun/sumber/sampel dan batas analisis |
| POST | /admin/historical-questions | Import satu arsip bersumber; super admin saja; deduplikasi teks+tahun |

Import membutuhkan material_slug, year (2000..2100), statement, source_url, source_title, source_locator, source_kind (released_exam/recalled/practice), verified (boolean). Hanya released_exam yang diverifikasi admin masuk analisis. Tidak ada arsip historis yang dikarang atau di-seed. Ulang impor duplikat mempertahankan rekaman pertama; tidak otomatis meningkatkan status verifikasinya.

Analisis: frequency_percent = sampel topik / seluruh sampel layak ×100. Trend berupa selisih percentage points proporsi dua tahun terbaru, masing-masing minimal 30 sampel. priority_score hanya tersedia jika total ≥30, tahun ≥2 dan topik ≥5; dengan estimasi diri: 0.6×frekuensi +0.4×(100-estimasi); tanpa estimasi memakai frekuensi. Angka bukan peluang ujian, ambang bukan kepercayaan statistik. Tidak ada diagnosis kemampuan dari satu cek pemahaman.

GET /subjects, /topics, /materials; admin CRUD dengan policy.
GET /learning-plan, /progress, /history, /topic-priorities; POST /ai-analyses; GET /ai-analyses/{id}.
Admin GET /monitoring dan CRUD /official-references, /exam-periods, /questions.

Semua akses sesi dibatasi owner; payload soal aktif tidak mengandung key, points atau explanation. Deadline server menentukan waktu tersisa. Finalisasi atomik, tidak menerima skor dari klien. Statistik historis memuat sumber, rentang periode, sample_count dan keterbatasan analisis.

## CAT yang telah diimplementasikan

| Method | Path | Isi |
|---|---|---|
| GET | /tryouts | policy bersumber, jumlah bank/paket, riwayat milik user (20 terbaru, pagination) |
| POST | /practice-sessions | `{package_index:0..2,category,accommodation:boolean,acknowledge_rubric:true}`; peserta saja; mengembalikan sesi aktif yang sama bila ada |
| GET | /practice-sessions/{id} | sesi owner, 110 soal, jawaban tersimpan, sisa waktu; finalisasi bila deadline tercapai |
| PUT | /practice-sessions/{id}/answers/{position} | posisi 1..110; `{selected_option:0..4|null,flagged:boolean}`; upsert jawaban/tanda |
| POST | /practice-sessions/{id}/submission | finalisasi idempoten dan hasil beserta pembahasan; skor kiriman klien diabaikan |

Kategori: general/cumlaude/diaspora/disability/papua/athlete. Pilihan akomodasi merupakan mode latihan, tidak memverifikasi kelayakan. Status aktif tidak mengandung poin atau pembahasan; result null. Selesai: result berisi total, scores, answered/unanswered, best_answers, partial_tkp, wrong_twk_tiu, meets_reference (null pada athlete), thresholds dan topic_scores. Soal selesai menyertakan bobot dan penjelasan setiap opsi.

404 untuk sesi pengguna lain; 409 saat menjawab sesi selesai atau kedaluwarsa; 422 untuk paket/kategori/opsi/posisi di luar rentang atau rubrik belum diakui. Lock baris pengguna menserialisasi pembuatan, lock sesi menserialisasi jawaban/finalisasi. Kedaluwarsa dikomit sebelum respons 409. Durasi, snapshot soal dan policy tersimpan; waktu mengikuti server. Tidak ada endpoint `/result` terpisah: hasil tersedia melalui GET sesi setelah selesai.
