export type Role = 'participant' | 'mentor' | 'super_admin';

export interface User {
  id: number;
  name: string;
  email: string;
  role_id: number;
}

export interface Profile {
  id: number;
  user_id: number;
  education: string;
  major: string;
  target_institution: string;
  target_formation: string;
  exam_type: string;
  target_score: number;
  daily_study_minutes: number;
  exam_date: string | null;
  initial_twk: number | null;
  initial_tiu: number | null;
  initial_tkp: number | null;
  onboarding_completed_at: string;
}

export interface Account {
  data: User;
  role: Role;
  profile: Profile | null;
}

export type ProfileInput = Omit<Profile, 'id' | 'user_id' | 'onboarding_completed_at'>;
export interface ApiError { message?: string; errors?: Record<string, string[]> }
export interface ParticipantPage { data: User[]; current_page: number; last_page: number; total: number }

export interface MaterialSummary { id: number; slug: string; subject: string; title: string; summary: string; minutes: number }
export interface Reference { title: string; url: string; year: number | null; kind?: string; locator?: string; note?: string }
export interface WorkedExample {prompt: string; options: import('./tryoutTypes').CatOption[]; figure?: import('./tryoutTypes').Figure | null; answer: string; steps: string[]; references: Reference[]}
export interface MaterialDetail extends MaterialSummary {
  body: { sections: {title: string; text: string}[]; mistakes: string[];
    quiz: {prompt: string; options: string[]}; references: Reference[]; scope_years: number[]; review_status: string;
    content_version?: string; reading_words?: number; worked_examples?: WorkedExample[] };
}
export interface MaterialReview { selected_option: number; is_correct: boolean; updated_at: string }
export interface ReviewResult { is_correct: boolean; answer: number; explanation: string }
export interface MaterialPage { data: MaterialSummary[]; total: number; current_page: number; last_page: number }
export interface TopicAnalysis { slug: string; title: string; subject: string; sample_count: number; frequency_percent: number | null; trend: number | null; priority_score: number | null; self_estimate: number | null; evidence: string }
export interface MaterialAnalysis { status: string; sample_count: number; excluded_count: number; years: number[]; coverage_years: number[]; notice: string; topics: TopicAnalysis[]; sources: {source_url: string; source_title: string; year: number; samples: number}[] }
export interface HistoricalImport { material_slug: string; year: number; statement: string; source_url: string; source_title: string; source_locator: string; source_kind: string; verified: boolean }
