import { ArrowRight, BookOpen, CalendarDays, Check, Clock3, Flag, Leaf, Target, TrendingUp } from 'lucide-react';
import type { Account } from './types';

export function Dashboard({ account, openProfile, openMaterials, openTryouts }: { account: Account; openProfile: () => void; openMaterials: () => void; openTryouts: () => void }) {
  const profile = account.profile;
  const name = account.data.name.split(' ')[0];
  const date = new Intl.DateTimeFormat('id-ID', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date());
  return <>
    <div className="page-heading dashboard-heading"><div><span className="eyebrow green">RUANG BELAJARMU</span><h1>Selamat datang, {name} <span className="wave">✦</span></h1><p className="muted">Satu langkah hari ini, semakin dekat dengan tujuanmu.</p></div><span className="date"><CalendarDays size={16} />{date}</span></div>
    <section className="welcome-banner">
      <div><span className="eyebrow">PERJALANAN BESARMU DIMULAI</span><h2>{profile ? 'Tujuan sudah jelas.\nSaatnya membangun kebiasaan.' : 'Kenali titik awalmu.\nSusun tujuan yang berarti.'}</h2><p>{profile ? `${profile.target_institution} · ${profile.target_formation}` : 'Lengkapi profil agar persiapanmu punya arah dan ritme yang sesuai.'}</p><button className="button light" onClick={openProfile}>{profile ? 'Lihat target belajarku' : 'Lengkapi profil belajar'}<ArrowRight size={16} /></button></div>
      <div className="banner-art" aria-hidden="true"><div className="art-orbit" /><div className="art-orbit second" /><div className="art-card"><Target size={72} strokeWidth={1.1} /><span>LANGKAH PERTAMAMU</span><div className="art-line" /><div className="art-line short" /></div><span className="art-star">✦</span><span className="art-leaf"><Leaf size={34} /></span></div>
    </section>
    <section className="stat-grid" aria-label="Ringkasan target">
      <article className="panel stat"><span className="stat-icon"><Target size={19} /></span><span className="stat-label">Target nilai pribadi</span><strong>{profile?.target_score ?? '—'}<small> poin</small></strong><span className="stat-foot">{profile ? 'Sasaran belajar yang kamu tetapkan' : 'Tetapkan lewat profil belajar'}</span></article>
      <article className="panel stat"><span className="stat-icon amber"><Clock3 size={19} /></span><span className="stat-label">Waktu belajar harian</span><strong>{profile?.daily_study_minutes ?? '—'}<small> menit</small></strong><span className="stat-foot">Ruang yang kamu siapkan untuk tumbuh</span></article>
      <article className="panel stat"><span className="stat-icon violet"><Flag size={19} /></span><span className="stat-label">Perkiraan ujian</span><strong className="stat-date">{profile?.exam_date ? new Intl.DateTimeFormat('id-ID', { day: 'numeric', month: 'short', year: 'numeric' }).format(new Date(`${profile.exam_date}T00:00:00`)) : 'Belum diatur'}</strong><span className="stat-foot">Tanggal perkiraan pribadimu</span></article>
    </section>
    <div className="dashboard-columns">
      <section className="panel progress-panel"><div className="panel-heading"><div><h3>Latihan dalam ritme CAT</h3><p className="muted">Bangun fokus, lalu pelajari hasilnya.</p></div><TrendingUp size={20} className="muted" /></div><div className="empty-chart"><div className="empty-icon"><TrendingUp size={27} strokeWidth={1.5} /></div><h4>3 paket · 330 butir latihan</h4><p>Setiap paket berisi 110 soal TWK, TIU, dan TKP.<br />Buka riwayat untuk melihat hasil dan pembahasanmu.</p><button className="button primary" onClick={openTryouts}>Buka Tryout CAT <ArrowRight size={15}/></button></div></section>
      <section className="panel checklist"><div className="panel-heading"><div><h3>Langkah awalmu</h3><p className="muted">Bangun fondasi yang tepat.</p></div><BookOpen size={20} className="muted" /></div>
        <div className="checklist-item"><span className="check-dot done"><Check size={13} /></span><div><strong>Buat akun belajarmu</strong><span>Akunmu sudah siap digunakan</span></div><span className="small-tag">Selesai</span></div>
        <div className="checklist-item"><span className={`check-dot ${profile ? 'done' : ''}`}>{profile ? <Check size={13} /> : '2'}</span><div><strong>Kenali profil & tujuan</strong><span>Pilih target dan ritme belajarmu</span></div>{profile ? <span className="small-tag">Selesai</span> : <button className="text-button" onClick={openProfile}>Mulai <ArrowRight size={13} /></button>}</div>
        <div className="checklist-item"><span className="check-dot">3</span><div><strong>Baca & cek pemahaman</strong><span>21 materi TWK, TIU, dan TKP</span></div><button className="text-button" onClick={openMaterials}>Belajar <ArrowRight size={13}/></button></div>
        <div className="mini-note"><Leaf size={18} /><p>Tak perlu sempurna sejak awal.<br />Yang berarti adalah mulai melangkah.</p></div>
      </section>
    </div>
    <section className="panel ability-panel"><div className="panel-heading"><div><h3>Titik awal kemampuan</h3><p className="muted">Estimasi pribadi dari onboarding, belum merupakan hasil pengukuran latihan.</p></div><button className="text-button" onClick={openProfile}>Perbarui profil <ArrowRight size={14} /></button></div><div className="ability-grid">{(['twk', 'tiu', 'tkp'] as const).map((subject, index) => { const value = profile?.[`initial_${subject}`]; return <div className="ability" key={subject}><div><span className={`subject-dot subject-${index}`} /><strong>{subject.toUpperCase()}</strong><span className="ability-value">{value == null ? 'Belum diisi' : `${value}%`}</span></div><p>{['Wawasan Kebangsaan', 'Intelegensia Umum', 'Karakteristik Pribadi'][index]}</p><div className="progress-track"><div style={{ width: `${value ?? 0}%` }} /></div></div>; })}</div></section>
    <p className="dashboard-disclaimer">Target pribadi dan estimasi kemampuan tidak menjamin kelulusan. Ketentuan seleksi mengikuti pengumuman resmi periode terkait.</p>
  </>;
}
