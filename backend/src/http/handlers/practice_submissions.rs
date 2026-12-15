use crate::{actions::practice, models::User};
use laravel::prelude::*;
use serde_json::{Value, json};

pub async fn store(Authenticated(user): Authenticated<User>, Params(id): Params<u64>) -> laravel::Result<Json<Value>> {
    Ok(Json(json!({"data":practice::submit(id,user.id).await?})))
}
