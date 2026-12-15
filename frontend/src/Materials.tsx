import { useState, type FormEvent } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { ArrowLeft, ArrowRight, BookOpen, CheckCircle2, Clock3, ExternalLink, Info, Search } from 'lucide-react';
import { api, errorMessage } from './api';
import { WorkedExamples } from './WorkedExamples';
import { LearningSources } from './LearningSources';

export function Materials({ initialSlug }: {initialSlug?: string}) {
  const [slug, setSlug] = useState(initialSlug ?? '');
  const [subject, setSubject] = useState('');
  const [search, setSearch] = useState('');
  const [input, setInput] = useState('');
  const [page, setPage] = useState(1);
  const query = useQuery({ queryKey: ['materials', subject, search, page], queryFn: () => api.materials(subject, search, page) });
  function filter(event: FormEvent) { event.preventDefault(); setSearch(input); setPage(1); }
  if (slug) return <MaterialReader key={slug} slug={slug} back={() => setSlug('')} />;
  return <>
    <div className="page-heading"><span className="eyebrow green">PAHAMI, LALU LATIH CARA BERPIKIR</span><h1>Perpustakaan materi</h1><p className="muted">TWK, TIU, dan TKP — konsep yang jelas, contoh bertahap, serta cek pemahaman.</p></div>
    <div className="info-inline materials-notice"><Info size={18}/><div><strong>Edisi penalaran v2 · materi diperluas dan sumber lengkap.</strong><p>Baca penjelasan, kerjakan contoh bertahap, lalu buka naskah resmi pada rujukan. Modul LAN adalah bahan Latsar; AKM adalah bacaan numerasi umum. Keduanya tidak dilabeli soal asli SKD.</p></div></div>
    <LearningSources/>
    <div className="material-toolbar"><div className="subject-tabs" aria-label="Filter kategori">{[['','Semua materi'],['TWK','TWK'],['TIU','TIU'],['TKP','TKP']].map(([value,label]) => <button key={value} className={subject===value?'active':''} onClick={() => {setSubject(value);setPage(1);}}>{label}</button>)}</div><form className="material-search" onSubmit={filter}><Search size={16}/><input aria-label="Cari materi" value={input} onChange={event=>setInput(event.target.value)} placeholder="Cari judul materi…" maxLength={150}/><button className="text-button">Cari</button></form></div>
    {query.isPending ? <div className="panel loading-panel" role="status">Memuat materi…</div> : query.isError ? <div className="alert" role="alert">{errorMessage(query.error)} <button className="text-button" onClick={()=>void query.refetch()}>Coba lagi</button></div> : <>
      <p className="material-count">{query.data.total} materi tersedia{search && ` untuk “${search}”`}</p>
      <div className="material-grid">{query.data.data.map(material=><button key={material.id} className="panel material-card" onClick={()=>setSlug(material.slug)}><span className={`subject-badge badge-${material.subject.toLowerCase()}`}>{material.subject}</span><h3>{material.title}</h3><p>{material.summary}</p><div className="material-card-bottom"><span><Clock3 size={13}/>{material.minutes} menit</span><strong>Baca materi <ArrowRight size={15}/></strong></div></button>)}</div>
      {!query.data.data.length && <div className="panel empty-chart"><BookOpen size={30}/><h4>Materi tidak ditemukan</h4><p>Coba kata kunci lain atau pilih semua kategori.</p></div>}
      <div className="pagination"><button className="button outline" disabled={page<=1} onClick={()=>setPage(page-1)}>Sebelumnya</button><span>Halaman {query.data.current_page} dari {query.data.last_page}</span><button className="button outline" disabled={page>=query.data.last_page} onClick={()=>setPage(page+1)}>Berikutnya</button></div>
    </>}
  </>;
}

