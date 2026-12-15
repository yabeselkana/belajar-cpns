use laravel::{model::model, time::Timestamp};

#[model]
pub struct TryoutQuestion {
    pub id: u64,
    pub package_index: i64,
    pub subject: String,
    #[serde(skip)]
    pub body: String,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}

#[model]
pub struct PracticeSession {
    pub id: u64,
    pub user_id: u64,
    pub package_index: i64,
    pub status: String,
    pub duration_minutes: i64,
    pub started_at: Timestamp,
    pub deadline_at: Timestamp,
    pub finished_at: Option<Timestamp>,
    #[serde(skip)]
    pub snapshot: String,
    #[serde(skip)]
    pub policy: String,
    #[serde(skip)]
    pub result: Option<String>,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}

#[model]
pub struct PracticeAnswer {
    pub id: u64,
    pub practice_session_id: u64,
    pub position: i64,
    pub selected_option: Option<i64>,
    pub flagged: bool,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}
