import { useEffect, useRef, useState } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { ArrowLeft, ArrowRight, CheckCircle2, Clock3, Flag, RotateCcw, ShieldCheck } from 'lucide-react';
import { api, errorMessage } from './api';
import type { CatAnswer, CatQuestion, CatSession } from './tryoutTypes';
import {CellFigure,QuestionFigure} from './QuestionFigures';
import './tryouts.css';

const categoryNames: Record<string,string> = {general:'Umum',cumlaude:'Cumlaude',diaspora:'Diaspora',disability:'Disabilitas',papua:'Putra/putri Papua',athlete:'Olahragawan berprestasi'};

export function Tryouts({userId}: {userId: number}) {
  const storage = `cpns-cat-${userId}`;
  const [id,setId] = useState<number | null>(() => { const v=Number(localStorage.getItem(storage));return Number.isSafeInteger(v)&&v>0?v:null; });
  const catalogue=useQuery({queryKey:['tryouts'],queryFn:api.tryouts});
  const [category,setCategory]=useState('general');
  const [accommodation,setAccommodation]=useState(false);
  const [acknowledge,setAcknowledge]=useState(false);
  const client=useQueryClient();
  const open=(next:number)=>{localStorage.setItem(storage,String(next));setId(next);};
  const start=useMutation({mutationFn:api.startCat,onSuccess:response=>{
    client.setQueryData(['cat',response.data.id],response);open(response.data.id);
    void client.invalidateQueries({queryKey:['tryouts']});
  }});
  if(id) return <CatAttempt id={id} onBack={()=>{setId(null);localStorage.removeItem(storage);void catalogue.refetch();}} />;
  if(catalogue.isPending) return <div className="panel loading-panel" role="status">Menyiapkan paket CAT…</div>;
  if(catalogue.isError) return <div className="alert" role="alert">{errorMessage(catalogue.error)} <button className="text-button" onClick={()=>void catalogue.refetch()}>Coba lagi</button></div>;
  const {policy,bank,history}=catalogue.data;
  return <>
    <div className="page-heading"><span className="eyebrow green">SIMULASI SKD · ACUAN {policy.year}</span><h1>Latihan dengan ritme CAT.</h1><p className="muted">110 soal. Satu kesempatan fokus. Pelajari kembali setiap keputusanmu.</p></div>
    <section className="cat-hero"><div><ShieldCheck size={27}/><h2>TWK 30 · TIU 35 · TKP 45</h2><p>100 menit · Maksimum 550 poin</p><a href={policy.source_url} target="_blank" rel="noreferrer">Acuan: {policy.source_title} ↗</a></div><div className="cat-score-guide"><p><strong>TWK & TIU</strong> Benar 5 · Salah/kosong 0</p><p><strong>TKP</strong> Opsi 1–5 · Kosong 0</p><p><strong>Ambang umum</strong> TWK 65 · TIU 80 · TKP 166</p></div></section>
    <section className="panel cat-disclosure"><h3>Edisi penalaran v2 · Kenali dasar latihannya</h3><p>{policy.notice}</p><p>{policy.variants}</p><p>{policy.evidence}</p><details><summary>Cakupan dan batas analisis</summary><p>TWK melatih Pancasila, konstitusi, nasionalisme, integritas, bela negara, keragaman, sejarah, dan bahasa. TIU mencakup silogisme, induksi, analitis, numerik serta figural serial, analogi, dan matriks. TKP mencakup enam ranah sesuai acuan resmi. Edisi penalaran v2 memperdalam kasus, hitung bertahap, logika bersyarat, serta gambar multiatribut. Target latihan menengah–lanjut ini belum dikalibrasi secara empiris. Belum tersedia data untuk memprediksi soal atau menyetarakan skor dengan ujian sebenarnya.</p><p>TKP dirangking secara editorial menurut hak, keselamatan, kepatuhan, akuntabilitas, inisiatif dan koordinasi. Rubriknya dapat dipelajari setelah sesi selesai.</p></details></section>
    <section className="panel cat-settings"><div className="form-grid"><label>Kategori pembanding<select value={category} onChange={e=>setCategory(e.target.value)}>{Object.entries(categoryNames).map(([key,label])=><option key={key} value={key}>{label}</option>)}</select></label><label>Waktu latihan<select value={String(accommodation)} onChange={e=>setAccommodation(e.target.value==='true')}><option value="false">100 menit · standar</option><option value="true">130 menit · mode akomodasi netra</option></select></label></div><p className="muted">{policy.accommodation_notice}</p><p className="muted">Kategori hanya mengubah pembanding hasil. Pilihan ini tidak menentukan kelayakan formasi. Cumlaude/diaspora: total 311 dan TIU 85; disabilitas/Papua: total 286 dan TIU 60. Kategori olahragawan memerlukan kelompok pembanding.</p><label className="checkbox-label cat-ack"><input type="checkbox" checked={acknowledge} onChange={e=>setAcknowledge(e.target.checked)}/>Saya memahami bahwa soal dan bobot opsi TKP adalah latihan editorial, bukan prediksi atau penilaian resmi BKN.</label></section>
    {start.isError&&<div className="alert" role="alert">{errorMessage(start.error)}</div>}
    <div className="material-grid">{bank.packages.map(pack=><article className="panel cat-package" key={pack.index}><span className="eyebrow green">110 SOAL · {accommodation?130:100} MENIT</span><h2>{pack.title}</h2><span className="subject-badge">Penalaran v2 · Aplikasi & analisis</span><p className="muted">30 TWK · 35 TIU · 45 TKP<br/>Soal orisinal · Pembahasan setelah selesai</p><button className="button primary" disabled={!acknowledge||start.isPending} onClick={()=>start.mutate({package_index:pack.index,category,accommodation,acknowledge_rubric:acknowledge})}>{start.isPending?'Menyiapkan…':'Mulai / lanjutkan sesi aktif'}<ArrowRight size={16}/></button></article>)}</div>
    <section className="panel cat-history"><h2>Riwayat latihanmu</h2><p className="muted">{history.total} sesi · Menampilkan maksimal 20 sesi terbaru. Satu sesi aktif per peserta; waktu tetap berjalan saat meninggalkan halaman.</p>{history.data.length===0?<p className="muted">Belum ada sesi. Pilih paket untuk mulai.</p>:history.data.map(s=><button key={s.id} className="cat-history-row" onClick={()=>open(s.id)}><span><strong>Paket {String(s.package_index+1).padStart(2,'0')}</strong><small>{new Date(s.started_at).toLocaleString('id-ID')}</small></span><span>{s.status==='active'?'Buka sesi':'Lihat hasil'} <ArrowRight size={14}/></span></button>)}</section>
  </>;
}

