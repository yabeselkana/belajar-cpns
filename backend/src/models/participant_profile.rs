use laravel::model::model;
use laravel::time::{Timestamp, civil::Date};

#[model]
pub struct ParticipantProfile {
    pub id: u64,
    pub user_id: u64,
    pub education: String,
    pub major: String,
    pub target_institution: String,
    pub target_formation: String,
    pub exam_type: String,
    pub target_score: i64,
    pub daily_study_minutes: i64,
    pub exam_date: Option<Date>,
    pub initial_twk: Option<i64>,
    pub initial_tiu: Option<i64>,
    pub initial_tkp: Option<i64>,
    pub onboarding_completed_at: Timestamp,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}
