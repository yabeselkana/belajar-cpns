use laravel::model::model;
use laravel::time::Timestamp;

#[model]
pub struct Material {
    pub id: u64,
    pub slug: String,
    pub subject: String,
    pub title: String,
    pub summary: String,
    pub minutes: i64,
    #[serde(skip)]
    pub body: String,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}

#[model]
pub struct MaterialReview {
    pub id: u64,
    pub user_id: u64,
    pub material_id: u64,
    pub selected_option: i64,
    pub is_correct: bool,
    #[default]
    pub content_version: String,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}

#[model]
pub struct HistoricalQuestion {
    pub id: u64,
    pub fingerprint: String,
    pub material_id: u64,
    pub year: i64,
    pub statement: String,
    pub source_url: String,
    pub source_title: String,
    pub source_locator: String,
    pub source_kind: String,
    pub verified: bool,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}
