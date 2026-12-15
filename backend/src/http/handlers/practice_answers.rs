use crate::{actions::practice, models::User};
use laravel::prelude::*;
use serde_json::{Value, json};

#[laravel::input]
#[validate(authenticated)]
pub struct AnswerInput {
    #[validate(min_value(0), max_value(4))]
    selected_option: Option<i64>,
    flagged: bool,
}

pub async fn update(
    Authenticated(user): Authenticated<User>,
    Params((id, position)): Params<(u64, i64)>,
    Valid(input): Valid<AnswerInput>,
) -> laravel::Result<Json<Value>> {
    if !practice::save(id, user.id, position, input.selected_option, input.flagged).await? {
        return Err(laravel::abort(409));
    }
    Ok(Json(json!({"saved":true,"position":position})))
}
