use super::materials;
use crate::models::{MaterialReview, User};
use laravel::model::create;
use laravel::prelude::*;
use serde_json::{Value, json};

#[laravel::input]
#[validate(authenticated)]
pub struct ReviewInput {
    #[validate(required, min_value(0), max_value(4))]
    selected_option: i64,
}

pub async fn store(
    Authenticated(user): Authenticated<User>,
    Params(slug): Params<String>,
    Valid(input): Valid<ReviewInput>,
) -> laravel::Result<Json<Value>> {
    let material = materials::find(&slug).await?;
    let body: Value = serde_json::from_str(&material.body)?;
    let answer = body["quiz"]["answer"].as_i64().or_abort(500)?;
    let review = MaterialReview::update_or_create(
        MaterialReview::user_id.eq(user.id) & MaterialReview::material_id.eq(material.id),
        create!(MaterialReview {
            user_id: user.id,
            material_id: material.id,
            selected_option: input.selected_option,
            is_correct: input.selected_option == answer,
            content_version: body["content_version"].as_str().unwrap_or("foundation-v1")
        }),
    )
    .await?;
    Ok(Json(json!({"data": {"is_correct": review.is_correct, "answer": answer,
        "explanation": body["quiz"]["explanation"], "updated_at": review.updated_at}})))
}