function CatAttempt({id,onBack}: {id:number;onBack:()=>void}) {
  const client=useQueryClient();
  const query=useQuery({queryKey:['cat',id],queryFn:()=>api.cat(id),refetchInterval:q=>q.state.data?.data.status==='completed'?false:30000,refetchOnWindowFocus:true});
  const [position,setPosition]=useState(1);
  const [confirm,setConfirm]=useState(false);
  const [remaining,setRemaining]=useState<number | null>(null);
  const expirySent=useRef(false);
  const [reviewSubject,setReviewSubject]=useState('ALL');
  const submit=useMutation({mutationFn:()=>api.submitCat(id),onSuccess:response=>{client.setQueryData(['cat',id],response);setConfirm(false);void client.invalidateQueries({queryKey:['tryouts']});}});
  const save=useMutation({mutationFn:({position,selected,flagged}:{position:number;selected:number|null;flagged:boolean})=>api.saveCat(id,position,selected,flagged),onSuccess:(_response,variables)=>{
    client.setQueryData<{data:CatSession}>(['cat',id],old=>{
      if(!old) return old;
      const answers=old.data.answers.filter(a=>a.position!==variables.position);
      answers.push({position:variables.position,selected_option:variables.selected,flagged:variables.flagged});
      return {data:{...old.data,answers}};
    });
  },onError:()=>{void query.refetch();}});
  const session=query.data?.data;
  useEffect(()=>{
    if(!session) return;
    const received=performance.now();
    const update=()=>setRemaining(Math.max(0,session.remaining_seconds-Math.floor((performance.now()-received)/1000)));
    update();const interval=window.setInterval(update,500);return()=>window.clearInterval(interval);
  },[session?.server_now,session?.remaining_seconds,session?.status]);
  useEffect(()=>{
    if(remaining===0&&session?.status==='active'&&!expirySent.current&&!submit.isPending){expirySent.current=true;submit.mutate();}
  },[remaining,session?.status,submit.isPending]);
  const back=<button className="text-button back-button" onClick={onBack}><ArrowLeft size={15}/>Kembali ke daftar paket</button>;
  if(query.isPending) return <div className="panel loading-panel" role="status">Memulihkan sesi CAT…</div>;
  if(query.isError) return <>{back}<div className="alert" role="alert">{errorMessage(query.error)} <button className="text-button" onClick={()=>void query.refetch()}>Coba lagi</button></div></>;
  if(!session) return null;
  const answered=session.answers.filter(a=>a.selected_option!==null).length;
  if(session.status==='completed'&&session.result) {
    const result=session.result;
    return <>{back}<div className="page-heading"><span className="eyebrow green">HASIL LATIHAN · PAKET {session.package_index+1}</span><h1>Selesai. Sekarang pahami polanya.</h1><p className="muted">Skor ini menggunakan bobot TKP editorial dan tidak setara dengan hasil CAT BKN.</p></div><section className="cat-result-banner"><div><span>Total latihan</span><strong>{result.total}<small> / 550</small></strong></div><div><h3>{result.meets_reference===null?'Pembanding kategori belum tersedia':result.meets_reference?'Mencapai acuan ambang latihan':'Belum mencapai acuan ambang latihan'}</h3><p>{categoryNames[result.category]} · {Object.entries(result.thresholds).map(([k,v])=>`${k}: ${v}`).join(' · ')}</p></div></section><div className="analysis-stats">{[['TWK',150],['TIU',175],['TKP',225]].map(([s,max])=><article className="panel" key={s}><span>{s}</span><strong>{result.scores[s]} <small>/ {max}</small></strong></article>)}</div><section className="panel cat-disclosure"><h3>{result.answered} terjawab · {result.unanswered} kosong</h3><p>{result.best_answers} jawaban berbobot 5 · {result.partial_tkp} jawaban TKP berbobot 1–4 · {result.wrong_twk_tiu} jawaban TWK/TIU salah</p><p>{result.notice}</p><p>{session.policy.notice}</p></section><section className="panel cat-history"><h2>Prioritas belajar dari sesi ini</h2><p className="muted">Lima rasio poin terendah. Sampel per topik kecil; ini petunjuk latihan, bukan prediksi ujian.</p>{result.topic_scores.slice(0,5).map(t=><div className="cat-topic" key={t.topic}><span>{t.topic}</span><strong>{t.earned}/{t.maximum}</strong></div>)}</section><div className="material-toolbar"><h2>Pembahasan semua soal</h2><label>Filter bagian<select value={reviewSubject} onChange={e=>setReviewSubject(e.target.value)}>{['ALL','TWK','TIU','TKP'].map(s=><option key={s} value={s}>{s==='ALL'?'Semua bagian':s}</option>)}</select></label></div><div className="cat-reviews">{session.questions.filter(q=>reviewSubject==='ALL'||q.subject===reviewSubject).map(q=><QuestionReview key={q.position} question={q} answer={session.answers.find(a=>a.position===q.position)}/>)}</div></>;
  }
  const q=session.questions[position-1];
  const answer=session.answers.find(a=>a.position===position);
  const selected=answer?.selected_option??null;
  const locked=save.isPending||submit.isPending||remaining===0;
  const persist=(next:number|null,flagged=answer?.flagged??false)=>save.mutate({position,selected:next,flagged});
  const clock=remaining===null?'…':`${String(Math.floor(remaining/60)).padStart(2,'0')}:${String(remaining%60).padStart(2,'0')}`;
  return <>{back}<div className="cat-exam-header"><div><span className="eyebrow green">PAKET {session.package_index+1} · SIMULASI CAT</span><h1>Satu soal, satu langkah.</h1><span className="subject-badge">{session.policy.content_version==="reasoning-v2"?"Edisi penalaran v2":"Sesi edisi fondasi sebelumnya"}</span><p className="muted">Pilihan dan tanda ragu langsung disimpan ke server. Waktu tidak berhenti saat keluar.</p></div><div className={`cat-timer ${remaining!==null&&remaining<300?'urgent':''}`}><Clock3 size={21}/><span aria-label={`Sisa waktu ${clock}`}>{clock}</span><small>{session.duration_minutes} menit</small></div></div>
    {(save.isError||submit.isError)&&<div className="alert" role="alert">{errorMessage(save.error??submit.error)} {remaining===0&&<button className="text-button" disabled={submit.isPending} onClick={()=>submit.mutate()}>Ambil hasil / coba selesaikan</button>}</div>}
    {remaining===0&&<div className="success" role="status">Waktu habis. Mengambil hasil dari server… <button className="text-button" onClick={()=>void query.refetch()}>Periksa hasil</button></div>}
    <div className="cat-layout"><section className="panel cat-question"><div className="cat-question-heading"><span className={`subject-badge badge-${q.subject.toLowerCase()}`}>{q.subject}</span><span>{q.topic}</span><strong>Soal {position} / 110</strong></div><h2>{q.prompt}</h2><QuestionFigure question={q}/><fieldset disabled={locked}><legend className="sr-only">Pilih jawaban soal {position}</legend>{q.options.map((option,index)=><label className={`quiz-option ${selected===index?'chosen':''}`} key={index}><input type="radio" name={`cat-${id}-${position}`} checked={selected===index} onChange={()=>persist(index)}/><span className="option-letter">{'ABCDE'[index]}</span><span>{option.figure?<CellFigure cell={option.figure} label={`${option.text}, opsi ${'ABCDE'[index]}`}/>:option.text}</span></label>)}</fieldset><div className="cat-save-status" role="status">{save.isPending?'Menyimpan pilihan…':save.isError?'Penyimpanan gagal. Pilih kembali jawaban untuk mencoba lagi.':selected!==null?'Jawaban tersimpan di server.':'Belum ada jawaban tersimpan.'}</div><div className="cat-tools"><button className="button outline" disabled={locked} onClick={()=>persist(selected,!answer?.flagged)}><Flag size={15}/>{answer?.flagged?'Hapus tanda ragu':'Tandai ragu'}</button><button className="text-button" disabled={locked||selected===null} onClick={()=>persist(null)}><RotateCcw size={14}/>Kosongkan jawaban</button></div><div className="cat-question-actions"><button className="button outline" disabled={locked||position===1} onClick={()=>setPosition(position-1)}><ArrowLeft size={15}/>Sebelumnya</button><button className="button primary" disabled={locked} onClick={()=>position<110?setPosition(position+1):setConfirm(true)}>{position<110?'Berikutnya':'Selesaikan'}<ArrowRight size={15}/></button></div></section>
    <aside className="panel cat-navigation"><h3>Navigasi soal</h3><p>{answered} terjawab · {110-answered} kosong</p><div className="cat-progress"><span style={{width:`${answered/110*100}%`}}/></div>{['TWK','TIU','TKP'].map(subject=><div key={subject}><h4>{subject}</h4><div className="cat-number-grid">{session.questions.filter(item=>item.subject===subject).map(item=>{const a=session.answers.find(v=>v.position===item.position);return <button key={item.position} aria-current={position===item.position?'step':undefined} aria-label={`Soal ${item.position}, ${a?.selected_option!=null?'terjawab':'kosong'}${a?.flagged?', ditandai ragu':''}`} disabled={locked} className={`${a?.selected_option!=null?'answered':''} ${a?.flagged?'flagged':''} ${position===item.position?'current':''}`} onClick={()=>setPosition(item.position)}>{item.position}</button>;})}</div></div>)}<div className="cat-legend"><span>Hijau: terjawab</span><span>Kuning: ragu</span><span>Garis tebal: soal aktif</span></div><button className="button primary full" disabled={locked} onClick={()=>setConfirm(true)}><CheckCircle2 size={16}/>Selesaikan sesi</button><p className="cat-editorial">Soal orisinal. Kunci dan rubrik TKP tersedia setelah selesai.</p></aside></div>
    {confirm&&<div className="cat-modal-backdrop"><section className="panel cat-modal" role="dialog" aria-modal="true" aria-labelledby="finish-title"><h2 id="finish-title">Selesaikan latihan?</h2><p>{answered} jawaban tersimpan. Masih ada <strong>{110-answered} soal kosong</strong> dan {session.answers.filter(a=>a.flagged).length} tanda ragu. Setelah selesai, jawaban tidak dapat diubah.</p><div className="cat-tools"><button className="button outline" disabled={submit.isPending} onClick={()=>setConfirm(false)}>Periksa kembali</button><button className="button primary" autoFocus disabled={locked} onClick={()=>submit.mutate()}>{submit.isPending?'Menghitung…':'Ya, selesaikan'}</button></div></section></div>}
  </>;
}

