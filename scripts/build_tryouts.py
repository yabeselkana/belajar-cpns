"""Build original editorial practice variants; never represents recalled BKN items."""
import json
from pathlib import Path
from tkp_options import OPTIONS

ROOT = Path(__file__).resolve().parents[1]
bank = []

def add(pack, subject, topic, family, prompt, choices, explanation, figure=None):
    options = [{'text': text, 'points': points, 'explanation': reason} for text, points, reason in choices]
    shift = (pack + family) % 5
    options = options[shift:] + options[:shift]
    q = dict(id=f'{subject}-{family+1:02}-{pack+1}', package_index=pack, subject=subject, topic=topic,
             family=f'{subject}-{family+1:02}', prompt=prompt, options=options, explanation=explanation,
             origin='original_training', difficulty='Belum dikalibrasi secara empiris')
    q['reference_url'] = 'https://jdih.dpr.go.id/index/uu1945' if topic=='UUD 1945' else 'https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf'
    q['reference_note'] = 'Rujukan cakupan kompetensi/ketentuan; bukan sumber butir atau kunci soal ini.'
    if figure: q['figure'] = figure
    bank.append(q)

# Each row gives a concept, three independent stems, the supported answer, and four distractors.
twk = [
('Pancasila', ['Rapat warga menghormati waktu ibadah setiap agama. Nilai utama yang diterapkan?', 'Petugas memberi pelayanan tanpa mempersoalkan keyakinan pemohon. Nilai yang paling langsung terkait?', 'Sekolah memberi ruang ibadah setara bagi berbagai agama. Landasan nilai utamanya?'], 'Ketuhanan yang menghormati kebebasan beragama', ['Menyeragamkan keyakinan seluruh warga','Mengutamakan agama mayoritas dalam pelayanan','Membatasi ibadah kelompok kecil','Menjadikan agama syarat memperoleh hak sipil']),
('Pancasila', ['Korban bencana dibantu tanpa membedakan asal suku. Sila yang paling langsung tercermin?', 'Petugas memperlakukan tahanan secara manusiawi. Sila yang paling langsung menjadi dasar?', 'Layanan kesehatan menghormati martabat pasien miskin. Sila yang paling langsung relevan?'], 'Kemanusiaan yang adil dan beradab', ['Persaingan bebas tanpa batas','Keseragaman kebudayaan','Kekuasaan berdasarkan keturunan','Pengutamaan kepentingan pribadi']),
('Pancasila', ['Tim lintas daerah menolak provokasi yang memecah masyarakat. Nilai utamanya?', 'Warga mengutamakan kepentingan bangsa di atas konflik kelompok. Nilai utamanya?', 'Pemuda dari berbagai suku bekerja bersama menjaga kerukunan. Nilai utamanya?'], 'Persatuan Indonesia', ['Dominasi satu suku','Pemisahan wilayah berdasarkan bahasa','Ketaatan kepada tokoh tanpa kritik','Pengutamaan kelompok sendiri']),
('Pancasila', ['Rapat desa mendengar alasan tiap peserta sebelum mufakat. Nilai utamanya?', 'Keputusan anggaran dibahas terbuka melalui perwakilan warga. Nilai utamanya?', 'Ketua rapat tidak memaksakan pendapat dan mencari kesepakatan. Nilai utamanya?'], 'Kerakyatan melalui permusyawaratan dan perwakilan', ['Kehendak pemimpin selalu benar','Musyawarah hanya formalitas','Hak bicara bergantung kekayaan','Keputusan tidak memerlukan pertanggungjawaban']),
('Pancasila', ['Anggaran diprioritaskan bagi wilayah dengan akses air paling tertinggal. Nilai utamanya?', 'Program bantuan memakai kriteria kebutuhan yang transparan. Nilai utamanya?', 'Akses fasilitas umum diperluas bagi warga rentan. Nilai utamanya?'], 'Keadilan sosial bagi seluruh rakyat Indonesia', ['Semua orang wajib menerima jumlah bantuan sama tanpa melihat kebutuhan','Hak layanan hanya bagi pembayar terbesar','Bantuan ditentukan kedekatan politik','Kepentingan kelompok selalu diutamakan']),
('UUD 1945', ['Menurut Pasal 1 ayat (1), bentuk negara Indonesia adalah?', 'Pernyataan konstitusional tentang bentuk negara yang benar adalah?', 'Pasal 1 ayat (1) UUD 1945 menetapkan Indonesia sebagai?'], 'Negara kesatuan yang berbentuk republik', ['Negara federal berbentuk monarki','Konfederasi kerajaan','Negara serikat berbentuk republik','Negara kesatuan berbentuk monarki']),
('UUD 1945', ['Menurut Pasal 1 ayat (2), kedaulatan berada di tangan rakyat dan dilaksanakan menurut?', 'Pelaksanaan kedaulatan rakyat dibatasi oleh ketentuan apa?', 'Acuan konstitusional pelaksanaan kedaulatan rakyat adalah?'], 'Undang-Undang Dasar', ['Kehendak pribadi presiden','Keputusan partai terbesar semata','Kebiasaan tanpa batas hukum','Perintah satu kelompok masyarakat']),
('UUD 1945', ['Pasal 1 ayat (3) menyatakan Indonesia adalah?', 'Prinsip yang menolak tindakan pemerintah semata atas kehendak pribadi ditegaskan Pasal 1 ayat (3) sebagai?', 'Penegakan hukum terhadap pejabat maupun warga mencerminkan ketentuan Indonesia sebagai?'], 'Negara hukum', ['Negara kekuasaan absolut','Negara tanpa pembatasan pemerintah','Negara dengan kekebalan pejabat mutlak','Negara dengan hukum hanya bagi warga']),
('UUD 1945', ['Lembaga yang berwenang mengubah dan menetapkan UUD adalah?', 'Kewenangan mengubah UUD menurut Pasal 3 berada pada?', 'Usul perubahan konstitusi diputus melalui lembaga yang berwenang, yaitu?'], 'Majelis Permusyawaratan Rakyat', ['Mahkamah Agung','Badan Pemeriksa Keuangan','Komisi Yudisial','Dewan Perwakilan Daerah sendiri']),
('UUD 1945', ['Pemegang kekuasaan pemerintahan menurut UUD adalah?', 'Pasal 4 ayat (1) memberikan kekuasaan pemerintahan kepada?', 'Dalam sistem presidensial Indonesia, pemegang kekuasaan pemerintahan adalah?'], 'Presiden Republik Indonesia', ['Ketua Mahkamah Agung','Ketua Badan Pemeriksa Keuangan','Ketua Komisi Yudisial','Ketua Mahkamah Konstitusi']),
('UUD 1945', ['Masa jabatan presiden dan wakil presiden untuk satu periode adalah?', 'Satu periode jabatan presiden menurut Pasal 7 berlangsung?', 'Berapa lama masa jabatan presiden sebelum kemungkinan dipilih kembali sesuai batas UUD?'], 'Lima tahun', ['Tiga tahun','Empat tahun','Enam tahun','Tujuh tahun']),
('UUD 1945', ['Menurut Pasal 7, jabatan presiden dapat dipilih kembali dalam jabatan yang sama untuk?', 'Batas kesempatan dipilih kembali setelah satu periode presiden adalah?', 'Setelah menjabat satu periode, batas tambahan periode dalam jabatan presiden yang sama adalah?'], 'Satu kali masa jabatan', ['Tanpa batas','Tiga kali masa jabatan','Empat kali masa jabatan','Selalu otomatis menjabat seumur hidup']),
('UUD 1945', ['Siapa memegang kekuasaan membentuk undang-undang menurut Pasal 20 ayat (1)?', 'Kekuasaan pembentukan UU secara konstitusional dipegang oleh?', 'Pasal 20 ayat (1) menempatkan kekuasaan membentuk UU pada?'], 'Dewan Perwakilan Rakyat', ['Badan Pemeriksa Keuangan','Mahkamah Agung','Komisi Yudisial','Pemerintah daerah sendiri']),
('UUD 1945', ['Lembaga yang menguji UU terhadap UUD adalah?', 'Warga mempersoalkan konstitusionalitas suatu UU. Pengujian terhadap UUD diajukan ke?', 'Pengujian undang-undang terhadap Undang-Undang Dasar merupakan kewenangan?'], 'Mahkamah Konstitusi', ['Mahkamah Agung','Badan Pemeriksa Keuangan','Dewan Perwakilan Daerah','Komisi Pemilihan Umum']),
('UUD 1945', ['Lembaga yang menguji peraturan di bawah UU terhadap UU adalah?', 'Pengujian peraturan pemerintah terhadap undang-undang termasuk kewenangan?', 'Keberatan atas peraturan di bawah undang-undang karena bertentangan dengan UU diuji oleh?'], 'Mahkamah Agung', ['Mahkamah Konstitusi','Majelis Permusyawaratan Rakyat','Badan Pemeriksa Keuangan','Komisi Yudisial']),
('UUD 1945', ['Menurut Pasal 23E, pemeriksaan pengelolaan dan tanggung jawab keuangan negara dilakukan oleh?', 'Lembaga pemeriksa keuangan negara yang bebas dan mandiri adalah?', 'Audit konstitusional pengelolaan keuangan negara menjadi tugas?'], 'Badan Pemeriksa Keuangan', ['Komisi Pemilihan Umum','Mahkamah Konstitusi','Dewan Pertimbangan Presiden','Komisi Yudisial']),
('Bela negara', ['Warga memperkuat ketahanan melalui kesiapsiagaan bencana. Makna bela negara yang tepat?', 'Tenaga kesehatan menjaga layanan saat krisis. Makna bela negara yang tepat?', 'Guru menanamkan toleransi dan literasi kewargaan. Makna bela negara yang tepat?'], 'Bela negara dapat diwujudkan sesuai profesi dan tanggung jawab warga', ['Bela negara hanya kegiatan bersenjata','Bela negara membenarkan kekerasan pada pengkritik','Bela negara hanya kewajiban aparat','Bela negara membolehkan pelanggaran hukum']),
('Integritas', ['Vendor menawarkan hadiah agar dokumennya didahulukan. Sikap berintegritas?', 'Pemohon menawarkan imbalan di luar tarif resmi. Sikap berintegritas?', 'Rekan meminta perlakuan khusus karena kedekatan keluarga. Sikap berintegritas?'], 'Menolak perlakuan istimewa dan mengikuti prosedur transparan', ['Menerima selama tidak diketahui','Membantu karena hubungan pribadi','Menunda aturan sampai ada protes','Menerima lalu membagi dengan tim']),
('Integritas', ['Petugas menemukan kesalahan data yang dibuat sendiri. Sikap yang tepat?', 'Laporan pribadi memuat angka yang keliru. Sikap yang tepat?', 'Pegawai menyadari ada berkas salah kirim akibat kelalaiannya. Sikap yang tepat?'], 'Mengakui, melaporkan, dan memperbaiki kesalahan melalui mekanisme yang berlaku', ['Menyalahkan rekan','Menyembunyikan sampai pemeriksaan','Mengubah bukti tanpa jejak','Membiarkan agar target tampak tercapai']),
('Nasionalisme', ['Tim berbeda suku berselisih soal pembagian tugas. Sikap nasionalis?', 'Kegiatan bersama terganggu stereotip daerah. Sikap nasionalis?', 'Kelompok warga menolak relawan karena asal wilayah. Sikap nasionalis?'], 'Menilai kontribusi secara adil dan membangun kerja sama lintas identitas', ['Mengutamakan suku sendiri','Membalas dengan stereotip','Melarang seluruh identitas budaya','Mengabaikan hak kelompok minoritas']),
('Bhinneka Tunggal Ika', ['Makna Bhinneka Tunggal Ika dalam masyarakat majemuk adalah?', 'Semboyan Bhinneka Tunggal Ika menegaskan hubungan keragaman dan persatuan berupa?', 'Kebijakan yang menghormati keberagaman sambil menjaga persatuan sesuai makna?'], 'Berbeda-beda tetapi tetap satu', ['Perbedaan harus dihapus seluruhnya','Hanya satu budaya yang sah','Setiap kelompok menjadi negara sendiri','Persatuan mensyaratkan satu agama']),
('NKRI', ['Pelayanan antarwilayah timpang dan memicu ketidakpercayaan. Respons yang mendukung NKRI?', 'Daerah terpencil sulit mengakses layanan dasar. Respons yang memperkuat persatuan?', 'Keluhan kesenjangan wilayah semakin besar. Langkah yang mendukung integrasi?'], 'Memperbaiki pemerataan layanan dan dialog dalam kerangka konstitusi', ['Mengabaikan semua keluhan','Menutup akses informasi daerah','Mengutamakan wilayah asal pejabat','Menyamakan kritik dengan ancaman secara otomatis']),
('Bahasa Indonesia', ['Kalimat efektif untuk pengumuman adalah?', 'Pilih kalimat yang paling hemat dan jelas untuk pemberitahuan.', 'Pilih pernyataan yang menghindari subjek ganda dan pemborosan kata.'], 'Peserta wajib membawa kartu ujian.', ['Para peserta-peserta wajib membawa kartu ujian.','Bagi peserta diwajibkan untuk membawa kartu ujian.','Peserta wajib harus membawa kartu ujian.','Peserta membawa kartu ujian adalah merupakan kewajiban.']),
('Bahasa Indonesia', ['Penulisan kata depan dan imbuhan yang benar adalah?', 'Pilih penulisan di yang tepat.', 'Kalimat dengan pemisahan kata depan dan awalan yang benar adalah?'], 'Berkas diperiksa di kantor.', ['Berkas di periksa dikantor.','Berkas diperiksa dikantor.','Berkas di periksa di kantor.','Berkas diPeriksa diKantor.']),
('Bahasa Indonesia', ['Paragraf: Layanan daring mengurangi antrean. Namun, warga tanpa internet tetap membutuhkan loket. Gagasan utamanya?', 'Paragraf: Digitalisasi mempercepat proses. Meski demikian, loket bantuan diperlukan bagi warga yang belum terhubung. Gagasan utamanya?', 'Paragraf: Aplikasi memudahkan warga. Akses pendampingan tetap diperlukan untuk warga tanpa perangkat. Gagasan utamanya?'], 'Digitalisasi perlu disertai akses bantuan bagi warga yang belum terlayani', ['Semua loket harus ditutup','Seluruh warga memiliki internet','Layanan daring selalu gagal','Pendampingan tidak memengaruhi akses']),
('Demokrasi', ['Warga mengkritik kebijakan secara damai dan berbasis data. Respons demokratis?', 'Forum publik menyampaikan keberatan pada program pemerintah. Respons demokratis?', 'Kelompok masyarakat mengajukan alternatif anggaran. Respons demokratis?'], 'Mendengar masukan dan menanggapinya melalui mekanisme yang sah', ['Membungkam semua kritik','Menganggap kritik selalu makar','Melarang perbedaan pendapat','Mengistimewakan pendapat pendukung saja']),
('Hak dan kewajiban', ['Hak memperoleh layanan diikuti kewajiban apa?', 'Saat memakai fasilitas publik, kewajiban warga yang tepat adalah?', 'Kebebasan menyampaikan pendapat harus dijalankan dengan?'], 'Menghormati hak orang lain dan ketentuan hukum', ['Mengabaikan kepentingan pengguna lain','Memaksakan kehendak dengan ancaman','Menuntut kekebalan dari aturan','Menghapus hak kelompok berbeda']),
('Sejarah kebangsaan', ['Makna strategis Sumpah Pemuda 1928 bagi perjuangan bangsa adalah?', 'Penyatuan tekad pemuda pada 1928 memperkuat?', 'Gagasan satu tanah air, bangsa, dan bahasa persatuan menguatkan?'], 'Identitas dan persatuan kebangsaan melampaui kedaerahan', ['Pembentukan negara federal pada 1928','Penghapusan seluruh bahasa daerah','Kemerdekaan yang resmi diproklamasikan pada 1928','Pembatasan perjuangan pada satu suku']),
('Sejarah kebangsaan', ['Proklamasi Kemerdekaan Indonesia dibacakan pada tanggal?', 'Tanggal pernyataan Proklamasi Kemerdekaan Indonesia adalah?', 'Peristiwa Proklamasi Kemerdekaan Indonesia diperingati setiap?'], '17 Agustus 1945', ['1 Juni 1945','18 Agustus 1945','28 Oktober 1928','20 Mei 1908']),
('Integritas', ['Panitia memiliki saudara sebagai peserta tender. Langkah menjaga objektivitas?', 'Penilai mengetahui calon yang dinilai merupakan keluarganya. Langkah yang tepat?', 'Pejabat pengadaan mempunyai hubungan bisnis dengan penyedia. Langkah yang tepat?'], 'Mengungkap konflik kepentingan dan mengikuti mekanisme penanganannya', ['Menyembunyikan hubungan','Menaikkan nilai kerabat','Menganggap objektif tanpa pengungkapan','Membiarkan kerabat mengakses dokumen rahasia']),
]

