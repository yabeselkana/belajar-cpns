use super::accounts;
use crate::models::{AuditLog, User};
use laravel::auth::Auth;
use laravel::hash::Password;
use laravel::prelude::*;
use laravel::rate_limit::{self, Limit};
use laravel::validation::ValidRequest;
use serde_json::Value;

#[laravel::input]
#[validate(anyone)]
pub struct Login {
    #[transform(lowercase)]
    #[validate(required, email, max_length(255))]
    email: String,
    #[validate(required)]
    password: Password,
}

pub async fn store(auth: Auth<User>, input: ValidRequest<Login>) -> laravel::Result<Json<Value>> {
    let key = format!("login:{}|{}", input.email, input.request().ip());
    let limit = Limit::per_minute(5);
    rate_limit::check(&key, limit).await??;
    let user = match auth.attempt(&input.email, &input.password).await {
        Ok(user) => user,
        Err(error) => {
            rate_limit::hit(&key, limit).await?;
            return Err(error);
        }
    };
    rate_limit::clear(&key).await?;
    AuditLog::record(user.id, "account.logged_in", "user", user.id).await?;
    Ok(Json(accounts::payload(&user).await?))
}

pub async fn destroy(auth: Auth<User>, Authenticated(user): Authenticated<User>) -> laravel::Result<StatusCode> {
    AuditLog::record(user.id, "account.logged_out", "user", user.id).await?;
    auth.logout().await?;
    Ok(StatusCode::NO_CONTENT)
}
