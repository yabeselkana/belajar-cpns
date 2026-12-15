use crate::models::{AuditLog, User};
use laravel::console::{Console, command};
use laravel::db;
use laravel::model::update;
use laravel::prelude::*;

/// Assign a role to an existing account. Run only from a trusted operator terminal.
#[command("users:role")]
pub async fn role(email: String, role: String, console: &mut Console) -> laravel::Result<()> {
    let role_id = match role.as_str() {
        "participant" => Some(User::PARTICIPANT),
        "mentor" => Some(User::MENTOR),
        "super_admin" => Some(User::SUPER_ADMIN),
        _ => None,
    }
    .or_abort(422)?;
    db::transaction(async |_tx| {
        let mut user = User::query()
            .filter(User::email.eq(email.to_lowercase()))
            .first()
            .await?
            .or_abort(404)?;
        update!(user { role_id }).await?;
        AuditLog::record(user.id, "account.role_assigned_by_operator", "user", user.id).await?;
        Ok(())
    })
    .await?;
    console.success("Peran pengguna berhasil diperbarui.");
    Ok(())
}
