use crate::models::{ParticipantProfile, User};
use laravel::prelude::*;
use serde_json::{Value, json};

pub async fn show(Authenticated(user): Authenticated<User>) -> laravel::Result<Json<Value>> {
    Ok(Json(payload(&user).await?))
}

pub async fn payload(user: &User) -> laravel::Result<Value> {
    let profile = ParticipantProfile::query()
        .filter(ParticipantProfile::user_id.eq(user.id))
        .first()
        .await?;
    Ok(json!({ "data": user, "role": user.role_name(), "profile": profile }))
}