function QuestionReview({question:q,answer}: {question:CatQuestion;answer:CatAnswer|undefined}) {
  const selected=answer?.selected_option??null;
  return <article className="panel cat-review"><span className="subject-badge">{q.subject} · {q.position} · {q.topic}</span><h3>{q.prompt}</h3><QuestionFigure question={q}/><p className="muted">{selected===null?'Tidak dijawab':`Jawabanmu: ${'ABCDE'[selected]} · ${q.options[selected].points} poin`}{q.subject==='TKP'?' · Bobot editorial':''}</p><div className="cat-review-options">{q.options.map((o,i)=><div key={i} className={`${selected===i?'chosen':''} ${o.points===5?'best':''}`}><strong>{'ABCDE'[i]} · {o.points} poin {selected===i?'· Pilihanmu':''}</strong>{o.figure?<CellFigure cell={o.figure} label={o.text}/>:<p>{o.text}</p>}<small>{o.explanation}</small></div>)}</div><p className="cat-explanation">{q.explanation}</p>{q.references&&<details className="cat-source-details"><summary>Rujukan konsep dan dasar pembahasan</summary>{q.references.map(r=><p key={r.url}><a href={r.url} target="_blank" rel="noreferrer">{r.title} ↗</a><small>{r.locator}. {r.note}</small></p>)}</details>}</article>;
}