for p in range(3):
    for i, (topic, prompts, correct, wrong) in enumerate(twk):
        add(p,'TWK',topic,i,prompts[p],[(correct,5,'Sesuai prinsip atau ketentuan yang ditanyakan.')]+[(x,0,'Tidak sesuai prinsip atau ketentuan dalam pertanyaan.') for x in wrong],f'Jawaban yang tepat: {correct}. Baca konteks pertanyaan; contoh sikap tidak berarti semua sila lain tidak berkaitan.')

def numeric(p, i, topic, prompt, answer, distractors, explanation):
    assert len(set([str(answer)]+list(map(str,distractors))))==5
    add(p,'TIU',topic,i,prompt,[(str(answer),5,explanation)]+[(str(x),0,'Nilai ini tidak memenuhi hubungan atau perhitungan pada soal.') for x in distractors],explanation)

for p in range(3):
    a=3+p
    numeric(p,0,'Aritmetika',f'Hitung {24+a} × 5 − {a} × 5.',120,[115,125,130,110],f'Gunakan sifat distributif: ({24+a}−{a})×5 = 24×5 = 120.')
    numeric(p,1,'Persentase',f'Harga barang Rp{(p+2)*100000:,} didiskon 15%. Berapa harga akhirnya (rupiah)?',int((p+2)*85000),[(p+2)*80000,(p+2)*90000,(p+2)*95000,(p+2)*75000],'Harga akhir = 85% × harga awal.')
    numeric(p,2,'Perbandingan',f'Perbandingan buku A:B = 3:5. Jumlahnya {80+8*p}. Banyak buku A?',30+3*p,[50+5*p,24+3*p,40+4*p,32+3*p],'Bagian A = 3/(3+5) × total.')
    numeric(p,3,'Rata-rata',f'Rata-rata 4 nilai adalah {70+2*p}. Nilai kelima {90+2*p}. Rata-rata baru?',74+2*p,[72+2*p,75+2*p,76+2*p,80+2*p],'Jumlah empat nilai ditambah nilai kelima, kemudian dibagi 5.')
    numeric(p,4,'Kecepatan',f'Kendaraan menempuh {120+30*p} km dalam 2,5 jam. Kecepatan rata-ratanya (km/jam)?',48+12*p,[40+12*p,50+12*p,60+12*p,45+12*p],'Kecepatan = jarak / waktu.')
    numeric(p,5,'Pekerjaan bersama',f'A menyelesaikan pekerjaan dalam {6*(p+1)} hari, B dalam {12*(p+1)} hari. Jika bersama, berapa hari?',4*(p+1),[3*(p+1),5*(p+1),6*(p+1),9*(p+1)],'Laju bersama = 1/A + 1/B; waktu = kebalikannya.')
    numeric(p,6,'Deret angka',f'Tentukan angka berikutnya: {a}, {a+4}, {a+8}, {a+12}, …',a+16,[a+14,a+15,a+18,a+20],'Selisih antarsuku tetap +4.')
    numeric(p,7,'Deret angka',f'Tentukan angka berikutnya: {a}, {a*2}, {a*4}, {a*8}, …',a*16,[a*10,a*12,a*14,a*18],f'Setiap suku dikalikan 2, sehingga suku berikutnya adalah {a*8} × 2 = {a*16}.')
    numeric(p,8,'Deret angka',f'Tentukan angka berikutnya: {a}, {a+2}, {a+6}, {a+12}, …',a+20,[a+16,a+18,a+22,a+24],f'Selisihnya berturut-turut +2,+4,+6,+8. Suku berikutnya {a+12}+8 = {a+20}.')
    numeric(p,9,'Deret angka',f'Tentukan angka berikutnya: {a}, {a+10}, {a+1}, {a+11}, {a+2}, …',a+12,[a+3,a+10,a+13,a+14],'Dua deret berselang-seling, masing-masing bertambah 1.')
    numeric(p,10,'Soal cerita',f'Enam pekerja menuntaskan proyek dalam {12+6*p} hari. Dengan laju sama, 9 pekerja memerlukan berapa hari?',8+4*p,[6+4*p,9+4*p,12+4*p,18+4*p],'Total beban = pekerja×hari; waktu baru = 6×hari/9.')
    numeric(p,11,'Soal cerita',f'Tiga tiket dewasa Rp{30000+3000*p} per tiket dan dua tiket anak Rp{15000+2000*p} per tiket. Total biaya?',120000+13000*p,[105000+13000*p,110000+13000*p,125000+13000*p,135000+13000*p],'Jumlahkan 3×harga dewasa dan 2×harga anak.')
    numeric(p,12,'Pecahan',f'Hitung 3/4 + {p+1}/8 dalam satuan per delapan. Pembilang hasilnya?',7+p,[5+p,6+p,8+p,9+p],'3/4 = 6/8, lalu jumlahkan pembilang.')
    numeric(p,13,'Persamaan',f'Jika 3x + {6+p} = {27+4*p}, nilai x?',7+p,[5+p,6+p,8+p,9+p],'Kurangi kedua ruas dengan konstanta, lalu bagi 3.')
    numeric(p,14,'Perbandingan kuantitatif',f'P = 25% dari {160+40*p}; Q = {39+10*p}. Berapa P − Q?',1,[-1,0,2,5],f'P = {160+40*p}/4 = {40+10*p}; P−Q = {40+10*p}−{39+10*p} = 1.')
    numeric(p,15,'Soal cerita',f'Umur kakak dua kali umur adik. Selisih umur {8+p} tahun. Berapa umur kakak?',16+2*p,[8+p,12+2*p,18+2*p,24+2*p],'Misalkan adik x, kakak 2x; selisih x sehingga kakak 2×selisih.')
    numeric(p,16,'Aritmetika',f'Luas persegi panjang {12+p} cm × 5 cm berapa cm²?',60+5*p,[50+5*p,55+5*p,65+5*p,70+5*p],f'Luas persegi panjang = panjang × lebar = {12+p} × 5 = {60+5*p} cm².')
    numeric(p,17,'Persentase',f'Jumlah awal {200+100*p} naik 20% lalu turun 20%. Jumlah akhir?',192+96*p,[200+100*p,180+90*p,196+98*p,204+102*p],'Faktor berturut-turut 1,2×0,8=0,96; bukan kembali ke nilai awal.')
    numeric(p,18,'Rata-rata',f'Lima bilangan rata-ratanya {20+p}. Satu bilangan {12+p} dikeluarkan. Rata-rata sisanya?',22+p,[18+p,20+p,21+p,24+p],'Rata-rata baru = (5×rata-rata awal − bilangan keluar)/4.')
    numeric(p,19,'Deret angka',f'Tentukan angka berikutnya: {1+p}, {4+p}, {9+p}, {16+p}, …',25+p,[20+p,24+p,26+p,36+p],'Pola kuadrat 1²,2²,3²,4²,5² dengan tambahan tetap.')
    # Verbal and analytical families use different objects while retaining the same logic.
    objects=[('arsip','dokumen','rahasia'),('mawar','bunga','merah'),('elang','burung','terlatih')][p]
    x,y,z=objects
    verbal=[
      ('Silogisme',f'Semua {x} termasuk {y}. Semua {y} berlabel {z}. Kesimpulan pasti?',f'Semua {x} berlabel {z}.',[f'Semua {z} termasuk {x}.',f'Tidak ada {x} berlabel {z}.',f'Sebagian {x} bukan {y}.',f'Semua {y} termasuk {x}.'],'Hubungan universal berantai: A⊆B dan B⊆C menghasilkan A⊆C.'),
      ('Silogisme',f'Semua {x} termasuk {y}. Sebagian {y} berlabel {z}. Kesimpulan tentang apakah ada {x} berlabel {z}?','Tidak dapat ditentukan dari premis.',[f'Pasti semua {x} berlabel {z}.',f'Pasti sebagian {x} berlabel {z}.',f'Pasti tidak ada {x} berlabel {z}.',f'Semua {z} adalah {x}.'],'Sebagian B yang C belum tentu beririsan dengan A.'),
      ('Silogisme',f'Jika petugas {p+1} hadir, loket dibuka. Loket tidak dibuka. Kesimpulan?',f'Petugas {p+1} tidak hadir.',['Petugas pasti hadir.','Loket tetap dibuka.','Semua petugas tidak bekerja.','Tidak ada kesimpulan tentang petugas tersebut.'],'Modus tollens: jika P maka Q; tidak Q, maka tidak P.'),
      ('Silogisme',f'Jika lampu {p+1} menyala, mesin aktif. Mesin aktif. Kesimpulan tentang lampu?','Belum dapat dipastikan menyala atau tidak.',['Pasti menyala.','Pasti padam.','Mesin pasti rusak.','Semua lampu menyala.'],'Menegaskan akibat tidak membuktikan sebab; mesin bisa aktif melalui sebab lain.'),
      ('Penalaran analitis',f'Dalam antrean loket {p+1}, A sebelum B, B sebelum C. D setelah C. Urutan pasti?','A, B, C, D',['B, A, C, D','A, C, B, D','D, A, B, C','A, B, D, C'],'Rangkaian syarat memberi A<B<C<D.'),
      ('Penalaran analitis',f'Jadwal ruang {p+1}: R sebelum S; T setelah S; U sebelum R. Siapa paling awal?','U',['R','S','T','Tidak dapat ditentukan'],'U<R<S<T, sehingga U paling awal.'),
      ('Penalaran induktif',f'Dalam {4+p} pengamatan, loket lebih sepi setelah makan siang. Kesimpulan paling hati-hati?','Ada kecenderungan pada pengamatan tersebut; perlu data tambahan.',['Loket selalu sepi selamanya.','Semua kantor mengikuti pola yang sama.','Waktu menyebabkan antrean hilang secara pasti.','Pengamatan membuktikan tidak ada pengecualian.'],'Pola sampel mendukung dugaan, bukan kepastian universal atau sebab-akibat.'),
      ('Penalaran induktif',f'Tiga kelompok kerja pada cabang {p+1} yang memakai daftar periksa mencatat lebih sedikit kesalahan. Kesimpulan yang paling didukung?','Daftar periksa layak diuji lebih lanjut dengan memperhatikan faktor lain.',['Daftar periksa pasti menghapus semua kesalahan.','Semua perbedaan pasti disebabkan daftar periksa.','Daftar periksa tidak pernah bermanfaat.','Data tiga kelompok mewakili semua instansi.'],'Temuan terbatas tidak membuktikan kausalitas atau generalisasi ke semua instansi.'),
      ('Penalaran analitis',f'Dari anggota tim {p+1}, tepat satu dari A atau B dipilih. Jika A dipilih, C tidak dipilih. C ternyata dipilih. Siapa pasti dipilih?','B',['A','A dan B','Tidak ada','A dan C'],'C terpilih meniadakan A; tepat satu A/B mengharuskan B.'),
      ('Silogisme',f'Tidak ada berkas kategori {p+1} yang kedaluwarsa. Sebagian berkas merah termasuk kategori itu. Kesimpulan?','Sebagian berkas merah tidak kedaluwarsa.',['Semua berkas merah kedaluwarsa.','Semua berkas merah termasuk kategori itu.','Tidak ada berkas merah sama sekali.','Semua berkas tidak kedaluwarsa.'],'Sebagian berkas merah dalam kelompok yang seluruhnya tidak kedaluwarsa.'),
    ]
    for k,(topic,prompt,right,wrong,why) in enumerate(verbal,20):
        if topic=='Silogisme': prompt='Anggap premis berikut benar. '+prompt
        add(p,'TIU',topic,k,prompt,[(right,5,why)]+[(w,0,'Kesimpulan ini tidak mengikuti premis yang tersedia.') for w in wrong],why)
    # Figures are structured SVG instructions, not HTML; options also contain actual figures.
    for j in range(5):
        i=30+j
        base=(p+j)%4
        if j in (0,1):
            step=1 if j==0 else 2
            cells=[dict(symbol='arrow',rotation=((base+step*k)%4)*90,count=1) for k in range(3)]+[None]
            target=((base+3*step)%4)*90
            why=f'Setiap langkah memutar satu panah {step*90}° searah jarum jam.'
            vals=[target,(target+90)%360,(target+180)%360,(target+270)%360,target]
            opts=[]
            for k,v in enumerate(vals):
                opts.append(dict(text='Panah' if k<4 else 'Dua panah',points=5 if k==0 else 0,explanation=why if k==0 else 'Arah atau jumlah tidak meneruskan pola.',figure=dict(symbol='arrow',rotation=v,count=1 if k<4 else 2)))
            prompt=f'Perhatikan urutan gambar pada baris {p+1}. Pilih gambar pengganti tanda tanya.'
            kind='sequence'
        elif j==2:
            cells=[dict(symbol='circle',rotation=0,count=k+p+1) for k in range(3)]+[None]
            opts=[dict(text=f'{n} lingkaran',points=5 if n==p+4 else 0,explanation='Jumlah bertambah satu pada setiap langkah.' if n==p+4 else 'Jumlah tidak melanjutkan pola.',figure=dict(symbol='circle',rotation=0,count=n)) for n in [p+4,p+1,p+2,p+3,p+5]]
            prompt='Pilih gambar yang melanjutkan urutan jumlah bentuk.'; why='Banyak lingkaran bertambah satu setiap langkah.'; kind='sequence'
        elif j==3:
            cells=[dict(symbol='arrow',rotation=base*90,count=1),dict(symbol='arrow',rotation=((base+1)%4)*90,count=1),dict(symbol='arrow',rotation=((base+2)%4)*90,count=1),None]
            target=((base+3)%4)*90
            opts=[dict(text='Panah' if k<4 else 'Dua panah',points=5 if k==0 else 0,explanation='Hubungan pasangan adalah rotasi 90°.' if k==0 else 'Tidak sama dengan transformasi pasangan pertama.',figure=dict(symbol='arrow',rotation=(target+k*90)%360,count=1 if k<4 else 2)) for k in range(5)]
            prompt='Analogi gambar A:B = C:?. Terapkan perubahan pasangan pertama pada gambar ketiga.'; why='Pasangan A ke B berotasi 90° searah jarum jam, sehingga C juga demikian.'; kind='sequence'
        else:
            cells=[dict(symbol='square',rotation=0,count=n+p) for n in [1,2,3]]+[None]
            opts=[dict(text=f'{n} persegi',points=5 if n==p+4 else 0,explanation='Kenaikan mendatar +1 dan menurun +2.' if n==p+4 else 'Tidak memenuhi kedua hubungan matriks.',figure=dict(symbol='square',rotation=0,count=n)) for n in [p+4,p+1,p+2,p+3,p+5]]
            prompt='Matriks 2×2: jumlah bentuk bertambah 1 ke kanan dan 2 ke bawah. Pilih sel kanan bawah.'; why='Sel kanan bawah = sel kiri bawah +1 = sel kanan atas +2.'; kind='matrix'
        shift=(p+i)%5; opts=opts[shift:]+opts[:shift]
        bank.append(dict(id=f'TIU-{i+1:02}-{p+1}',package_index=p,subject='TIU',topic=['Figural serial','Figural serial','Figural serial','Figural analogi','Figural matriks'][j],family=f'TIU-{i+1:02}',prompt=prompt,options=opts,explanation=why,origin='original_training',difficulty='Belum dikalibrasi secara empiris',figure=dict(kind=kind,cells=cells)))

