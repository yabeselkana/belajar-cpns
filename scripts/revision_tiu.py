from fractions import Fraction as F
from itertools import permutations
from revision_common import make,choice

def build():
    bank=[]
    for p in range(3):
        k=p+1
        def num(i,topic,prompt,ans,why,kind,data,wrong=None):
            if wrong is None:wrong=[ans-2,ans-1,ans+1,ans+2]
            why+=' '+{1:'Persentase diskon memakai dasar harga label, sedangkan persentase laba memakai biaya awal.',2:'Transfer mengubah kedua kotak dengan arah berlawanan sehingga selisih berkurang dua kali jumlah transfer.',6:'Periksa bahwa selisih kedua tetap dua pada setiap transisi yang diberikan.',7:'Nomor tambahan mengikuti indeks langkah, bukan indeks suku akhir atau nilai sukunya.',18:'Pembagi tetap delapan karena koreksi mengganti satu nilai, bukan menambah peserta.',19:'Peserta yang tidak ikut keduanya berada di luar gabungan, bukan di luar salah satu kelas saja.'}.get(i,'')
            bank.append(choice(p,i,topic,prompt,ans,wrong,why,dict(kind=kind,data=data)))
        n=120*k
        num(0,'Pekerjaan bersama',f'Tim A dapat menyelesaikan {n} berkas identik dalam 6 jam, tim B dalam 8 jam. Keduanya bekerja bersama 2 jam, lalu A dialihkan. Kecepatan setiap tim tetap dan tidak saling menghambat. Berapa menit tambahan yang diperlukan B untuk menuntaskan sisa berkas?',200,'Dalam 2 jam, bagian selesai = 2/6+2/8=7/12. Sisa 5/12; B memerlukan (5/12)×8 jam = 10/3 jam = 200 menit. Jangan memakai laju gabungan setelah A berhenti.','work_break',{'a':6,'b':8,'joint':2})
        cost=80000+20000*p
        num(1,'Persentase',f'Sebuah barang berbiaya Rp{cost} diberi harga label 50% di atas biaya, lalu mendapat diskon 20% dari harga label. Sebesar apa laba sebagai persentase biaya setelah diskon, jika tidak ada biaya tambahan?',20,'Pendapatan = 1,5×0,8×biaya = 1,2×biaya. Laba 0,2×biaya berarti 20%, bukan 50%−20%=30%.','profit',{'markup':50,'discount':20},[10,15,25,30])
        transferred=6*k
        num(2,'Perbandingan',f'Dua kotak berisi kartu. Rasio banyak kartu A:B mula-mula 5:3. Sebanyak {transferred} kartu dipindahkan dari A ke B sehingga jumlah kedua kotak sama. Semua kartu terhitung dan tidak ada yang hilang. Berapa banyak kartu mula-mula di B?',18*k,f'Tulis A=5x dan B=3x. Setelah transfer, 5x−{transferred}=3x+{transferred}, sehingga x={transferred}. Jadi B=3×{transferred}={18*k}.','transfer_ratio',{'a':5,'b':3,'transfer':transferred})
        mean=72+p
        num(3,'Rata-rata',f'Rata-rata nilai 24 peserta adalah {mean}. Setelah nilai 6 peserta susulan dimasukkan, rata-rata seluruhnya menjadi {mean+2}. Tidak ada nilai lama yang dikoreksi. Berapa rata-rata enam peserta susulan?',mean+10,f'Jumlah tambahan = 30×{mean+2}−24×{mean} = {6*(mean+10)}. Bagi 6, hasil {mean+10}; rata-rata kelompok tidak boleh dirata-ratakan tanpa bobot.','weighted_mean',{'n':24,'mean':mean,'extra':6,'combined':mean+2})
        speed=40+10*p;distance=120+30*p
        num(4,'Kecepatan',f'Sebuah mobil menempuh {distance} km pada perjalanan pergi dengan kecepatan {speed} km/jam dan pulang melalui rute yang sama dengan {speed*3//2} km/jam. Abaikan waktu berhenti. Berapa kecepatan rata-rata perjalanan pulang-pergi dalam km/jam?',int(speed*F(6,5)),f'Gunakan total jarak/total waktu = 2d/(d/{speed}+d/{speed*3//2}) = {int(speed*F(6,5))}. Karena waktu tiap arah berbeda, rata-rata aritmetika dua kecepatan keliru.','round_trip',{'v1':speed,'v2':speed*3//2},[speed,speed+5,speed*3//2,speed+15])
        # Alter initial stock rather than merely names: all three yield a different completion time.
        volume=600+120*p
        num(5,'Pecahan',f'Tangki kosong berkapasitas {volume} liter diisi melalui keran 60 liter/menit. Setelah 4 menit, saluran pembuangan 20 liter/menit ikut dibuka sementara keran tetap menyala. Semua laju tetap. Berapa menit sejak awal sampai tangki penuh?',13+3*p,f'Empat menit awal mengisi 240 liter. Sisa {volume-240} liter diisi dengan laju bersih 60−20=40 liter/menit, memerlukan {(volume-240)//40} menit. Total {13+3*p} menit.','tank',{'capacity':volume,'inflow':60,'outflow':20,'delay':4})
        a=2+p;seq=[a];diff=3
        for _ in range(5):seq.append(seq[-1]+diff);diff+=2
        num(6,'Deret angka',f'Gunakan aturan paling sederhana berupa selisih bertingkat. Tentukan suku berikutnya dari {", ".join(map(str,seq[:5]))}, …',seq[5],f'Selisih berurutan 3,5,7,9, kemudian 11. Suku berikutnya {seq[4]}+11={seq[5]}. Petunjuk selisih membatasi aturan yang dimaksud.','odd_differences',{'start':a,'terms':5})
        a=3+p;seq=[a]
        for j in range(1,6):seq.append(seq[-1]*2+j)
        num(7,'Deret angka',f'Suatu deret dibentuk dengan mengalikan suku sebelumnya dengan 2 lalu menambahkan bilangan asli berurutan mulai 1. Lengkapi {", ".join(map(str,seq[:5]))}, …',seq[5],f'Gunakan a(n+1)=2a(n)+n. Langkah terakhir 2×{seq[4]}+5={seq[5]}. Aturan diberikan agar tidak ada ambiguitas pola.','recurrence',{'start':a,'terms':5})
        base=4+p;seq=[base,50+5*p,base+3,45+5*p,base+6,40+5*p,base+9]
        num(8,'Deret angka',f'Deret berselang-seling memuat dua barisan aritmetika: {", ".join(map(str,seq))}, … Berapa suku kedelapan?',35+5*p,f'Posisi ganjil bertambah 3. Posisi genap berkurang 5: {50+5*p}, {45+5*p}, {40+5*p}, {35+5*p}. Yang diminta suku genap.','interleaved',{'even_start':50+5*p,'step':-5,'term':4})
        a=7+p;seq=[a]
        for d in [2,4,8,16,32]:seq.append(seq[-1]+d)
        num(9,'Deret angka',f'Selisih setiap dua suku berturutan berlipat dua. Lengkapi deret {", ".join(map(str,seq[:5]))}, …',seq[5],f'Selisihnya 2,4,8,16, lalu 32. Maka {seq[4]}+32={seq[5]}. Mengalikan langsung suku dengan 2 tidak sesuai semua data.','doubling_differences',{'start':a,'terms':5})
        days=12+3*p
        num(10,'Soal cerita',f'Proyek semula direncanakan dikerjakan 12 orang selama {days} hari, 6 jam per hari. Setelah {days//3} hari sesuai rencana, sisa pekerjaan harus selesai dalam {days//3} hari berikutnya dengan 8 jam kerja per hari. Semua pekerja berlaju sama. Berapa total pekerja yang diperlukan pada tahap kedua?',18,f'Beban awal 12×{days}×6. Bagian yang tersisa 2/3. Kebutuhan tahap kedua = sisa/[{days//3}×8] =18 orang. Pertanyaan meminta total, bukan tambahan 6 orang.','man_hours',{'workers':12,'days':days,'hours':6,'elapsed':days//3,'new_days':days//3,'new_hours':8},[6,12,16,24])
        child=20000+5000*p;adult=2*child;total=7*adult+5*child
        num(11,'Soal cerita',f'Dua belas tiket terjual, terdiri dari dewasa dan anak. Tiket dewasa Rp{adult}, anak Rp{child}; penerimaan tepat Rp{total}. Tidak ada diskon atau tiket gratis. Berapa tiket dewasa yang terjual?',7,'Misalkan tiket dewasa x, anak 12−x. Masukkan harga: harga_dewasa×x + harga_anak×(12−x)=penerimaan. Selisih penerimaan dari semua tiket anak setara 7 kali selisih harga.','tickets',{'n':12,'adult':adult,'child':child,'total':total},[4,5,6,8])
        litres=90+30*p
        num(12,'Perbandingan',f'Larutan {litres} liter mengandung zat X 20%. Sebagian larutan homogen dibuang, lalu diganti air murni dengan volume sama sehingga konsentrasi menjadi 12%. Berapa liter larutan yang dibuang?',36+12*p,f'Zat tersisa 0,20×({litres}−x), volume akhir tetap {litres}. Setarakan dengan 0,12×{litres}; x=0,4×{litres}={36+12*p}. Air pengganti tidak menambah X.','dilution',{'volume':litres,'before':20,'after':12})
        x=8+p
        num(13,'Persamaan',f'Sebuah bilangan real x memenuhi persamaan (3x−6)/2 − (x−4)/2 = {x-1}. Setelah semua suku berkurung disederhanakan dengan benar, berapakah nilai x?',x,f'Gabungkan pembilang: (3x−6−x+4)/2 = x−1. Jadi x−1={x-1}, sehingga x={x}. Kurung setelah tanda kurang harus didistribusikan.','linear',{'a':3,'b':-6,'c':1,'d':-4,'divisor':2,'rhs':x-1})
        # Quantitative comparison has an explicit domain and multiple counterexamples.
        prompt=f'P dan Q didefinisikan oleh P=x² dan Q={4+p}x, dengan 0<x<{8+2*p}. Tidak ada informasi lain tentang x. Hubungan yang pasti benar adalah?'
        opts=[('Hubungan P dan Q tidak dapat ditentukan.',5,'Dalam domain ada x di bawah dan di atas ambang x='+str(4+p)+'. Pada ambang, P=Q.'),('P selalu lebih besar dari Q.',0,'Ambil x=1: P=1 lebih kecil dari Q.'),('P selalu lebih kecil dari Q.',0,f'Ambil x={5+p}: P lebih besar dari Q.'),('P selalu sama dengan Q.',0,'Kesamaan hanya pada x=0 atau ambang, bukan semua domain.'),('P−Q selalu bernilai positif.',0,'x(x−ambang) bernilai negatif ketika x di antara 0 dan ambang.')]
        bank.append(make(p,'TIU',14,'Perbandingan kuantitatif',prompt,opts,'Uji batas: P−Q=x(x−c). Karena x positif, tanda bergantung pada x−c; domain melintasi c. Bukti dengan dua nilai tandingan cukup untuk menolak hubungan tunggal.','numeracy',certificate={'kind':'quantitative','data':{'c':4+p,'upper':8+2*p}}))
        years=4+p
        num(15,'Soal cerita',f'Sekarang umur kakak dua kali umur adik. {years} tahun yang lalu, umur kakak tiga kali umur adik. Umur dihitung tepat dalam tahun, dan keduanya sudah lahir saat itu. Berapa umur kakak sekarang?',4*years,f'Misalkan adik x, kakak 2x. Persamaan lampau: 2x−{years}=3(x−{years}), sehingga x={2*years}; kakak={4*years}. Selisih umur tetap, rasio tidak.','ages',{'years':years,'now_ratio':2,'past_ratio':3})
        side=12+2*p
        num(16,'Aritmetika',f'Sebuah taman persegi bersisi {side} meter dikelilingi jalur selebar 2 meter di bagian luar pada semua sisi. Sudut luar juga berbentuk persegi. Berapa luas jalur saja dalam m²?',8*side+16,f'Sisi luar = {side}+4={side+4}. Luas jalur = ({side+4})²−{side}²={8*side+16}. Mengalikan keliling taman dengan lebar saja mengabaikan empat sudut.','walkway',{'side':side,'width':2})
        base=100000+25000*p
        num(17,'Persentase',f'Harga barang dinaikkan 20% lalu didiskon 25% dari harga baru. Harga akhirnya Rp{int(base*F(9,10))}. Tidak ada komponen pajak. Berapa harga barang sebelum kedua perubahan (rupiah)?',base,f'Faktor bersih =1,20×0,75=0,90. Harga awal = {int(base*F(9,10))}/0,9 = {base}. Mengurangkan persentase langsung menghasilkan faktor yang keliru.','reverse_percentage',{'final':int(base*F(9,10)),'increase':20,'discount':25},[base-10000,base-5000,base+5000,base+10000])
        mean=68+p
        num(18,'Rata-rata',f'Delapan angka rata-ratanya {mean}. Satu angka semula tercatat 42, padahal seharusnya 74. Angka lain tidak berubah. Setelah koreksi satu data tersebut, berapa rata-rata yang benar?',mean+4,'Koreksi total =74−42=32. Rata-rata bertambah 32/8=4. Tidak perlu mengetahui tujuh nilai lainnya.','correction',{'n':8,'mean':mean,'old':42,'new':74})
        n=100+20*p;a=65+10*p;b=55+10*p;neither=10
        num(19,'Soal cerita',f'Dari {n} peserta, {a} mengikuti kelas TWK dan {b} mengikuti kelas TIU. Tepat {neither} peserta tidak mengikuti keduanya. Seseorang boleh mengikuti kedua kelas. Berapa peserta yang mengikuti keduanya?',30,f'Anggota gabungan ={n}−{neither}={n-neither}. Irisan = |A|+|B|−|A∪B|={a}+{b}−{n-neither}=30. Jangan menganggap dua kelas saling lepas.','sets',{'n':n,'a':a,'b':b,'neither':neither},[10,20,40,50])
        # Deductive families are checked by exhaustive Boolean or permutation models.
        labels=[('arsip','tervalidasi','terenkripsi'),('dokumen','ditandatangani','tercatat'),('laporan','terverifikasi','terdaftar')][p]
        a,b,c=labels
        logical=[
          (f'Semua {a} yang {b} bersifat {c}. Sebagian {a} tidak {c}. Pernyataan mana yang pasti benar?',f'Sebagian {a} tidak {b}.',[f'Semua {a} tidak {b}.',f'Sebagian yang {c} bukan {a}.',f'Semua yang tidak {c} bukan {a}.',f'Semua {a} yang {c} pasti {b}.'],'Objek A yang bukan C tidak mungkin B, sebab A∧B mengharuskan C. Premis eksistensial menjamin ada objek A∧¬C.','not_subset'),
          (f'Tidak ada {a} yang {b} sekaligus {c}. Ada {a} yang {b}. Kesimpulan yang pasti benar?',f'Ada {a} yang tidak {c}.',[f'Semua {a} tidak {c}.',f'Tidak ada yang {b}.',f'Semua yang {c} bukan {a}.',f'Ada {a} yang {c}.'],'Saksi A∧B tidak boleh C. Itu membuktikan sebagian A bukan C, tetapi tidak membuktikan semua A demikian.','disjoint_witness'),
          (f'Jika sistem {k} aktif maka data tersinkron. Jika data tersinkron maka laporan terkirim. Laporan tidak terkirim. Kesimpulan pasti?','Sistem tidak aktif dan data tidak tersinkron.',['Sistem aktif tetapi data terlambat.','Sistem tidak aktif tetapi data pasti tersinkron.','Laporan akan terkirim kemudian.','Tidak ada kesimpulan tentang sistem.'],'Rantai P→Q→R dengan ¬R memberi ¬Q dan ¬P melalui modus tollens. Tidak ada informasi waktu mendatang.','chain'),
          (f'Pada layanan {k}, tepat satu dari P atau Q benar. Jika P maka R. R ternyata salah. Kesimpulan yang pasti benar?','Q benar dan P salah.',['P benar dan Q salah.','P dan Q keduanya salah.','P dan Q keduanya benar.','Tidak dapat ditentukan apakah Q benar.'],'¬R dan P→R menghasilkan ¬P. Karena tepat satu P/Q benar, Q wajib benar. Kedua proposisi salah atau keduanya benar akan melanggar syarat tepat satu.','exclusive'),
          (f'Setiap {a} yang terlambat harus direvisi. Ada {a} yang tidak direvisi. Pernyataan mana yang tidak dapat disimpulkan?','Semua yang direvisi pasti terlambat.',[f'Ada {a} yang tidak terlambat.',f'Setidaknya satu {a} ada dalam kelompok yang dibicarakan.',f'Setiap {a} yang tidak direvisi pasti tidak terlambat.',f'Setiap {a} yang terlambat termasuk yang harus direvisi.'],'P→Q tidak membuktikan Q→P. Sebaliknya saksi ¬Q menghasilkan saksi ¬P. Adanya penyebab revisi lain tidak dilarang oleh premis.','converse'),
        ]
        for offset,(prompt,right,wrong,why,kind) in enumerate(logical):
            q=make(p,'TIU',20+offset,'Silogisme','Anggap semua premis berikut benar tanpa asumsi tambahan. '+prompt,[(right,5,why)]+[(w,0,'Pernyataan ini tidak menjawab fokus pasti benar/tidak dapat disimpulkan pada soal. '+why) for w in wrong],why,'scope',certificate={'kind':'logic_'+kind,'data':{}})
            for option in q['options']:option['logical_claim']=([right]+wrong).index(option['text'])
            bank.append(q)
        names=[['A','B','C','D','E'],['K','L','M','N','O'],['P','Q','R','S','T']][p]
        A,B,C,D,E=names
        rules=f'{A} tepat sebelum {C}; {B} sebelum {D}; {E} tidak pada posisi pertama atau kelima; {D} pada posisi kelima.'
        perms=[x for x in permutations(names) if x.index(C)==x.index(A)+1 and x.index(B)<x.index(D) and x.index(E) not in (0,4) and x.index(D)==4]
        # Ask for a valid schedule; exactly one displayed option is valid.
        valid=perms[(p+1)%len(perms)]
        invalid=[x for x in permutations(names) if x not in perms][:4]
        why=f'Pasangan {A}–{C} wajib berurutan, {D} terakhir, {E} bukan ujung. Urutan kunci memenuhi keempat syarat. Tiap alternatif lain melanggar setidaknya satu syarat; tepat-sebelum lebih ketat daripada sekadar sebelum.'
        bank.append(make(p,'TIU',25,'Penalaran analitis',f'Lima presentasi {", ".join(names)} menempati lima slot berbeda berurutan. {rules} Manakah urutan yang mungkin dari awal sampai akhir?', [('–'.join(valid),5,why)]+[('–'.join(x),0,'Urutan melanggar syarat: '+', '.join([f'{A} tidak tepat sebelum {C}' if x.index(C)!=x.index(A)+1 else '',f'{E} berada di ujung' if x.index(E) in (0,4) else '',f'{D} bukan terakhir' if x.index(D)!=4 else '']).strip(', ')) for x in invalid],why,'scope',certificate={'kind':'schedule','data':{'names':names}}))
        # Six tasks, all topological constraints; choose statement true in every ordering.
        edges=[(0,2),(1,2),(2,3),(3,5),(4,5)]
        options=[('Tugas 2 selalu sebelum tugas 4.',5,'2→3→4 adalah rantai wajib.'),('Tugas 1 selalu sebelum tugas 2.',0,'Tugas 1 dan 2 tidak saling diurutkan.'),('Tugas 5 selalu sesudah tugas 4.',0,'5 dan 4 dapat bertukar selama keduanya sebelum 6.'),('Tugas 3 selalu pada slot kedua.',0,'1 dan 2 harus lebih dahulu, sehingga 3 minimal slot ketiga.'),('Tugas 6 dapat dikerjakan sebelum tugas 5.',0,'Syarat 5→6 menolak pernyataan ini.')]
        bank.append(make(p,'TIU',26,'Penalaran analitis',f'Pada proyek tahap {k}, enam tugas 1–6 dikerjakan satu per satu. Tugas 1 dan 2 harus selesai sebelum 3; 3 sebelum 4; 4 dan 5 sebelum 6. Tidak ada ketergantungan lain. Pernyataan mana pasti berlaku pada semua jadwal sah?',options,'Pisahkan syarat wajib dari urutan yang sekadar mungkin. Gunakan lintasan 2→3→4 untuk membuktikan kunci, lalu buat jadwal tandingan bagi pernyataan lain.','scope',certificate={'kind':'topology','data':{'edges':edges}}))
        # Selecting members: enumerate all combinations as a certificate.
        options=[('B dan D wajib terpilih.',5,'C meniadakan A; tepat satu A/B mewajibkan B, kemudian B→D.'),('A wajib terpilih.',0,'A dan C dilarang bersama.'),('D tidak boleh terpilih.',0,'B yang wajib justru mengharuskan D.'),('B tidak boleh terpilih.',0,'Tanpa A dan B aturan tepat satu dilanggar.'),('Tidak ada anggota lain yang dapat dipastikan.',0,'Rangkaian aturan memastikan B dan D.')]
        bank.append(make(p,'TIU',27,'Penalaran analitis',f'Untuk tim wilayah {k}, tepat tiga dari A,B,C,D,E dipilih. Tepat satu A atau B harus dipilih. A dan C tidak boleh bersama. Jika B dipilih maka D wajib dipilih. C sudah ditetapkan sebagai anggota. Siapa lagi yang pasti dipilih?',options,'C terpilih → A tidak terpilih → B terpilih → D terpilih. Ketiganya memenuhi tepat tiga anggota; E tidak terpilih. Jangan berhenti setelah meniadakan A.','scope',certificate={'kind':'selection','data':{}}))
        # The data are deliberately constructed training observations, not historical question statistics.
        diff=3+p
        opts=[('Belum dapat dipastikan sebab-akibat; kelompok belum setara dan tidak diacak.',5,'Perbedaan pengalaman/perkara dapat menjadi faktor perancu.'),('Daftar periksa pasti menyebabkan seluruh penurunan kesalahan.',0,'Tidak ada kontrol atas faktor perancu.'),('Daftar periksa tidak mungkin bermanfaat karena tidak diacak.',0,'Tidak teridentifikasi sebab bukan berarti manfaat mustahil.'),('Semua unit lain pasti mendapat penurunan yang sama.',0,'Generalisasi melampaui sampel dan konteks.'),('Kesalahan pasti turun menjadi nol jika waktu pengamatan ditambah.',0,'Tidak ada pola yang menjamin nol kesalahan.')]
        bank.append(make(p,'TIU',28,'Penalaran induktif',f'Dalam data latihan, dua unit masing-masing menangani 100 berkas. Unit pemakai daftar periksa mencatat {diff} kesalahan, unit tanpa daftar {diff+5}. Namun unit pertama berisi petugas lebih berpengalaman dan kasus lebih sederhana. Peneliti menyatakan daftar periksa adalah penyebab pasti selisih itu. Evaluasi paling tepat?',opts,'Bandingkan klaim dengan desain pengamatan. Ada asosiasi, tetapi pengalaman serta kompleksitas perkara belum dikendalikan. Data konsisten dengan manfaat, namun belum mengisolasi sebab.','numeracy',certificate={'kind':'induction','data':{'rule':'confounding'}}))
        opts=[('Survei acak berstrata yang juga menjangkau pengguna non-digital.',5,'Menutup bias cakupan dan seleksi sukarela pada sampel awal.'),('Menggandakan survei sukarela pada kanal daring yang sama.',0,'Menambah ukuran tanpa mengatasi bias cakupan.'),('Hanya mewawancarai petugas yang mengembangkan aplikasi.',0,'Bukan populasi pengguna dan ada kepentingan terhadap hasil.'),('Menghapus respons negatif agar pola lebih konsisten.',0,'Pemilihan hasil merusak inferensi.'),('Menyimpulkan seluruh warga puas karena mayoritas responden puas.',0,'Responden sukarela daring tidak mewakili semua warga.')]
        bank.append(make(p,'TIU',29,'Penalaran induktif',f'Survei layanan kota {k} lewat tautan aplikasi memperoleh 90% respons puas. Tautan hanya muncul setelah transaksi daring selesai, sedangkan pemohon yang gagal mengakses aplikasi tidak terjangkau. Pemda ingin menyimpulkan kepuasan seluruh pengguna. Langkah pengumpulan bukti yang paling memperkuat kesimpulan adalah?',opts,'Masalah utamanya bukan jumlah responden melainkan siapa yang tidak tercakup. Sampel harus mencakup pengguna gagal dan non-digital, dengan mekanisme pemilihan yang mengurangi bias.','numeracy',certificate={'kind':'induction','data':{'rule':'coverage'}}))
        # Figural problems combine two independent features. An option must match both.
        def cell(rotation,count,symbol='arrow',filled=False):return dict(rotation=rotation%360,count=count,symbol=symbol,filled=filled)
        for j in range(5):
            base=p*90
            if j==0:
                cells=[cell(base+90*i,i+1) for i in range(3)]+[None];target=cell(base+270,4)
                topic='Figural serial';why='Dua fitur berubah: arah +90° dan jumlah +1. Pilihan yang hanya benar pada salah satu fitur tetap tidak memenuhi pola.';kind='sequence'
            elif j==1:
                cells=[cell(base+180*i,2 if i%2==0 else 3,'arrow',bool(i%2)) for i in range(4)]+[None];target=cell(base,2)
                topic='Figural serial';why='Arah berganti 180°; jumlah dan isian bergantian 2-kosong lalu 3-isi. Posisi kelima kembali pada keadaan posisi pertama.';kind='sequence'
            elif j==2:
                cells=[cell(base+90*i,1+i,'square',bool(i%2)) for i in range(3)]+[None];target=cell(base+270,4,'square',True)
                topic='Figural serial';why='Jumlah bertambah satu, orientasi bertambah 90° dan isian berganti. Ketiga syarat wajib cocok. Persegi dengan tanda sudut membuat orientasi teramati.';kind='sequence'
            elif j==3:
                cells=[cell(base,1),cell(base+90,2,'arrow',True),cell(base+180,3),None];target=cell(base+270,4,'arrow',True)
                topic='Figural analogi';why='Transformasi A→B: rotasi +90°, jumlah +1, isian kosong→penuh. Terapkan operasi yang sama pada C, bukan menyalin tampilan B.';kind='sequence'
            else:
                cells=[cell(base+90*c+180*r,1+c+2*r,'arrow',bool(c%2)) if (r,c)!=(2,2) else None for r in range(3) for c in range(3)];target=cell(base+180+360,7,'arrow',False)
                topic='Figural matriks';why='Setiap ke kanan: arah +90°, jumlah +1, isian berganti. Setiap ke bawah: arah +180°, jumlah +2. Sel hilang harus cocok menurut baris sekaligus kolom.';kind='matrix3'
            bad=[{**target,'rotation':(target['rotation']+90)%360},{**target,'count':target['count']-1},{**target,'filled':not target['filled']},{**target,'rotation':(target['rotation']+180)%360,'count':target['count']+1}]
            opts=[]
            for index,item in enumerate([target]+bad):
                label=f"{item['count']} bentuk, rotasi {item['rotation']}°, {'isi' if item['filled'] else 'kosong'}"
                opts.append(dict(text=label,points=5 if index==0 else 0,explanation=why if index==0 else 'Setidaknya satu fitur berbeda dari transformasi wajib. '+why,figure=item))
            q=make(p,'TIU',30+j,topic,'Perhatikan arah, jumlah dan isian bentuk pada gambar. '+('Gunakan hubungan yang konsisten pada seluruh baris dan kolom matriks 3×3.' if j==4 else 'Untuk analogi, bandingkan pasangan pertama; untuk serial, cari perubahan antarlangkah.')+' Pilih satu gambar yang memenuhi semua hubungan tersebut.',[(o['text'],o['points'],o['explanation']) for o in opts],why,'scope',certificate={'kind':'figural','data':{'family':j,'pack':p}},figure={'kind':kind,'cells':cells})
            # Reapply deterministic ordering to option figures by matching their unique captions.
            for o in q['options']:o['figure']=next(x['figure'] for x in opts if x['text']==o['text'])
            bank.append(q)
    return bank
