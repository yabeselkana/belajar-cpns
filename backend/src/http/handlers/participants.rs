use crate::models::{User, UserPolicy};
use laravel::pagination::Paginator;
use laravel::prelude::*;

pub async fn index(Authenticated(user): Authenticated<User>) -> laravel::Result<Json<Paginator<User>>> {
    user.authorize(UserPolicy::view_participants, ()).await?;
    let participants = User::query()
        .filter(User::role_id.eq(User::PARTICIPANT))
        .order_by(User::id.desc())
        .paginate(20)
        .await?;
    Ok(Json(participants))
}
