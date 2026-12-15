import type { Figure, FigureCell } from './tryoutTypes';
import './tryouts.css';
import './learningRevision.css';

export function CellFigure({cell,label}: {cell:FigureCell;label:string}) {
  const count=Math.min(9,Math.max(1,cell.count));
  return <svg className="cat-cell" viewBox="0 0 110 80" role="img" aria-label={label}><title>{label}</title>{Array.from({length:count},(_,i)=>{
    const columns=count>3?3:count;
    const x=55+(i%columns-(columns-1)/2)*28;
    const y=40+(Math.floor(i/columns)-(Math.ceil(count/columns)-1)/2)*24;
    return <g key={i} transform={`translate(${x} ${y}) rotate(${cell.rotation})`} fill={cell.filled?'currentColor':'none'} stroke="currentColor" strokeWidth="1.7">
      {cell.symbol==='arrow'?<path d="M-3 10 H3 V0 H8 L0 -10 L-8 0 H-3 Z"/>:cell.symbol==='square'?<><rect x="-8" y="-8" width="16" height="16"/><circle data-orientation="corner" cx="-9" cy="-9" r="2.5" fill="currentColor" stroke="white" strokeWidth="1"/></>:<circle r="8"/>}
    </g>;
  })}</svg>;
}

export function QuestionFigure({question}: {question:{figure?: Figure | null}}) {
  if(!question.figure) return null;
  const {kind,cells}=question.figure;
  const columns=kind==='matrix3'?3:kind==='matrix'?2:cells.length;
  return <div className={`cat-figure ${kind}`} style={{gridTemplateColumns:`repeat(${columns}, minmax(0, 1fr))`}} aria-label={kind.startsWith('matrix')?'Matriks gambar, dibaca per baris':'Urutan gambar, dari kiri ke kanan'}>
    {cells.map((cell,index)=><div className="cat-figure-box" key={index}>{cell?<CellFigure cell={cell} label={`Gambar ${index+1}: ${cell.count} ${cell.symbol}, rotasi ${cell.rotation} derajat dari atas, ${cell.filled?'isi':'kosong'}`}/>:<span aria-label="Gambar yang harus dicari">?</span>}</div>)}
  </div>;
}
