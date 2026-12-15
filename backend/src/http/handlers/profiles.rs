use crate::models::{AuditLog, ParticipantProfile, User, UserPolicy};
use laravel::db;
use laravel::model::create;
use laravel::prelude::*;
use laravel::time::civil::Date;
use serde_json::{Value, json};

#[laravel::input(fills = ParticipantProfile)]
#[validate(authenticated)]
pub struct ProfileInput {
    #[validate(required, max_length(30))]
    education: String,
    #[validate(required, max_length(180))]
    major: String,
    #[validate(required, max_length(200))]
    target_institution: String,
    #[validate(required, max_length(200))]
    target_formation: String,
    #[validate(required, one_of("SKD CPNS"))]
    exam_type: String,
    #[validate(required, min_value(1), max_value(1000))]
    target_score: i64,
    #[validate(required, min_value(5), max_value(480))]
    daily_study_minutes: i64,
    #[validate(date)]
    exam_date: Option<Date>,
    #[validate(min_value(0), max_value(100))]
    initial_twk: Option<i64>,
    #[validate(min_value(0), max_value(100))]
    initial_tiu: Option<i64>,
    #[validate(min_value(0), max_value(100))]
    initial_tkp: Option<i64>,
}

pub async fn update(
    Authenticated(user): Authenticated<User>,
    Valid(input): Valid<ProfileInput>,
) -> laravel::Result<Json<Value>> {
    user.authorize(UserPolicy::manage_profile, ()).await?;
    let profile = db::transaction(async |_tx| {
        let existing = ParticipantProfile::query()
            .filter(ParticipantProfile::user_id.eq(user.id))
            .first()
            .await?;
        let completed_at = existing
            .map(|profile| profile.onboarding_completed_at)
            .unwrap_or_else(|| laravel::now().into());
        let profile = ParticipantProfile::update_or_create(
            ParticipantProfile::user_id.eq(user.id),
            create!(ParticipantProfile {
                user_id: user.id,
                onboarding_completed_at: completed_at,
                ..input
            }),
        )
        .await?;
        AuditLog::record(user.id, "profile.updated", "participant_profile", profile.id).await?;
        Ok(profile)
    })
    .await?;
    Ok(Json(json!({ "data": profile })))
}
