# Dasar konten CAT · 15 Desember 2026

## Edisi aktif: reasoning-v2

Audit awal meliputi seluruh 21 modul dan 330 butir. Modul v1 hanya 69–108 kata penjelasan; 108 dari 135 jawaban TKP terbaik adalah opsi terpanjang. Soal numerik umumnya satu langkah, TWK banyak hafalan langsung, dan opsi TKP mudah dieliminasi. Mutu itu tidak memadai untuk latihan mendalam.

Revisi v2 memperbarui seluruh butir dalam 110 keluarga yang sama: TWK berupa penerapan kasus dan batas kewenangan; TIU berupa hitungan bertahap, logika bersyarat, jadwal/pemilihan, induksi, serta figural multiatribut termasuk matriks 3×3; TKP memakai kondisi operasional dan alternatif yang lebih berdekatan. Target menengah–lanjut adalah penilaian editorial, bukan hasil kalibrasi. Variasi tiga paket tidak dinyatakan sebagai 330 konstruk independen. Tidak semua soal dimaksudkan sama sulitnya.

Semua 21 materi diperluas menjadi 410–447 kata penjelasan inti dengan tujuh bagian, dua contoh pembahasan per modul, dan cek pemahaman. Empat puluh dua contoh berasal dari bank yang sama, bukan soal tambahan. Naskah lengkap LAN (174 halaman), UUD, UU ASN/Pelayanan Publik, EYD V dan framework AKM (160 halaman) ditautkan di reader serta perpustakaan sumber. Modul LAN adalah bahan Latsar 2019, AKM adalah numerasi umum; keduanya tidak diklaim kisi-kisi atau bank soal asli SKD. Teks aplikasi disusun mandiri, tidak mencetak ulang modul berhak cipta.

Pemeriksa `scripts/verify_content_revision.py` menghasilkan [manifest per butir](content-audit-v2.json). Seluruh butir diperiksa struktur, identitas, opsi, penjelasan dan rujukannya. **99 butir TIU** mempunyai pemeriksaan aritmetika rasional, model logika berhingga, jadwal/pemilihan atau target fitur gambar. Enam soal induksi diperiksa argumennya, bukan dibuktikan secara otomatis. Pemeriksa tidak memvalidasi otomatis seluruh makna bahasa atau keterkaitan semantik teks dengan model. TWK dicocokkan secara internal dengan naskah hukum; peringkat TKP tetap editorial dan belum ditelaah ahli independen.

Panjang opsi diperiksa sebagai petunjuk yang tidak diinginkan: pada v2, jawaban TKP terbaik terpanjang hanya 12/135. Peringkat panjangnya tersebar (terpendek hingga terpanjang: 6/51/42/24/12), bukan aturan pasti untuk memilih kunci. Metrik ini tidak membuktikan tidak ada bias lain. Gambar diberi isian terlihat dan penanda sudut pada persegi agar rotasi benar-benar teramati; renderer memeriksa 15 soal/75 opsi, bukan uji piksel di browser.

