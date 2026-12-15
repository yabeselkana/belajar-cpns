use crate::models::{ParticipantProfile, User, UserPolicy};
use laravel::prelude::*;
use serde_json::{Value, json};

pub async fn show(Authenticated(user): Authenticated<User>) -> laravel::Result<Json<Value>> {
    user.authorize(UserPolicy::manage_profile, ()).await?;
    let profile = ParticipantProfile::query()
        .filter(ParticipantProfile::user_id.eq(user.id))
        .first()
        .await?;
    Ok(Json(json!({ "data": {
        "profile": profile, "practice_results": null, "learning_status": "not_started"
    } })))
}