# Scenario families: domain-specific actions distinguish effectiveness, compliance, initiative and accountability.
scenarios = {
'Pelayanan publik': [
('pemohon lansia kesulitan mengisi formulir','pemohon disabilitas kesulitan mengakses loket','pemohon tidak dapat membaca petunjuk layanan'),
('antrean menumpuk karena sistem lambat','loket kekurangan petugas saat jam sibuk','warga menunggu karena berkas verifikasi tertunda'),
('warga marah karena informasi persyaratan berbeda','pemohon mengeluh jadwal berubah tanpa pemberitahuan','warga kecewa akibat instruksi petugas saling bertentangan'),
('permohonan ditolak tanpa penjelasan','warga belum memahami alasan berkas dikembalikan','pemohon meminta jalur keberatan yang tersedia'),
('calo menawarkan jalan pintas kepada pemohon','pemohon diminta biaya di luar tarif oleh pihak tidak resmi','warga mendapat pesan palsu yang menjanjikan percepatan layanan'),
('layanan daring sulit dipakai warga tanpa internet','warga desa harus bolak-balik untuk satu dokumen','jadwal loket bertabrakan dengan jam kerja mayoritas pemohon'),
('dokumen warga salah dicetak oleh tim Anda','petugas salah memberi nomor antrean','informasi status permohonan yang Anda kirim ternyata keliru'),
('bantuan untuk pemohon rentan belum tersedia','fasilitas antrean tidak ramah pengguna kursi roda','petunjuk pelayanan tidak dapat dibaca pemohon dengan hambatan penglihatan'),
],
'Jejaring kerja': [
('dua unit memakai format laporan berbeda','data antarbagian tidak konsisten','tim lintas instansi berbeda definisi indikator'),
('rekan unit lain terlambat mengirim data','mitra tidak memenuhi jadwal pembahasan','proses bersama tertunda karena pembagian peran tidak jelas'),
('ide rekan muda diabaikan dalam rapat','anggota baru sulit menyampaikan pendapat','mitra kecil tidak dilibatkan saat menyusun solusi'),
('dua anggota tim berselisih soal pembagian tugas','unit teknis dan layanan saling menyalahkan','mitra berselisih mengenai batas tanggung jawab'),
('tim membutuhkan keahlian unit lain','proyek lintas wilayah memerlukan narahubung','penyelesaian masalah membutuhkan koordinasi beberapa dinas'),
('rekan meminta data internal yang bukan kewenangannya','mitra meminta daftar identitas warga melalui pesan pribadi','pihak luar meminta akses penuh dokumen kerja rahasia'),
('perubahan jadwal berdampak pada pekerjaan mitra','keputusan unit Anda mengubah kebutuhan data bersama','hasil rapat tidak sampai kepada seluruh penanggung jawab'),
],
'Sosial budaya': [
('rekan diejek karena logat daerah','pemohon diperlakukan rendah karena asal suku','anggota tim ditertawakan karena pakaian adatnya'),
('jadwal kegiatan bertabrakan dengan ibadah sebagian peserta','menu rapat tidak sesuai kebutuhan keyakinan sebagian peserta','acara tim tidak mempertimbangkan hari penting kelompok minoritas'),
('warga pendatang sulit memahami bahasa layanan','pemohon memakai bahasa daerah yang belum Anda kuasai','peserta baru kesulitan mengikuti istilah lokal'),
('usulan warga minoritas tidak didengar','kelompok rentan tidak terwakili dalam konsultasi','perencanaan fasilitas mengabaikan kebutuhan lansia'),
('tradisi lokal berbeda dari kebiasaan tim Anda','cara komunikasi mitra lintas daerah terasa asing','warga memiliki kebiasaan musyawarah yang berbeda'),
('rumor antarkelompok memicu ketegangan','unggahan stereotip suku tersebar di grup kerja','informasi tidak terverifikasi menuduh komunitas tertentu'),
('rekan meminta perlakuan khusus untuk kelompok asalnya','petugas mendahulukan pemohon yang satu daerah','tim cenderung memilih mitra hanya karena kesamaan identitas'),
],
'Teknologi informasi': [
('Anda menerima tautan yang meminta kata sandi akun kerja','pesan mengatasnamakan admin meminta kode OTP','email mendesak meminta masuk ke laman yang alamatnya mencurigakan'),
('dokumen warga terkirim ke penerima yang salah','folder identitas pemohon terbuka untuk umum','perangkat kerja berisi data pribadi hilang'),
('aplikasi baru belum dipahami sebagian tim','sistem layanan berganti dengan alur berbeda','rekan kesulitan memakai fitur validasi digital'),
('angka pada dasbor berbeda dari sumber data','berkas impor menghasilkan catatan ganda','hasil aplikasi tidak sesuai dokumen sumber'),
('layanan digital terhenti saat jam pelayanan','jaringan kantor putus saat pemohon menunggu','aplikasi gagal menyimpan permohonan'),
('rekan membagikan tangkapan layar berisi identitas warga','grup umum menerima dokumen dengan nomor identitas lengkap','laporan publik memuat informasi pribadi yang tidak diperlukan'),
('alat AI publik diminta merangkum dokumen rahasia','aplikasi gratis meminta akses seluruh kontak kerja','layanan awan pribadi ditawarkan untuk menyimpan data sensitif'),
],
'Profesionalisme': [
('tenggat laporan dekat tetapi ada data belum tervalidasi','pimpinan meminta laporan cepat saat sumber belum lengkap','target harian sulit tercapai tanpa melewati pemeriksaan'),
('Anda membuat kesalahan dalam pengolahan data','hasil kerja Anda menimbulkan kekeliruan layanan','Anda lupa menyertakan lampiran penting'),
('pemberi layanan menawarkan hadiah pribadi','vendor menjanjikan komisi setelah kontrak','pemohon memberikan amplop setelah dibantu'),
('tugas baru membutuhkan keterampilan yang belum Anda kuasai','standar kerja diperbarui dan Anda belum memahami rinciannya','Anda mendapat peran baru di luar pengalaman sebelumnya'),
('beban kerja rekan meningkat sementara tugas Anda selesai','anggota tim kewalahan menghadapi tenggat bersama','rekan sakit sementara layanan harus berlanjut'),
('atasan meminta Anda menyembunyikan kesalahan laporan','Anda diminta mengubah angka agar target terlihat tercapai','rekan senior meminta menghapus jejak keterlambatan'),
('evaluasi menunjukkan cara kerja Anda kurang efisien','umpan balik pengguna mengungkap kekurangan hasil Anda','rekan memberi kritik disertai contoh kesalahan'),
('Anda memiliki hubungan keluarga dengan peserta seleksi','kerabat Anda menjadi calon penyedia','Anda diminta menilai proposal usaha milik sahabat dekat'),
],
'Antiradikalisme': [
('grup kerja memuat ajakan kekerasan terhadap kelompok tertentu','pesan daring mengajak menyerang warga berbeda keyakinan','selebaran menyerukan intimidasi terhadap kelompok minoritas'),
('rekan menyamakan perbedaan keyakinan dengan ancaman','peserta diskusi berbeda pendapat secara damai','warga menyampaikan kritik kebijakan tanpa kekerasan'),
('unggahan provokatif belum jelas sumbernya','potongan video menuduh kelompok tertentu tanpa konteks','pesan berantai mengklaim ada ancaman tanpa bukti'),
('seorang rekan mulai menyebarkan ujaran kebencian','anggota grup mendukung intimidasi kelompok lain','rekan membenarkan kekerasan untuk memaksakan pandangan'),
('forum warga membutuhkan edukasi toleransi','tim ingin mencegah penyebaran paham kekerasan','komunitas mencari cara meredakan prasangka'),
('terdapat ancaman kekerasan yang spesifik dan mendesak','Anda melihat rencana serangan yang menyebut lokasi dan waktu','pesan berisi ancaman nyata terhadap keselamatan pemohon'),
('pendampingan dibutuhkan setelah konflik identitas','hubungan warga renggang akibat propaganda kebencian','tim harus memulihkan kerja sama setelah provokasi kelompok'),
],
}

