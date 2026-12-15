use app::models::User;
use app::models::{HistoricalQuestion, Material};
use laravel::model::create;
use laravel::testing::prelude::*;

#[laravel::test]
async fn materials_require_login_and_support_subject_and_search(app: Application) -> laravel::Result<()> {
    app.get("/api/v1/materials")
        .header("Accept", "application/json")
        .await
        .assert_unauthorized();
    let user = User::factory().create().await?;
    app.get("/api/v1/materials?subject=TIU")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("total", 8)
        .assert_json_path("data.0.subject", "TIU")
        .assert_json_missing_path("data.0.body");
    app.get("/api/v1/materials?search=Deret")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("total", 1)
        .assert_json_path("data.0.slug", "deret-angka");
    Ok(())
}

#[laravel::test]
async fn material_keys_are_hidden_until_review_and_reviews_are_private(app: Application) -> laravel::Result<()> {
    let owner = User::factory().create().await?;
    let other = User::factory().create().await?;
    app.get("/api/v1/materials/pancasila")
        .acting_as(&owner)
        .await
        .assert_ok()
        .assert_json_missing_path("data.body.quiz.answer")
        .assert_json_missing_path("data.body.quiz.explanation")
        .assert_json_path("review", serde_json::Value::Null);
    app.post("/api/v1/materials/pancasila/review")
        .acting_as(&owner)
        .json(json!({"selected_option": 1, "user_id": other.id}))
        .await
        .assert_ok()
        .assert_json_path("data.is_correct", true)
        .assert_json_path("data.answer", 1);
    app.get("/api/v1/materials/pancasila")
        .acting_as(&other)
        .await
        .assert_ok()
        .assert_json_path("review", serde_json::Value::Null);
    app.post("/api/v1/materials/pancasila/review")
        .acting_as(&owner)
        .json(json!({"selected_option": 0}))
        .await
        .assert_ok()
        .assert_json_path("data.is_correct", false);
    app.assert_database_count("material_reviews", 1).await;
    app.post("/api/v1/materials/pancasila/review")
        .acting_as(&owner)
        .json(json!({"selected_option": 8}))
        .await
        .assert_status(422);
    app.get("/api/v1/materials/does-not-exist")
        .acting_as(&owner)
        .await
        .assert_not_found();
    Ok(())
}

#[laravel::test]
async fn analysis_does_not_invent_historical_question_data(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    app.get("/api/v1/material-analysis")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("sample_count", 0)
        .assert_json_path("status", "insufficient_data")
        .assert_json_path("topics.0.frequency_percent", serde_json::Value::Null)
        .assert_json_missing_path("topics.0.probability");
    Ok(())
}

#[laravel::test]
async fn only_admin_can_import_and_recall_is_excluded_from_verified_statistics(
    app: Application,
) -> laravel::Result<()> {
    let participant = User::factory().create().await?;
    let admin = User::factory()
        .state(|user, _| user.role_id(User::SUPER_ADMIN))
        .create()
        .await?;
    let record = json!({"material_slug":"pancasila", "year":2024, "statement":"Contoh fixture untuk memeriksa impor; bukan soal asli.",
        "source_url":"https://example.test/released", "source_title":"Fixture pengujian", "source_locator":"Halaman 1, nomor 1",
        "source_kind":"released_exam", "verified":true});
    app.post("/api/v1/admin/historical-questions")
        .acting_as(&participant)
        .json(record.clone())
        .await
        .assert_forbidden();
    app.post("/api/v1/admin/historical-questions")
        .acting_as(&admin)
        .json(record.clone())
        .await
        .assert_ok();
    app.post("/api/v1/admin/historical-questions")
        .acting_as(&admin)
        .json(record)
        .await
        .assert_ok();
    app.assert_database_count("historical_questions", 1).await;
    app.post("/api/v1/admin/historical-questions")
        .acting_as(&admin)
        .json(json!({
            "material_slug":"pancasila", "year":2021, "statement":"Contoh recall pengujian yang wajib dikecualikan.",
            "source_url":"https://example.test/recall", "source_title":"Recall fixture", "source_locator":"Nomor 2",
            "source_kind":"recalled", "verified":true
        }))
        .await
        .assert_ok();
    app.get("/api/v1/material-analysis")
        .acting_as(&participant)
        .await
        .assert_ok()
        .assert_json_path("sample_count", 1)
        .assert_json_path("excluded_count", 1)
        .assert_json_path("status", "insufficient_data")
        .assert_json_path("topics.0.frequency_percent", 100.0)
        .assert_json_path("topics.0.trend", serde_json::Value::Null);
    Ok(())
}

#[laravel::test]
async fn descriptive_frequency_and_trend_use_only_the_available_corpus(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let pancasila = Material::query()
        .filter(Material::slug.eq("pancasila"))
        .first()
        .await?
        .unwrap();
    let deret = Material::query()
        .filter(Material::slug.eq("deret-angka"))
        .first()
        .await?
        .unwrap();
    for year in [2021_i64, 2024_i64] {
        for index in 0..30 {
            let material_id = if index < if year == 2021 { 20 } else { 10 } {
                pancasila.id
            } else {
                deret.id
            };
            create!(HistoricalQuestion {
                fingerprint: format!("fixture-{year}-{index}"),
                material_id,
                year,
                statement: format!("Fixture perhitungan {year}-{index}, bukan data historis asli."),
                source_url: "https://example.test/test-fixture",
                source_title: "Fixture khusus tes",
                source_locator: format!("Nomor {index}"),
                source_kind: "released_exam",
                verified: true,
            })
            .await?;
        }
    }
    app.get("/api/v1/material-analysis")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("sample_count", 60)
        .assert_json_path("status", "descriptive_only")
        .assert_json_path("topics.0.sample_count", 30)
        .assert_json_path("topics.0.frequency_percent", 50.0)
        .assert_json_path("topics.0.priority_score", 50.0)
        .assert_json_path_where("topics.0.trend", |value: f64| value < -33.0 && value > -34.0);
    Ok(())
}
