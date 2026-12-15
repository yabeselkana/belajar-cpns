use crate::models::{Material, MaterialReview, User};
use laravel::pagination::Paginator;
use laravel::prelude::*;
use serde_json::{Value, json};

#[laravel::query]
pub struct Filters {
    pub subject: Option<String>,
    pub search: Option<String>,
}

pub async fn index(
    _user: Authenticated<User>,
    Query(filters): Query<Filters>,
) -> laravel::Result<Json<Paginator<Material>>> {
    let mut query = Material::query();
    if let Some(subject) = filters.subject.filter(|s| !s.is_empty()) {
        query = query.filter(Material::subject.eq(subject.to_uppercase()));
    }
    if let Some(search) = filters.search.filter(|s| !s.is_empty()) {
        query = query.filter(Material::title.contains(search));
    }
    Ok(Json(query.order_by(Material::id.asc()).paginate(12).await?))
}

pub async fn find(slug: &str) -> laravel::Result<Material> {
    Material::query()
        .filter(Material::slug.eq(slug))
        .first()
        .await?
        .or_abort(404)
}

pub async fn show(
    Authenticated(user): Authenticated<User>,
    Params(slug): Params<String>,
) -> laravel::Result<Json<Value>> {
    let material = find(&slug).await?;
    let mut body: Value = serde_json::from_str(&material.body)?;
    let version = body["content_version"].as_str().unwrap_or("foundation-v1").to_string();
    if let Some(quiz) = body["quiz"].as_object_mut() {
        quiz.remove("answer");
        quiz.remove("explanation");
    }
    let review = MaterialReview::query()
        .filter(MaterialReview::user_id.eq(user.id) & MaterialReview::material_id.eq(material.id))
        .first()
        .await?;
    let review_outdated = review.as_ref().is_some_and(|r| r.content_version != version);
    let review = review.filter(|r| r.content_version == version);
    let mut data = serde_json::to_value(&material)?;
    data["body"] = body;
    Ok(Json(
        json!({"data": data, "review": review,"review_outdated":review_outdated}),
    ))
}
