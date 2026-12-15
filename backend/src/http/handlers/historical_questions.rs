use super::materials;
use crate::models::{HistoricalQuestion, User, UserPolicy};
use laravel::model::create;
use laravel::prelude::*;
use serde_json::{Value, json};
use sha2::{Digest, Sha256};

#[laravel::input]
#[validate(authenticated)]
pub struct ImportInput {
    #[validate(required, max_length(255))]
    material_slug: String,
    #[validate(required, min_value(2000), max_value(2100))]
    year: i64,
    #[validate(required, min_length(10), max_length(20000))]
    statement: String,
    #[validate(required, url, max_length(2000))]
    source_url: String,
    #[validate(required, max_length(255))]
    source_title: String,
    #[validate(required, max_length(255))]
    source_locator: String,
    #[validate(required, one_of("released_exam", "recalled", "practice"))]
    source_kind: String,
    verified: bool,
}

pub async fn store(
    Authenticated(user): Authenticated<User>,
    Valid(input): Valid<ImportInput>,
) -> laravel::Result<Json<Value>> {
    user.authorize(UserPolicy::view_participants, ()).await?;
    let material = materials::find(&input.material_slug).await?;
    let normalized = input
        .statement
        .split_whitespace()
        .collect::<Vec<_>>()
        .join(" ")
        .to_lowercase();
    let fingerprint: String = Sha256::digest(format!("{}:{normalized}", input.year))
        .iter()
        .map(|byte| format!("{byte:02x}"))
        .collect();
    let record = HistoricalQuestion::first_or_create(
        HistoricalQuestion::fingerprint.eq(&fingerprint),
        create!(HistoricalQuestion {
            fingerprint,
            material_id: material.id,
            year: input.year,
            statement: input.statement,
            source_url: input.source_url,
            source_title: input.source_title,
            source_locator: input.source_locator,
            source_kind: input.source_kind,
            verified: input.verified,
        }),
    )
    .await?;
    Ok(Json(
        json!({"data": {"id":record.id, "included":record.verified && record.source_kind == "released_exam"}}),
    ))
}
