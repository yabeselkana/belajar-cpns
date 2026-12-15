import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState, type FormEvent } from 'react';
import { ArrowRight, CheckCircle2, Info, Target } from 'lucide-react';
import { api, errorMessage } from './api';
import type { Account, Profile } from './types';

export function ProfileForm({ profile, onSaved }: { profile: Profile | null; onSaved: () => void }) {
  const client = useQueryClient();
  const [saved, setSaved] = useState(false);
  const mutation = useMutation({
    mutationFn: api.saveProfile,
    onSuccess: ({ data }) => {
      client.setQueryData<Account>(['account'], (account) => account ? { ...account, profile: data } : account);
      setSaved(true);
      onSaved();
    },
  });
  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSaved(false);
    const form = new FormData(event.currentTarget);
    const text = (name: string) => String(form.get(name) ?? '').trim();
    const optionalNumber = (name: string) => text(name) === '' ? null : Number(text(name));
    mutation.mutate({
      education: text('education'), major: text('major'), target_institution: text('target_institution'),
      target_formation: text('target_formation'), exam_type: 'SKD CPNS', target_score: Number(text('target_score')),
      daily_study_minutes: Number(text('daily_study_minutes')), exam_date: text('exam_date') || null,
      initial_twk: optionalNumber('initial_twk'), initial_tiu: optionalNumber('initial_tiu'), initial_tkp: optionalNumber('initial_tkp'),
    });
  }

  return <div className="profile-layout">
    <div>
      <div className="page-heading"><span className="eyebrow green">KENALI TUJUANMU</span><h1>{profile ? 'Profil & target belajar' : 'Setiap perjalanan punya titik awal.'}</h1><p className="muted">Ceritakan tujuan dan waktu yang bisa kamu luangkan. Kamu bisa mengubahnya kapan saja.</p></div>
      <form className="panel profile-form" onSubmit={submit}>
        <div className="section-title"><span className="number-badge">01</span><h3>Latar belakangmu</h3></div>
        <div className="form-grid">
          <label>Pendidikan terakhir<select name="education" defaultValue={profile?.education ?? ''} required><option value="" disabled>Pilih pendidikan</option>{['SMA/SMK', 'D1', 'D2', 'D3', 'D4', 'S1', 'S2', 'S3'].map(value => <option key={value}>{value}</option>)}</select></label>
          <label>Jurusan<input name="major" placeholder="Contoh: Administrasi Publik" defaultValue={profile?.major} maxLength={180} required /></label>
        </div>
        <div className="section-title"><span className="number-badge">02</span><h3>Tujuan yang ingin kamu capai</h3></div>
        <div className="form-grid">
          <label>Instansi tujuan<input name="target_institution" placeholder="Tulis instansi pilihanmu" defaultValue={profile?.target_institution} maxLength={200} required /></label>
          <label>Formasi yang diinginkan<input name="target_formation" placeholder="Tulis formasi pilihanmu" defaultValue={profile?.target_formation} maxLength={200} required /></label>
          <label>Target nilai pribadi<input name="target_score" type="number" min={1} max={1000} placeholder="Contoh: 430" defaultValue={profile?.target_score} required /><span className="field-note">Sasaran belajar pribadi, bukan ambang resmi seleksi.</span></label>
          <label>Perkiraan tanggal ujian <span className="optional">opsional</span><input name="exam_date" type="date" defaultValue={profile?.exam_date ?? ''} /></label>
        </div>
        <div className="section-title"><span className="number-badge">03</span><h3>Ritme belajarmu</h3></div>
        <label className="time-field">Waktu belajar setiap hari<div className="input-suffix"><input name="daily_study_minutes" type="number" min={5} max={480} placeholder="60" defaultValue={profile?.daily_study_minutes} required /><span>menit / hari</span></div></label>
        <p className="form-caption">Estimasi penguasaan awal <span className="optional">opsional · 0–100%</span></p>
        <div className="form-grid three">{(['twk', 'tiu', 'tkp'] as const).map(subject => <label key={subject}>{subject.toUpperCase()}<div className="input-suffix"><input name={`initial_${subject}`} type="number" min={0} max={100} placeholder="Belum tahu" defaultValue={profile?.[`initial_${subject}`] ?? ''} /><span>%</span></div></label>)}</div>
        <div className="info-inline"><Info size={17} /><span>Estimasi ini berasal dari penilaianmu sendiri. Penguasaan terukur baru dapat dinilai setelah ada hasil latihan yang cukup.</span></div>
        {mutation.isError && <div className="alert" role="alert">{errorMessage(mutation.error)}</div>}
        {saved && <div className="success" role="status"><CheckCircle2 size={17} /> Profil berhasil disimpan.</div>}
        <div className="form-actions"><span className="muted">Langkah kecil yang berarti.</span><button className="button primary" disabled={mutation.isPending}>{mutation.isPending ? 'Menyimpan…' : profile ? 'Simpan perubahan' : 'Simpan & lihat dashboard'}<ArrowRight size={17} /></button></div>
      </form>
    </div>
    <aside className="profile-aside"><div className="target-art"><Target size={66} strokeWidth={1} /></div><span className="eyebrow green">MULAI DARI YANG REALISTIS</span><h3>Konsistensi lebih berarti daripada terburu-buru.</h3><p>Pilih waktu belajar yang benar-benar bisa kamu jaga. Targetmu dapat disesuaikan seiring perjalanan.</p><div className="aside-divider" /><p>Data instansi dan formasi di sini merupakan pilihan pribadi. Selalu cocokkan persyaratan dengan pengumuman resmi.</p></aside>
  </div>;
}
