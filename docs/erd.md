# ERD dan integritas data

Pembaruan implementasi 15 Desember 2026: materials, material_reviews, historical_questions sudah tersedia. Pada potongan awal modul ini, klasifikasi subject dan slug topik disimpan langsung pada materials; normalisasi subjects/topics dari rancangan besar belum dilakukan.

```mermaid
erDiagram
    users ||--o{ material_reviews : checks
    materials ||--o{ material_reviews : reviewed
    materials ||--o{ historical_questions : classifies
```

materials: slug unique, subject terisi TWK/TIU/TKP dari katalog, body JSON dalam text (tidak diserialisasi otomatis). material_reviews: FK user/material, unik pasangan; menyimpan cek terbaru, bukan mastery. historical_questions: FK material, fingerprint SHA-256 unik untuk teks ternormalisasi+tahun, URL/judul/lokasi bukti, jenis sumber dan verifikasi admin. Data ilustrasi/soal contoh tidak dimasukkan ke tabel historis.

Identitas/profil diimplementasikan pada fase 1. Entitas belajar, referensi, dan intelligence merupakan rancangan fase berikutnya, bukan tabel yang diklaim sudah berfungsi.

```mermaid
erDiagram
    roles ||--o{ users : role
    users ||--o| participant_profiles : owns
    users ||--o{ mentor_participants : mentor
    users ||--o{ mentor_participants : participant
    institutions ||--o{ formations : offers
    formations ||--o{ participant_profiles : targets
    exam_periods ||--o{ formations : period
    official_references ||--o{ exam_periods : verifies
    subjects ||--o{ topics : contains
    topics ||--o{ materials : explains
    topics ||--o{ questions : classifies
    question_sources ||--o{ questions : documents
    questions ||--|{ question_options : offers
    questions ||--o{ question_tags : tagged
    users ||--o{ practice_sessions : attempts
    exam_periods ||--o{ practice_sessions : configures
    practice_sessions ||--|{ session_questions : snapshots
    session_questions ||--o| participant_answers : answered
    practice_sessions ||--o| exam_results : finalizes
    users ||--o{ learning_plans : follows
    learning_plans ||--o{ daily_learning_tasks : assigns
    users ||--o{ learning_progress : completes
    topics ||--o{ learning_progress : tracks
    users ||--o{ topic_performance : demonstrates
    topics ||--o{ topic_performance : measures
    users ||--o{ bookmarks : saves
    questions ||--o{ bookmarks : saved
    users ||--o| study_streaks : maintains
    users ||--o{ notifications : receives
    users ||--o{ ai_analyses : evaluated
    topics ||--o{ historical_question_statistics : aggregates
    users ||--o{ audit_logs : acts
```

## Fase 1

roles: id PK, name unique (super_admin, mentor, participant), timestamps.
users: id PK, role_id FK restrict delete, name, email unique lowercase, password (tidak serializable), email_verified_at nullable, remember_token private, timestamps.
participant_profiles: id PK, user_id FK unique cascade delete, education, major, target_institution, target_formation, exam_type, target_score, daily_study_minutes, exam_date nullable, initial_twk/tiu/tkp nullable, onboarding_completed_at, timestamps.
audit_logs: id PK, user_id FK nullable null on delete, action, target_type, target_id nullable, timestamps. Tidak menyimpan request body.
sessions/cache/jobs: tabel native framework.

Nama instansi/formasi pada onboarding awal disimpan sebagai pilihan pribadi (teks), bukan katalog resmi. Ketika katalog terverifikasi tersedia, tambahkan FK nullable dan pertahankan teks untuk rekonsiliasi.

## Invarian tahap lanjutan

Implementasi CAT tahap ini memakai tabel berikut, menggantikan normalisasi session_questions/exam_results yang masih rancangan lanjutan di diagram besar:

- tryout_questions: id, package_index index, subject, body JSON teks privat, timestamps; 330 butir editorial.
- practice_sessions: id, user_id FK cascade index, package_index, status, duration_minutes, started_at, deadline_at, finished_at nullable, snapshot/policy/result JSON teks privat, timestamps. Indeks (user_id,status). Hasil final disimpan pada baris sesi.
- practice_answers: id, practice_session_id FK cascade, position, selected_option nullable, flagged, timestamps. Unique (practice_session_id,position).

Snapshot melindungi penilaian sesi yang sudah dimulai dari perubahan bank. Mutasi dibatasi lock dan transaksi aplikasi; satu sesi aktif dijaga dengan lock baris pengguna. Tabel materi, cek pemahaman dan historical_questions tetap terpisah dari bank editorial CAT.

- Unik mentor_participants(mentor_id, participant_id), bookmarks(user_id, question_id), participant_answers(session_question_id), daily_learning_tasks(user_id, date, activity_key).
- question fingerprint unik, soft delete untuk materi/soal yang sudah dipakai; session_questions menyimpan snapshot tak berubah.
- exam_results practice_session_id unik; skor disimpan bersama versi konfigurasi periode.
- topic_performance menyimpan earned/max_points, attempts dan last_practiced_at; TKP tidak disamakan dengan benar/salah biner.
- historical_question_statistics menyimpan sample_count, eligible_count, period, provenance. Soal contoh dan AI dikecualikan dari statistik historis resmi.
- Semua FK berindeks; daftar terurut created_at,id; agregat dapat dihitung ulang dari jawaban dan event tersimpan.
