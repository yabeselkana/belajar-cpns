import type { WorkedExample } from './types';
import { CellFigure,QuestionFigure } from './QuestionFigures';

export function WorkedExamples({examples}: {examples:WorkedExample[]|undefined}) {
  if(!examples?.length)return null;
  return <section className="worked-examples"><div className="page-heading"><span className="eyebrow green">DARI KONSEP KE PENYELESAIAN</span><h2>Contoh kasus dan pembahasan</h2><p className="muted">Kerjakan terlebih dahulu, lalu buka langkah penyelesaiannya. Contoh ini disusun untuk belajar, bukan soal asli ujian.</p></div>
    {examples.map((example,index)=><article className="panel worked-example" key={index}><span className="eyebrow green">CONTOH {index+1}</span><h3>{example.prompt}</h3><QuestionFigure question={example}/><ol className="worked-options" type="A">{example.options.map((o,i)=><li key={i}>{o.figure?<CellFigure cell={o.figure} label={o.text}/>:o.text}</li>)}</ol>
      <details><summary>Buka jawaban dan alasan</summary><div className="worked-solution"><strong>Jawaban: {example.answer}</strong><ol>{example.steps.map((step,i)=><li key={i}>{step}</li>)}</ol><p className="muted">Poin dan peringkat opsi TKP merupakan penilaian editorial.</p>{example.references.map(r=><a key={r.url} href={r.url} target="_blank" rel="noreferrer">{r.title} · {r.locator} ↗</a>)}</div></details>
    </article>)}
  </section>;
}
