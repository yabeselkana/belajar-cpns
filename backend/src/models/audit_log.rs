use laravel::model::{create, model};
use laravel::time::Timestamp;

#[model]
pub struct AuditLog {
    pub id: u64,
    pub user_id: Option<u64>,
    pub action: String,
    pub target_type: String,
    pub target_id: Option<u64>,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}

impl AuditLog {
    pub async fn record(user_id: u64, action: &str, target_type: &str, target_id: u64) -> laravel::Result<()> {
        create!(AuditLog {
            user_id: Some(user_id),
            action,
            target_type,
            target_id: Some(target_id),
        })
        .await?;
        Ok(())
    }
}
