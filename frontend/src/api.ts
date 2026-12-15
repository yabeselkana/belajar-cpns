import axios from 'axios';
import type { CatSession, StartCat, TryoutCatalogue } from './tryoutTypes';
import type { Account, ApiError, Profile, ProfileInput, ParticipantPage, MaterialPage, MaterialDetail, MaterialReview, ReviewResult, MaterialAnalysis, HistoricalImport } from './types';

export const http = axios.create({
  baseURL: '/api/v1',
  headers: { Accept: 'application/json' },
  withCredentials: true,
  withXSRFToken: true,
  timeout: 15000,
});

export const api = {
  tryouts: async () => (await http.get<TryoutCatalogue>('/tryouts')).data,
  startCat: async (input: StartCat) => (await http.post<{data: CatSession}>('/practice-sessions', input)).data,
  cat: async (id: number) => (await http.get<{data: CatSession}>(`/practice-sessions/${id}`)).data,
  saveCat: async (id: number, position: number, selected_option: number | null, flagged: boolean) => (await http.put(`/practice-sessions/${id}/answers/${position}`, {selected_option, flagged})).data,
  submitCat: async (id: number) => (await http.post<{data: CatSession}>(`/practice-sessions/${id}/submission`)).data,
  me: async () => (await http.get<Account>('/me')).data,
  csrf: async () => { await http.get('/csrf-cookie'); },
  login: async (input: { email: string; password: string }) => {
    await api.csrf();
    return (await http.post<Account>('/login', input)).data;
  },
  register: async (input: { name: string; email: string; password: string; password_confirmation: string }) => {
    await api.csrf();
    return (await http.post<Account>('/register', input)).data;
  },
  logout: async () => { await http.post('/logout'); },
  saveProfile: async (input: ProfileInput) => (await http.put<{ data: Profile }>('/profile', input)).data,
  participants: async (page: number) => (await http.get<ParticipantPage>('/admin/participants', { params: { page } })).data,
  materials: async (subject: string, search: string, page: number) => (await http.get<MaterialPage>('/materials', { params: {subject, search, page} })).data,
  material: async (slug: string) => (await http.get<{data: MaterialDetail; review: MaterialReview | null; review_outdated: boolean}>(`/materials/${encodeURIComponent(slug)}`)).data,
  review: async (slug: string, selected_option: number) => (await http.post<{data: ReviewResult}>(`/materials/${encodeURIComponent(slug)}/review`, {selected_option})).data,
  materialAnalysis: async () => (await http.get<MaterialAnalysis>('/material-analysis')).data,
  importHistorical: async (input: HistoricalImport) => (await http.post('/admin/historical-questions', input)).data,
};

export function isGuest(error: unknown) {
  return axios.isAxiosError(error) && error.response?.status === 401;
}

export function errorMessage(error: unknown): string {
  if (!axios.isAxiosError<ApiError>(error)) return 'Terjadi kesalahan. Silakan coba kembali.';
  if (!error.response) return 'Server belum dapat dihubungi. Periksa koneksi lalu coba lagi.';
  if (error.response.status === 429) return 'Terlalu banyak percobaan. Tunggu sebentar lalu coba lagi.';
  if (error.response.headers['x-csrf-error']) return 'Sesi formulir kedaluwarsa. Muat ulang halaman lalu coba lagi.';
  return Object.values(error.response.data.errors ?? {})[0]?.[0]
    ?? error.response.data.message ?? 'Permintaan belum berhasil. Silakan coba lagi.';
}
