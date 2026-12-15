import { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Users } from 'lucide-react';
import { api, errorMessage } from './api';

export function Participants() {
  const [page, setPage] = useState(1);
  const query = useQuery({ queryKey: ['participants', page], queryFn: () => api.participants(page) });
  return <><div className="page-heading"><span className="eyebrow green">ADMINISTRASI</span><h1>Peserta belajar</h1><p className="muted">Daftar akun peserta yang benar-benar terdaftar.</p></div><section className="panel table-panel">
    {query.isPending ? <p role="status">Memuat peserta…</p> : query.isError ? <div className="alert" role="alert">{errorMessage(query.error)} <button className="text-button" onClick={() => void query.refetch()}>Coba lagi</button></div> : <>
      <div className="panel-heading"><h3><Users size={18} /> Semua peserta</h3><span className="status-tag">{query.data.total} akun</span></div>
      {query.data.data.length ? <div className="table-scroll"><table><thead><tr><th>Nama peserta</th><th>Email</th><th>Peran</th></tr></thead><tbody>{query.data.data.map(user => <tr key={user.id}><td>{user.name}</td><td>{user.email}</td><td><span className="small-tag">Peserta</span></td></tr>)}</tbody></table></div> : <div className="empty-chart"><Users size={30} /><h4>Belum ada peserta</h4><p>Peserta akan muncul setelah mendaftar.</p></div>}
      <div className="pagination"><button className="button outline" disabled={page <= 1} onClick={() => setPage(page - 1)}>Sebelumnya</button><span>{query.data.current_page} / {query.data.last_page}</span><button className="button outline" disabled={page >= query.data.last_page} onClick={() => setPage(page + 1)}>Berikutnya</button></div>
    </>}
  </section></>;
}
