export interface FigureCell { symbol: 'arrow' | 'circle' | 'square'; rotation: number; count: number; filled?: boolean }
export interface Figure { kind: 'sequence' | 'matrix' | 'matrix3'; cells: (FigureCell | null)[] }
export interface CatOption { text: string; figure?: FigureCell | null; points?: number; explanation?: string }
export interface CatQuestion { position: number; subject: 'TWK' | 'TIU' | 'TKP'; topic: string; prompt: string; options: CatOption[]; figure?: Figure | null; explanation?: string; references?: {title: string; url: string; locator: string; note: string}[] }
export interface CatAnswer { position: number; selected_option: number | null; flagged: boolean }
export interface CatPolicy { year: number; source_url: string; source_title: string; notice: string; evidence: string; variants: string; accommodation_notice: string; category?: string; content_version?: string }
export interface CatResult { total: number; maximum: number; scores: Record<string, number>; answered: number; unanswered: number; best_answers: number; partial_tkp: number; wrong_twk_tiu: number; meets_reference: boolean | null; thresholds: Record<string, number | string>; notice: string; category: string; topic_scores: {topic: string; earned: number; maximum: number; ratio: number}[] }
export interface CatSession { id: number; package_index: number; status: 'active' | 'completed'; duration_minutes: number; started_at: string; deadline_at: string; remaining_seconds: number; server_now: string; questions: CatQuestion[]; answers: CatAnswer[]; policy: CatPolicy; result: CatResult | null }
export interface TryoutCatalogue { policy: CatPolicy; bank: {total: number; packages: {index: number; title: string}[]}; history: {data: Pick<CatSession, 'id' | 'package_index' | 'status' | 'started_at'>[]; total: number} }
export interface StartCat { package_index: number; category: string; accommodation: boolean; acknowledge_rubric: boolean }