function MaterialReader({slug,back}:{slug:string;back:()=>void}) {
  const client=useQueryClient();
  const [selected,setSelected]=useState<number|null>(null);
  const query=useQuery({queryKey:['material',slug],queryFn:()=>api.material(slug)});
  const review=useMutation({mutationFn:(option:number)=>api.review(slug,option),onSuccess:()=>void client.invalidateQueries({queryKey:['material',slug]})});
  return <><button className="text-button back-button" onClick={back}><ArrowLeft size={15}/>Kembali ke materi</button>
    {query.isPending ? <div className="panel loading-panel" role="status">Membuka materi…</div> : query.isError ? <div className="alert" role="alert">{errorMessage(query.error)} <button className="text-button" onClick={()=>void query.refetch()}>Coba lagi</button></div> : <>
      <div className="page-heading"><span className="eyebrow green">{query.data.data.subject} · {query.data.data.minutes} MENIT BELAJAR</span><h1>{query.data.data.title}</h1><p className="muted">{query.data.data.summary}</p><p className="muted">Edisi {query.data.data.body.content_version} · {query.data.data.body.reading_words} kata penjelasan inti · 2 contoh pembahasan</p></div>
      <div className="reader-layout"><article className="panel lesson-body">{query.data.data.body.sections.map((section,index)=><section key={section.title}><span className="lesson-number">{String(index+1).padStart(2,"0")}</span><h2>{section.title}</h2><p>{section.text}</p></section>)}<section className="mistakes-box"><h3>Kesalahan yang perlu dihindari</h3><ul>{query.data.data.body.mistakes.map(item=><li key={item}>{item}</li>)}</ul></section></article>
      <aside className="panel lesson-references"><BookOpen size={22}/><h3>Bacaan sumber lengkap</h3><p>Cakupan acuan: {query.data.data.body.scope_years.join(', ')}. Periksa pengumuman resmi untuk periode seleksimu.</p>{query.data.data.body.references.map(reference=><a key={reference.url} href={reference.url} target="_blank" rel="noreferrer"><span><strong>{reference.title}</strong><small>{reference.year ? 'Edisi '+reference.year+' · ' : ''}{reference.locator}</small><small>{reference.note}</small></span><ExternalLink size={13}/></a>)}<div className="info-inline"><Info size={15}/><span>{query.data.data.body.review_status}. Ringkasan dan cek pemahaman ini merupakan bahan ajar orisinal.</span></div></aside></div>
      <WorkedExamples examples={query.data.data.body.worked_examples}/>{query.data.review_outdated&&<div className="info-inline materials-notice">Materi dan cek pemahaman telah diperbarui. Hasil cek edisi lama disimpan, tetapi tidak dianggap hasil edisi ini. Silakan kerjakan ulang.</div>}<section className="panel lesson-quiz"><span className="eyebrow green">BERHENTI SEJENAK, UJI PEMAHAMANMU</span><h2>Cek pemahaman</h2><p className="quiz-caption">Contoh belajar, bukan soal asli CPNS. Tidak menggunakan bobot resmi TKP.</p><h3>{query.data.data.body.quiz.prompt}</h3><fieldset disabled={review.isPending}><legend className="sr-only">Pilih satu jawaban</legend>{query.data.data.body.quiz.options.map((option,index)=><label className={`quiz-option ${selected===index?'chosen':''}`} key={option}><input type="radio" name="answer" checked={selected===index} onChange={()=>{setSelected(index);review.reset();}}/><span className="option-letter">{String.fromCharCode(65+index)}</span><span>{option}</span></label>)}</fieldset>
        <button className="button primary" disabled={selected===null||review.isPending} onClick={()=>selected!==null&&review.mutate(selected)}>{review.isPending?'Memeriksa…':'Periksa jawaban'}<ArrowRight size={16}/></button>
        {review.isError&&<div className="alert" role="alert">{errorMessage(review.error)}</div>}
        {review.data&&<div className={`review-result ${review.data.data.is_correct?'correct':'incorrect'}`} role="status"><h3>{review.data.data.is_correct?<CheckCircle2 size={18}/>:<Info size={18}/>} {review.data.data.is_correct?'Pemahamanmu tepat.':'Mari pelajari alasannya.'}</h3><p>Jawaban: {String.fromCharCode(65+review.data.data.answer)}. {review.data.data.explanation}</p><small>Hasil tersimpan. Satu soal belum cukup untuk menyimpulkan penguasaan topik.</small></div>}
        {!review.data&&query.data.review&&<p className="saved-review">Cek terakhir tersimpan: {query.data.review.is_correct?'jawaban tepat':'perlu ditinjau kembali'}. Kamu boleh mencoba lagi.</p>}
      </section>
    </>}
  </>;
}
