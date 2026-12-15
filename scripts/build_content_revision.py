import json
from pathlib import Path
from revision_common import SOURCES,VERSION
from revision_lessons import LESSONS
import revision_twk,revision_tiu,revision_tkp

ROOT=Path(__file__).resolve().parents[1]
CONTENT=ROOT/'backend/resources/content'

def build():
    bank=revision_twk.build()+revision_tiu.build()+revision_tkp.build()
    assert len(bank)==330
    bank.sort(key=lambda q:(q['package_index'],['TWK','TIU','TKP'].index(q['subject']),q['id']))
    old=json.loads((CONTENT/'materials.json').read_text(encoding='utf-8'))
    maps={
      'pancasila':('TWK',[0,2]),'uud-1945':('TWK',[5,7]),'nasionalisme':('TWK',[19,25]),
      'integritas':('TWK',[18,29]),'bela-negara':('TWK',[16,21]),'bhinneka':('TWK',[20,13]),'bahasa-indonesia':('TWK',[23,24]),
      'analogi':('TIU',[33,30]),'silogisme':('TIU',[20,22]),'analitis':('TIU',[25,27]),'deret-angka':('TIU',[6,8]),
      'aritmetika':('TIU',[1,17]),'perbandingan':('TIU',[2,14]),'soal-cerita':('TIU',[0,4]),'figural':('TIU',[30,34]),
      'pelayanan-publik':('TKP',[0,2]),'jejaring-kerja':('TKP',[8,13]),'sosial-budaya':('TKP',[15,18]),
      'teknologi-informasi':('TKP',[22,23]),'profesionalisme':('TKP',[29,34]),'antiradikalisme':('TKP',[37,42])}
    source_map={
      'pancasila':['constitution','lan'],'uud-1945':['constitution'],'nasionalisme':['constitution','lan'],
      'integritas':['asn'],'bela-negara':['constitution','lan'],'bhinneka':['constitution','lan'],'bahasa-indonesia':['eyd','constitution'],
      'analogi':['numeracy'],'silogisme':['numeracy'],'analitis':['numeracy'],'deret-angka':['numeracy'],'aritmetika':['numeracy'],
      'perbandingan':['numeracy'],'soal-cerita':['numeracy'],'figural':['numeracy'],
      'pelayanan-publik':['service','asn'],'jejaring-kerja':['asn'],'sosial-budaya':['constitution','service'],
      'teknologi-informasi':['phishing','asn'],'profesionalisme':['asn'],'antiradikalisme':['constitution','asn']}
    materials=[]
    for lesson_index,m in enumerate(old):
        slug=m['slug'];sections=[dict(title=t,text=s) for t,s in LESSONS[slug]]
        m['sections']=[m['sections'][0]]+sections+m['sections'][1:]
        m['content_version']=VERSION;m['scope_years']=[2021,2024,2026]
        m['review_status']='Revisi penalaran v2: pemeriksaan sumber dan model internal; belum ditelaah ahli independen'
        m['references']=[dict(SOURCES[key]) for key in source_map[slug]]+[dict(SOURCES['scope'])]
        if slug in ['analogi','silogisme','analitis','figural']:
            m['references'][0]['note']='Bacaan kerangka penalaran/numerasi umum, bukan buku khusus logika atau bank soal SKD. Penjelasan logika/figural di aplikasi disusun mandiri.'
        for section in m['sections']:
            section['reference_ids']=source_map[slug]
        subject,families=maps[slug];examples=[]
        for pack,family in enumerate(families):
            q=next(q for q in bank if q['id']==f'{subject}-{family+1:02}-{pack+1}')
            answer=next(o for o in q['options'] if o['points']==5)
            examples.append(dict(prompt=q['prompt'],options=q['options'],figure=q.get('figure'),answer=answer['text'],
                                 steps=[q['explanation'], 'Periksa opsi lain dengan syarat yang sama. '+next(o['explanation'] for o in q['options'] if o['points']!=5)],
                                 kind='worked_original',references=q['references']))
        m['worked_examples']=examples
        q=next(q for q in bank if q['id']==f'{subject}-{families[0]+1:02}-3')
        ordered=sorted(q['options'],key=lambda o:0 if o['points']==5 else 1)
        # Keep the familiar answer index 1 while replacing the exercise and versioning its reviews.
        ordered[0],ordered[1]=ordered[1],ordered[0]
        m['quiz']=dict(prompt=q['prompt'],options=[o['text'] for o in ordered],answer=1,
                       explanation=q['explanation'],figure=q.get('figure'),option_figures=[o.get('figure') for o in ordered])
        # For figural/analogy the full worked examples render actual options; their checkpoint uses
        # a verbal concept question, so a textual endpoint never reduces figures to ambiguous captions.
        if slug in ('figural','analogi'):
            m['quiz']=dict(prompt='Dalam analogi gambar, arah diputar 90° dan jumlah bentuk bertambah satu pada pasangan pertama. Bagaimana menerapkan hubungan itu pada pasangan berikutnya?',options=['Menyalin hasil pasangan pertama persis.','Menerapkan kedua operasi pada gambar awal pasangan berikutnya.','Mengubah arah saja karena jumlah tidak pernah relevan.','Mengubah jumlah saja tanpa memeriksa orientasi.','Memilih opsi yang bentuknya paling rumit.'],answer=1,explanation='Operasi hubungan dipertahankan, bukan hasil tampilan. Kedua fitur harus diterapkan pada kondisi awal pasangan berikutnya.')
        target=(lesson_index+1)%5
        m['quiz']['options'][1],m['quiz']['options'][target]=m['quiz']['options'][target],m['quiz']['options'][1]
        if 'option_figures' in m['quiz']:m['quiz']['option_figures'][1],m['quiz']['option_figures'][target]=m['quiz']['option_figures'][target],m['quiz']['option_figures'][1]
        m['quiz']['answer']=target
        words=sum(len(s['text'].split()) for s in m['sections'])
        m['minutes']=max(12,round((words+sum(len(str(x).split()) for x in examples))/65))
        m['reading_words']=words
        materials.append(m)
    for name,data in [('tryouts_v2.json',bank),('materials_v2.json',materials)]:
        (CONTENT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Built {len(bank)} revised questions and {len(materials)} lessons; lesson word range '+str((min(m['reading_words'] for m in materials),max(m['reading_words'] for m in materials))))
    return bank,materials

if __name__=='__main__':build()
