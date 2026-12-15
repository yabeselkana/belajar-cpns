use app::models::{Material, TryoutQuestion, User};
use laravel::{db, testing::prelude::*};

#[laravel::test]
async fn current_materials_have_substantive_lessons_worked_cases_and_direct_references(
    app: Application,
) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let rows = Material::query().get().await?;
    assert_eq!(rows.len(), 21);
    let bank = TryoutQuestion::query().get().await?;
    assert_eq!(bank.len(), 330);
    for question in bank {
        let body: serde_json::Value = serde_json::from_str(&question.body)?;
        assert_eq!(body["content_version"], "reasoning-v2");
    }
    for row in rows {
        let body: serde_json::Value = serde_json::from_str(&row.body)?;
        assert_eq!(body["content_version"], "reasoning-v2", "{}", row.slug);
        assert!(body["sections"].as_array().unwrap().len() >= 6, "{}", row.slug);
        let words: usize = body["sections"]
            .as_array()
            .unwrap()
            .iter()
            .map(|s| s["text"].as_str().unwrap().split_whitespace().count())
            .sum();
        assert!(words >= 350, "{} only {words} words", row.slug);
        assert!(body["worked_examples"].as_array().unwrap().len() >= 2, "{}", row.slug);
        assert!(
            body["references"]
                .as_array()
                .unwrap()
                .iter()
                .any(|r| r["kind"] == "primary_learning"),
            "{}",
            row.slug
        );
    }
    app.get("/api/v1/materials/pancasila")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("data.body.content_version", "reasoning-v2")
        .assert_json_missing_path("data.body.quiz.answer");
    Ok(())
}

#[laravel::test]
async fn outdated_material_review_is_not_presented_as_current_and_new_review_is_versioned(
    app: Application,
) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let material = Material::query()
        .filter(Material::slug.eq("pancasila"))
        .first()
        .await?
        .unwrap();
    let uid = user.id;
    let mid = material.id;
    db::query!("INSERT INTO material_reviews (user_id,material_id,selected_option,is_correct,content_version,created_at,updated_at) VALUES ({uid},{mid},1,TRUE,'foundation-v1',CURRENT_TIMESTAMP,CURRENT_TIMESTAMP)").insert().await?;
    app.get("/api/v1/materials/pancasila")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("review", serde_json::Value::Null)
        .assert_json_path("review_outdated", true);
    app.post("/api/v1/materials/pancasila/review")
        .acting_as(&user)
        .json(json!({"selected_option":1}))
        .await
        .assert_ok();
    app.get("/api/v1/materials/pancasila")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("review.content_version", "reasoning-v2")
        .assert_json_path("review_outdated", false);
    app.assert_database_count("material_reviews", 1).await;
    Ok(())
}

#[laravel::test]
async fn new_attempts_use_revised_content_but_running_snapshots_remain_unchanged(
    app: Application,
) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let response = app
        .post("/api/v1/practice-sessions")
        .acting_as(&user)
        .json(json!({"package_index":0,"category":"general","accommodation":false,"acknowledge_rubric":true}))
        .await;
    response
        .assert_ok()
        .assert_json_path("data.policy.content_version", "reasoning-v2");
    let id = response.json()["data"]["id"].as_u64().unwrap();
    let before = db::query!("SELECT snapshot FROM practice_sessions WHERE id={id}")
        .scalar::<String>()
        .await?
        .unwrap();
    let mut modified: serde_json::Value = serde_json::from_str(&before)?;
    assert!(
        modified
            .as_array()
            .unwrap()
            .iter()
            .all(|q| q["content_version"] == "reasoning-v2")
    );
    modified[0]["prompt"] = json!("Test-only replacement in the live bank, not in the snapshot.");
    let replacement = serde_json::to_string(&modified[0])?;
    db::query!("UPDATE tryout_questions SET body={replacement} WHERE id=(SELECT MIN(id) FROM tryout_questions WHERE package_index=0)").update().await?;
    app.get(format!("/api/v1/practice-sessions/{id}"))
        .acting_as(&user)
        .await
        .assert_ok();
    let after = db::query!("SELECT snapshot FROM practice_sessions WHERE id={id}")
        .scalar::<String>()
        .await?
        .unwrap();
    assert_eq!(before, after);
    Ok(())
}
