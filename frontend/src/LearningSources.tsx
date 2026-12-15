const sources = [
  ['LAN · Wawasan Kebangsaan dan Nilai Bela Negara', 'Modul lengkap 2019 · 174 halaman · bahan Latsar, bukan bank soal SKD. Peraturan lama perlu dibandingkan dengan aturan terbaru.', 'https://makassar.lan.go.id/wp-content/uploads/2019/08/Wawasan-Kebangsaan-dan-Nilai-Nilai-Bela-Negara_2019.pdf'],
  ['MPR · UUD 1945 dalam satu naskah', 'Naskah konstitusi · Pembukaan, lembaga negara, HAM, otonomi, dan perubahan UUD.', 'https://peraturan.bpk.go.id/Download/92288/UUD45_SatuNaskah.pdf'],
  ['UU 20/2023 · Aparatur Sipil Negara', 'Naskah peraturan · Nilai dasar dan perilaku ASN, tugas, serta pengelolaan kinerja.', 'https://peraturan.bpk.go.id/Download/326904/UU%20Nomor%2020%20Tahun%202023.pdf'],
  ['UU 25/2009 · Pelayanan Publik', 'Naskah peraturan · Standar, akses kelompok rentan, hak pengguna dan pengaduan.', 'https://peraturan.bpk.go.id/Download/28077/UU%20Nomor%2025%20Tahun%202009.pdf'],
  ['Badan Bahasa · EYD V', 'Pedoman ejaan resmi · Kata depan, imbuhan, huruf, dan tanda baca.', 'https://ejaan.kemendikdasmen.go.id/eyd/'],
  ['Pusat Asesmen Pendidikan · Framework AKM', 'Dokumen lengkap revisi 2023 · 160 halaman · bacaan numerasi umum dan contoh AKM, bukan soal SKD.', 'https://repositori.kemendikdasmen.go.id/33375/1/FRAMEWORK%20ASESMEN%20KOMPETENSI%20MINIMUM.pdf'],
  ['Badan Bahasa · Buku Penyuluhan Paragraf', 'Buku lengkap 2014 · 114 halaman · gagasan utama, kepaduan, penalaran induktif/deduktif dan silogisme. Untuk ejaan terkini gunakan EYD V.', 'https://repositori.kemendikdasmen.go.id/6327/1/Buku%20Penyuluhan%20Paragraf.pdf'],
  ['OpenStax · Logika dan tabel kebenaran', 'Buku matematika terbuka berbahasa Inggris · bab logika, kuantor dan pemeriksaan argumen. Bacaan konsep, bukan buku atau soal SKD.', 'https://openstax.org/books/contemporary-mathematics/pages/2-3-constructing-truth-tables'],
];

export function LearningSources(){
  return <details className="panel learning-sources"><summary>Bacaan resmi lengkap dari instansi</summary><p className="muted">Buka dokumen sumber untuk belajar lebih jauh. Penjelasan dan latihan di aplikasi disusun mandiri; tautan berikut tidak diklaim sebagai kumpulan soal asli ujian.</p><div className="source-grid">{sources.map(([title,description,url])=><a key={url} href={url} target="_blank" rel="noreferrer"><strong>{title} ↗</strong><span>{description}</span></a>)}</div></details>;
}
