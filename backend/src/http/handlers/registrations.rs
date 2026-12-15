use super::accounts;
use crate::models::{AuditLog, User};
use laravel::auth::Auth;
use laravel::db;
use laravel::hash::Password;
use laravel::model::create;
use laravel::prelude::*;
use serde_json::Value;

#[laravel::input]
#[validate(anyone)]
pub struct Registration {
    #[validate(required, max_length(120))]
    name: String,
    #[transform(lowercase)]
    #[validate(required, email, max_length(255), unique(User::email))]
    email: String,
    #[validate(required, password(min = 8), confirmed)]
    password: Password,
}

pub async fn store(auth: Auth<User>, Valid(input): Valid<Registration>) -> laravel::Result<(StatusCode, Json<Value>)> {
    let user = db::transaction(async |_tx| {
        let user = create!(User {
            name: &input.name,
            email: &input.email,
            password: &input.password,
            role_id: User::PARTICIPANT,
        })
        .await?;
        AuditLog::record(user.id, "account.registered", "user", user.id).await?;
        Ok(user)
    })
    .await?;
    auth.login(&user).await?;
    Ok((StatusCode::CREATED, Json(accounts::payload(&user).await?)))
}
