"""Original reasoning exercises and primary-source metadata for content edition 2."""
import random

VERSION = 'reasoning-v2'
SOURCES = {
 'scope':dict(title='Kepmen PANRB 674/2026 · cakupan SKD',url='https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf',year=2026,kind='official_scope',locator='Lampiran I bagian SKD dan Lampiran II',note='Cakupan dan aturan; bukan sumber butir latihan.'),
 'constitution':dict(title='UUD NRI 1945 dalam satu naskah · MPR/JDIH BPK',url='https://peraturan.bpk.go.id/Download/92288/UUD45_SatuNaskah.pdf',year=None,kind='primary_learning',locator='Pembukaan; Pasal 1–37',note='Naskah konstitusi; nomor pasal dicantumkan pada pembahasan.'),
 'asn':dict(title='UU 20/2023 tentang ASN',url='https://peraturan.bpk.go.id/Download/326904/UU%20Nomor%2020%20Tahun%202023.pdf',year=2023,kind='primary_learning',locator='Pasal 2–4, 9–12 dan 39–40',note='Nilai dasar, perilaku dan fungsi ASN; bukan kunci TKP BKN.'),
 'service':dict(title='UU 25/2009 tentang Pelayanan Publik',url='https://peraturan.bpk.go.id/Download/28077/UU%20Nomor%2025%20Tahun%202009.pdf',year=2009,kind='primary_learning',locator='Pasal 4, 15–16, 20–21, 29 dan 36–38',note='Asas, standar, akses kelompok rentan dan pengaduan.'),
 'lan':dict(title='Modul lengkap LAN: Wawasan Kebangsaan dan Nilai-Nilai Bela Negara',url='https://makassar.lan.go.id/wp-content/uploads/2019/08/Wawasan-Kebangsaan-dan-Nilai-Nilai-Bela-Negara_2019.pdf',year=2019,kind='primary_learning',locator='Daftar isi dan bab wawasan kebangsaan/nilai bela negara',note='Modul Latsar, bukan bank soal SKD. Rujukan peraturan lama harus dibandingkan dengan aturan terbaru.'),
 'numeracy':dict(title='Framework AKM · Pusat Asesmen Pendidikan, revisi 2023',url='https://repositori.kemendikdasmen.go.id/33375/1/FRAMEWORK%20ASESMEN%20KOMPETENSI%20MINIMUM.pdf',year=2023,kind='primary_learning',locator='Bab IV Numerasi dan contoh soal numerasi',note='Bacaan penalaran numerasi, bukan kisi-kisi atau soal asli SKD. Contoh di aplikasi disusun mandiri.'),
 'eyd':dict(title='EYD V · portal resmi Badan Bahasa',url='https://ejaan.kemendikdasmen.go.id/eyd/',year=2022,kind='primary_learning',locator='Penulisan Kata: kata depan/kata turunan; Penggunaan Tanda Baca',note='Pedoman ejaan, bukan seluruh kaidah sintaksis atau kunci ujian.'),
 'phishing':dict(title='Ketenagakerjaan-CSIRT: Mengenal phishing dan cara menghindarinya',url='https://csirt.kemnaker.go.id/artikel/mengenal-phishing-dan-cara-menghindarinya',year=2026,kind='primary_learning',locator='Pengenalan dan pencegahan phishing',note='Bacaan keamanan; penanganan di tempat kerja tetap mengikuti prosedur resmi instansi.'),
}

def make(pack,subject,family,topic,prompt,options,explanation,source='constitution',locator='',certificate=None,figure=None):
    assert len(options)==5
    values=[dict(text=t,points=n,explanation=e) for t,n,e in options]
    random.Random(f'v2/{pack}/{subject}/{family}').shuffle(values)
    ref=dict(SOURCES[source]);ref['locator']=locator or ref['locator']
    q=dict(id=f'{subject}-{family+1:02}-{pack+1}',package_index=pack,subject=subject,family=f'{subject}-{family+1:02}',topic=topic,
       prompt=prompt,options=values,explanation=explanation,origin='original_training',content_version=VERSION,
       cognitive_level='Aplikasi dan analisis',difficulty='Target menengah–lanjut; belum dikalibrasi empiris',references=[ref,SOURCES['scope']],
       reference_url=ref['url'],reference_note='Rujukan konsep/fakta; soal dan pembahasan orisinal, bukan soal asli BKN.')
    if certificate:q['verification_case']=certificate
    if figure:q['figure']=figure
    return q

def choice(pack,family,topic,prompt,answer,wrong,why,certificate):
    answer=str(answer);wrong=list(map(str,wrong))
    assert len(set([answer]+wrong))==5,(family,pack,answer,wrong)
    return make(pack,'TIU',family,topic,prompt,[(answer,5,why)]+[(w,0,f'Pilihan {w} tidak memenuhi model yang diberikan. {why}') for w in wrong],why,'numeracy',certificate=certificate)
