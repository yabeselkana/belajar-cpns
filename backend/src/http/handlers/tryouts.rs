use crate::{
    actions::practice,
    models::{PracticeSession, TryoutQuestion, User, UserPolicy},
};
use laravel::prelude::*;
use serde_json::{Value, json};

pub async fn index(Authenticated(user): Authenticated<User>) -> laravel::Result<Json<Value>> {
    let history = PracticeSession::query()
        .filter(PracticeSession::user_id.eq(user.id))
        .order_by(PracticeSession::id.desc())
        .paginate(20)
        .await?;
    let count = TryoutQuestion::query().count().await?;
    Ok(Json(
        json!({"policy":practice::policy(),"bank":{"total":count,"packages":[{"index":0,"title":"Paket 01 · Penalaran I"},{"index":1,"title":"Paket 02 · Penalaran II"},{"index":2,"title":"Paket 03 · Penalaran III"}]},"history":history}),
    ))
}

#[laravel::input]
#[validate(authenticated)]
pub struct StartInput {
    #[validate(required, min_value(0), max_value(2))]
    package_index: i64,
    #[validate(
        required,
        one_of("general", "cumlaude", "diaspora", "disability", "papua", "athlete")
    )]
    category: String,
    accommodation: bool,
    acknowledge_rubric: bool,
}

pub async fn store(
    Authenticated(user): Authenticated<User>,
    Valid(input): Valid<StartInput>,
) -> laravel::Result<Json<Value>> {
    user.authorize(UserPolicy::manage_profile, ()).await?;
    if !input.acknowledge_rubric {
        return Err(laravel::abort(422));
    }
    let session = practice::start(user.id, input.package_index, &input.category, input.accommodation).await?;
    Ok(Json(json!({"data":practice::show(session.id,user.id).await?})))
}

pub async fn show(Authenticated(user): Authenticated<User>, Params(id): Params<u64>) -> laravel::Result<Json<Value>> {
    Ok(Json(json!({"data":practice::show(id,user.id).await?})))
}