Sumber primer dibaca: [UUD satu naskah](https://peraturan.bpk.go.id/Download/92288/UUD45_SatuNaskah.pdf), [UU ASN](https://peraturan.bpk.go.id/Download/326904/UU%20Nomor%2020%20Tahun%202023.pdf), [UU Pelayanan Publik](https://peraturan.bpk.go.id/Download/28077/UU%20Nomor%2025%20Tahun%202009.pdf), [modul lengkap LAN](https://makassar.lan.go.id/wp-content/uploads/2019/08/Wawasan-Kebangsaan-dan-Nilai-Nilai-Bela-Negara_2019.pdf), [EYD kata depan](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/kata-depan/), [EYD kata turunan](https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/kata-turunan/), [framework AKM](https://repositori.kemendikdasmen.go.id/33375/1/FRAMEWORK%20ASESMEN%20KOMPETENSI%20MINIMUM.pdf), [phishing, Ketenagakerjaan-CSIRT](https://csirt.kemnaker.go.id/artikel/mengenal-phishing-dan-cara-menghindarinya). Referensi per butir membedakan dasar konsep dari sumber soal.

Belum ditemukan bukti publik yang membolehkan menamai bank aplikasi ini sebagai soal asli ujian. [Ketentuan simulasi BKN](https://cat.bkn.go.id/simulasi/register/syarat_ketentuan) secara eksplisit menyebut soal simulasi sebagai soal contoh yang tidak digunakan pada ujian sebenarnya. Korpus historis tetap kosong; hasil pencarian tidak dimasukkan sebagai arsip asli tanpa provenance.

Perpustakaan sumber juga menyediakan [Buku Penyuluhan Paragraf, Badan Bahasa, 2014](https://repositori.kemendikdasmen.go.id/6327/1/Buku%20Penyuluhan%20Paragraf.pdf), 114 halaman termasuk bab penalaran induktif/deduktif dan silogisme, serta [OpenStax Contemporary Mathematics, bab tabel kebenaran](https://openstax.org/books/contemporary-mathematics/pages/2-3-constructing-truth-tables), bacaan logika berbahasa Inggris. Keduanya ditautkan sebagai buku konsep, bukan bank soal ujian. Tidak ada soal dari buku tersebut yang disalin atau dianggap arsip asli SKD.

Migrasi v2 mempertahankan snapshot sesi dan menandai versi cek pemahaman. Bagian berikut mencatat acuan aturan yang tetap berlaku dan rancangan distribusi v1; distribusi rincinya bukan klaim frekuensi ujian atau daftar aktif v2.

Acuan primer: [Kepmen PANRB 674/2026](https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf), Lampiran I bagian SKD (halaman 17–18) dan Lampiran II (halaman 24). Pasal konstitusi pada soal TWK diperiksa terhadap [UUD 1945, JDIH DPR](https://jdih.dpr.go.id/index/uu1945). Rujukan cakupan bukan sumber butir atau kunci latihan.

## Yang dapat dipastikan dari acuan

110 soal: TWK 30, TIU 35, TKP 45. Durasi standar 100 menit; 130 menit bagi pelamar disabilitas sensorik netra pada kebutuhan khusus disabilitas. TWK/TIU benar 5, salah/kosong 0. TKP opsi 1–5, kosong 0. Maksimum 150+175+225=550. Umum: TWK≥65, TIU≥80, TKP≥166. Cumlaude/diaspora: total≥311 dan TIU≥85. Disabilitas/Papua: total≥286 dan TIU≥60. Olahragawan membutuhkan kelompok pembanding; aplikasi mengembalikan null untuk pencapaian acuannya.

## Rancangan editorial, bukan frekuensi ujian

Tiga paket memiliki komposisi sama, masing-masing 110 soal. 330 butir berasal dari variasi konteks, premis atau parameter 110 keluarga soal; bukan 330 konstruk independen. Opsi dirotasi deterministik agar posisi bernilai tertinggi bervariasi. Soal figural menggunakan SVG terstruktur untuk serial rotasi/jumlah, analogi rotasi, dan matriks jumlah.

| Bagian | Distribusi per paket |
|---|---|
| TWK 30 | Pancasila 5; UUD 11; integritas 3; bahasa 3; sejarah 2; bela negara, nasionalisme, Bhinneka, NKRI, demokrasi, hak/kewajiban masing-masing 1 |
| TIU 35 | Numerik 20 (aritmetika 2, persentase 2, perbandingan 1, rata-rata 2, kecepatan 1, kerja bersama 1, deret 5, cerita 3, pecahan 1, persamaan 1, kuantitatif 1); verbal/logis 10 (silogisme 5, analitis 3, induktif 2); figural 5 (serial 3, analogi 1, matriks 1) |
| TKP 45 | Pelayanan 8; jejaring 7; sosial budaya 7; TIK 7; profesionalisme 9; antiradikalisme 7 |

Distribusi ini dipilih untuk cakupan latihan fondasi. Pemerintah tidak menerbitkan alokasi rinci subtopik atau distribusi kesulitan dalam acuan tersebut. Tidak ada dasar untuk menyebut proporsi di atas sebagai bobot soal yang pasti keluar.

Rubrik TKP editorial menilai penghormatan hak, keselamatan, kepatuhan, akuntabilitas, inisiatif, koordinasi dan tindak lanjut. Tiap butir memiliki satu opsi pada masing-masing poin 1 sampai 5; peringkat belum ditelaah ahli atau dikalibrasi dengan kunci BKN. Jawaban 1–4 tetap memperoleh poin, bukan salah biner. Perbandingan ambang berlaku pada skor latihan ini dan tidak mengukur peluang kelulusan.

## Batas analisis

Korpus soal historis terverifikasi saat penyusunan: **0**. Tidak ada analisis seluruh soal yang pernah muncul, prediksi probabilitas, estimasi kesulitan empiris, atau validasi psikometrik. Paket awal banyak menguji fakta dasar dan pola sederhana. Variasi satu keluarga tidak dianggap bukti penguasaan lintas kompetensi. Prioritas topik hasil sesi memakai earned/max dan menyebut sampel kecil; bukan prediksi ujian.

Bank tersimpan di backend/resources/content/tryouts.json dan dibangun dari scripts/build_tryouts.py + tkp_options.py. Validator menguji komposisi, keunikan ID/butir/opsi, skor, cakupan dan keberadaan pembahasan. Validator struktural tidak menggantikan tinjauan ahli atas mutu butir atau rubrik.
