import { useState, type FormEvent } from 'react';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { ArrowRight, BookOpen, Check, Eye, EyeOff, Sparkles } from 'lucide-react';
import { api, errorMessage } from './api';

export function Auth() {
  const [register, setRegister] = useState(false);
  const [showPassword, setShowPassword] = useState(false);
  const client = useQueryClient();
  const mutation = useMutation({
    mutationFn: async (form: FormData) => {
      const email = String(form.get('email'));
      const password = String(form.get('password'));
      return register
        ? api.register({ name: String(form.get('name')), email, password, password_confirmation: String(form.get('password_confirmation')) })
        : api.login({ email, password });
    },
    onSuccess: (account) => { client.setQueryData(['account'], account); },
  });

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    mutation.mutate(new FormData(event.currentTarget));
  }

  return <main className="auth-page">
    <section className="auth-story">
      <a className="brand" href="/"><span className="brand-icon"><BookOpen size={23} /></span><span>cpns<span className="brand-light">smart.</span></span></a>
      <div className="story-content">
        <span className="eyebrow"><Sparkles size={14} /> LANGKAH KECIL, MASA DEPAN BESAR</span>
        <h1>Persiapan terarah.<br />Mimpi semakin<br /><em>dekat.</em></h1>
        <p>Mulai perjalanan CPNS dari mengenali dirimu. Tetapkan tujuan, bangun kebiasaan, dan siapkan langkah belajarmu.</p>
        <div className="story-check"><Check size={17} /> Target belajar sesuai tujuanmu</div>
        <div className="story-check"><Check size={17} /> Profil dan waktu belajar personal</div>
        <div className="story-check"><Check size={17} /> Satu tempat untuk persiapanmu</div>
      </div>
      <span className="story-footer">CPNS Smart Learning · Bertumbuh setiap hari.</span>
      <div className="orbit orbit-one" /><div className="orbit orbit-two" />
    </section>
    <section className="auth-form-side">
      <div className="auth-form-wrap">
        <span className="pill">PERJALANANMU DIMULAI DI SINI</span>
        <h2>{register ? 'Mulai langkah pertamamu' : 'Senang melihatmu kembali'}</h2>
        <p className="muted">{register ? 'Buat akun untuk menyiapkan profil dan target belajarmu.' : 'Masuk dan lanjutkan perjalanan menuju tujuanmu.'}</p>
        <div className="auth-tabs" role="tablist" aria-label="Akun">
          <button role="tab" aria-selected={!register} className={!register ? 'active' : ''} onClick={() => { setRegister(false); mutation.reset(); }}>Masuk</button>
          <button role="tab" aria-selected={register} className={register ? 'active' : ''} onClick={() => { setRegister(true); mutation.reset(); }}>Buat akun</button>
        </div>
        <form key={String(register)} onSubmit={submit}>
          {register && <label>Nama lengkap<input name="name" autoComplete="name" placeholder="Nama panggilan juga boleh" maxLength={120} required /></label>}
          <label>Alamat email<input name="email" type="email" autoComplete="email" placeholder="nama@email.com" maxLength={255} required /></label>
          <label>Kata sandi<div className="password-field"><input name="password" type={showPassword ? 'text' : 'password'} autoComplete={register ? 'new-password' : 'current-password'} placeholder={register ? 'Minimal 8 karakter' : 'Masukkan kata sandi'} minLength={register ? 8 : undefined} required /><button type="button" aria-label={showPassword ? 'Sembunyikan kata sandi' : 'Tampilkan kata sandi'} onClick={() => setShowPassword(!showPassword)}>{showPassword ? <EyeOff size={18} /> : <Eye size={18} />}</button></div></label>
          {register && <label>Konfirmasi kata sandi<input name="password_confirmation" type="password" autoComplete="new-password" placeholder="Ulangi kata sandi" minLength={8} required /></label>}
          {mutation.isError && <div className="alert" role="alert">{errorMessage(mutation.error)}</div>}
          <button className="button primary full" disabled={mutation.isPending}>{mutation.isPending ? 'Memproses…' : register ? 'Buat akun saya' : 'Masuk ke ruang belajar'}<ArrowRight size={17} /></button>
        </form>
        <p className="auth-note">Belajar dengan tenang. Target belajarmu adalah langkah awal, bukan jaminan hasil seleksi.</p>
      </div>
      <span className="auth-bottom">Dibuat untuk setiap langkah persiapanmu.</span>
    </section>
  </main>;
}
