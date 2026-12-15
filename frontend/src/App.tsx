import { useState } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { ArrowUpRight, BarChart3, BookOpen, ChevronRight, GraduationCap, LayoutDashboard, Leaf, LogOut, Menu, Settings2, ShieldCheck, Users, X } from 'lucide-react';
import { api, errorMessage, isGuest } from './api';
import { Auth } from './Auth';
import { Dashboard } from './Dashboard';
import { ProfileForm } from './ProfileForm';
import { Participants } from './Participants';
import { Materials } from './Materials';
import { MaterialAnalysis } from './MaterialAnalysis';
import { Tryouts } from './Tryouts';

export default function App() {
  const client = useQueryClient();
  const query = useQuery({ queryKey: ['account'], queryFn: api.me });
  const [page, setPage] = useState<'dashboard' | 'profile' | 'participants' | 'materials' | 'analysis' | 'tryouts'>('dashboard');
  const [materialSlug,setMaterialSlug] = useState('');
  const [mobileOpen, setMobileOpen] = useState(false);
  const logout = useMutation({ mutationFn: api.logout, onSuccess: () => {
    client.removeQueries({ predicate: (item) => item.queryKey[0] !== 'account' });
    setPage('dashboard');
    void client.resetQueries({ queryKey: ['account'] });
  } });

  if (query.isPending) return <div className="loading-screen" role="status"><span className="brand-icon"><BookOpen size={25} /></span><div className="loader" /><p>Menyiapkan ruang belajarmu…</p></div>;
  if (query.isError) {
    if (isGuest(query.error)) return <Auth />;
    return <div className="loading-screen"><div className="empty-icon"><BookOpen size={28} /></div><h2>Ruang belajar belum terhubung</h2><p role="alert">{errorMessage(query.error)}</p><button className="button primary" onClick={() => void query.refetch()}>Coba hubungkan kembali</button></div>;
  }
  const account = query.data;
  const isParticipant = account.role === 'participant';
  const roleLabel = { participant: 'Peserta', mentor: 'Mentor', super_admin: 'Super Admin' }[account.role];
  const navigate = (next: typeof page) => { setPage(next); setMobileOpen(false); };
  const openMaterial = (slug: string) => {setMaterialSlug(slug);navigate('materials');};
  return <div className="app-shell">
    {mobileOpen && <button className="sidebar-overlay" aria-label="Tutup navigasi" onClick={() => setMobileOpen(false)} />}
    <aside className={`sidebar ${mobileOpen ? 'open' : ''}`}>
      <a className="brand" href="/"><span className="brand-icon"><BookOpen size={22} /></span><span>cpns<span className="brand-light">smart.</span></span></a>
      <button className="mobile-close icon-button" aria-label="Tutup navigasi" onClick={() => setMobileOpen(false)}><X size={20} /></button>
      <div className="workspace-label"><span className="workspace-icon"><GraduationCap size={18} /></span><div><strong>Ruang belajar</strong><span>Persiapan CPNS</span></div><ChevronRight size={15} /></div>
      <span className="nav-label">MENU UTAMA</span>
      <nav aria-label="Navigasi utama">
        <button className={page === 'dashboard' ? 'selected' : ''} onClick={() => navigate('dashboard')}><LayoutDashboard size={19} />Dashboard<span className="selected-dot" /></button>
        <button className={page === 'materials' ? 'selected' : ''} onClick={() => {setMaterialSlug('');navigate('materials');}}><BookOpen size={19}/>Materi belajar</button>
        <button className={page === 'analysis' ? 'selected' : ''} onClick={() => navigate('analysis')}><BarChart3 size={19}/>Analisis materi</button>
        {isParticipant && <button className={page === 'tryouts' ? 'selected' : ''} onClick={() => navigate('tryouts')}><GraduationCap size={19}/>Tryout CAT</button>}
        {isParticipant && <button className={page === 'profile' ? 'selected' : ''} onClick={() => navigate('profile')}><Settings2 size={19} />Profil & target</button>}
        {account.role === 'super_admin' && <button className={page === 'participants' ? 'selected' : ''} onClick={() => navigate('participants')}><Users size={19} />Manajemen peserta</button>}
      </nav>
      <div className="sidebar-note"><span className="nav-label">BELAJAR TERARAH</span><p>Pelajari materi, berlatih dalam sesi CAT, lalu baca pembahasan hasilmu.</p></div>
      <div className="sidebar-bottom"><div className="grow-card"><Leaf size={23} strokeWidth={1.5} /><strong>Pelan, tapi terus bertumbuh.</strong><p>Luangkan waktu untuk tujuan yang berarti.</p></div><div className="sidebar-account"><span className="avatar">{account.data.name.slice(0, 1).toUpperCase()}</span><div><strong>{account.data.name}</strong><span>{roleLabel}</span></div><button className="icon-button" title="Keluar" aria-label="Keluar dari akun" disabled={logout.isPending} onClick={() => logout.mutate()}><LogOut size={17} /></button></div></div>
    </aside>
    <div className="main-shell">
      <header className="topbar"><div className="breadcrumb"><button className="mobile-menu icon-button" aria-label="Buka navigasi" onClick={() => setMobileOpen(true)}><Menu size={21} /></button><span>Ruang belajar</span><ChevronRight size={13} /><strong>{page === 'profile' ? 'Profil & target' : page === 'participants' ? 'Peserta' : page === 'materials' ? 'Materi belajar' : page === 'analysis' ? 'Analisis materi' : page === 'tryouts' ? 'Tryout CAT' : 'Dashboard'}</strong></div><span className="topbar-status"><span />Siap untuk bertumbuh</span><span className="avatar small">{account.data.name.slice(0, 1).toUpperCase()}</span></header>
      <main className="page-content">
        {logout.isError && <div className="alert" role="alert">{errorMessage(logout.error)}</div>}
        {page === 'tryouts' && isParticipant ? <Tryouts userId={account.data.id}/> : page === 'materials' ? <Materials key={materialSlug} initialSlug={materialSlug}/> : page === 'analysis' ? <MaterialAnalysis isAdmin={account.role==='super_admin'} openMaterial={openMaterial}/> : page === 'profile' && isParticipant ? <ProfileForm profile={account.profile} onSaved={() => { if (!account.profile) navigate('dashboard'); }} /> : page === 'participants' && account.role === 'super_admin' ? <Participants /> : isParticipant ? <Dashboard account={account} openTryouts={() => navigate('tryouts')} openProfile={() => navigate('profile')} openMaterials={() => {setMaterialSlug('');navigate('materials');}} /> : <><div className="page-heading"><span className="eyebrow green">RUANG MONITORING</span><h1>Selamat datang, {account.data.name.split(' ')[0]}.</h1><p className="muted">Aksesmu: {roleLabel}.</p></div><section className="panel admin-welcome"><ShieldCheck size={38} strokeWidth={1.3} /><h2>Fondasi ruang monitoring siap.</h2><p>{account.role === 'super_admin' ? 'Lihat peserta yang sudah terdaftar melalui manajemen peserta.' : 'Monitoring peserta bimbingan tersedia setelah modul penugasan mentor dibangun.'}</p>{account.role === 'super_admin' && <button className="button primary" onClick={() => navigate('participants')}>Lihat peserta <ArrowUpRight size={17} /></button>}</section></>}
      </main>
      <footer className="footer"><span>© {new Date().getFullYear()} CPNS Smart Learning</span><span>Setiap langkah adalah kemajuan. <Leaf size={13} /></span></footer>
    </div>
  </div>;
}