for p in range(3):
    family=0
    for domain, rows in scenarios.items():
        for idx, row in enumerate(rows):
            context=row[p]
            actions=OPTIONS[domain][idx]
            why=f'Rubrik editorial {domain}: dahulukan hak, keselamatan, kepatuhan dan akuntabilitas; kemudian nilai inisiatif, koordinasi serta tindak lanjut. Peringkat ini bukan kunci resmi BKN.'
            reasons=['Paling lengkap menangani risiko, hak, kewenangan, dan tindak lanjut.','Arah tindakan baik tetapi tindak lanjut belum lengkap.','Ada unsur yang dapat diterima, namun respons terlalu pasif atau belum inklusif.','Kurang bertanggung jawab atau menambah risiko tanpa penyelesaian.','Bertentangan dengan prinsip pelayanan, integritas, keselamatan, atau nondiskriminasi.']
            add(p,'TKP',domain,family,f'Anda bertugas ketika {context}. Apa tindakan yang paling tepat?',[(x,5-k,reasons[k]) for k,x in enumerate(actions)],why)
            family+=1

assert len(twk)==30 and sum(map(len,scenarios.values()))==44, sum(map(len,scenarios.values()))
# Add a final professional resilience family, with its own contexts.
for p, context in enumerate(['prioritas kerja berubah mendadak setelah kebutuhan warga meningkat','Anda harus menyesuaikan rencana karena aturan layanan diperbarui','tim harus mengganti cara kerja setelah evaluasi keselamatan']):
    actions=['Memastikan prioritas dan aturan terbaru bersama penanggung jawab, menyusun ulang tugas dan tenggat, lalu memberi kabar kepada pihak terdampak serta mengevaluasi hasil.', 'Menyesuaikan tugas setelah meminta arahan, tetapi belum mengomunikasikan dampak pada tenggat pihak lain.', 'Mengikuti perubahan hanya jika ada instruksi rinci untuk setiap langkah.', 'Mempertahankan rencana lama sambil menunggu pihak lain bergerak.', 'Menolak perubahan atau mengabaikan aturan baru agar pekerjaan terlihat cepat.']
    add(p,'TKP','Profesionalisme',44,f'Pada hari kerja, {context}. Apa respons terbaik?',[(x,5-k,['Adaptif, terkoordinasi dan akuntabel.','Adaptif tetapi koordinasi dampak belum lengkap.','Terlalu bergantung pada instruksi.','Pasif terhadap kebutuhan baru.','Mengabaikan tanggung jawab dan standar.'][k]) for k,x in enumerate(actions)],'Rubrik editorial: adaptasi harus menjaga mutu, keselamatan, koordinasi dan akuntabilitas; bukan menolak perubahan atau melompati aturan.')

for p in range(3):
    counts={s:sum(q['package_index']==p and q['subject']==s for q in bank) for s in ['TWK','TIU','TKP']}
    assert counts==dict(TWK=30,TIU=35,TKP=45),counts
assert len(bank)==330
out=ROOT/'backend/resources/content/tryouts.json'
out.write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(bank)} original editorial variants written to {out}')
