use app::models::User;
use laravel::testing::prelude::*;

#[laravel::test]
async fn registration_forces_participant_role_and_hides_secrets(app: Application) {
    app.post("/api/v1/register")
        .json(json!({
            "name": "Peserta Baru", "email": "Peserta@Example.test",
            "password": "Belajar-aman-123", "password_confirmation": "Belajar-aman-123",
            "role": "super_admin", "role_id": 3
        }))
        .await
        .assert_status(201)
        .assert_json_path("data.email", "peserta@example.test")
        .assert_json_path("role", "participant")
        .assert_json_missing_path("data.password")
        .assert_json_missing_path("data.remember_token");
    app.assert_database_has("users", json!({"email": "peserta@example.test"}))
        .await;
}

#[laravel::test]
async fn duplicate_email_is_rejected_case_insensitively(app: Application) -> laravel::Result<()> {
    User::factory()
        .state(|user, _| user.email("same@example.test"))
        .create()
        .await?;
    app.post("/api/v1/register")
        .json(json!({
            "name": "Duplikat", "email": "SAME@example.test",
            "password": "Belajar-aman-123", "password_confirmation": "Belajar-aman-123"
        }))
        .await
        .assert_status(422);
    Ok(())
}

#[laravel::test]
async fn guests_cannot_read_account_or_write_onboarding(app: Application) {
    app.get("/api/v1/me")
        .header("Accept", "application/json")
        .await
        .assert_unauthorized();
    app.put("/api/v1/profile").json(json!({})).await.assert_unauthorized();
}

#[laravel::test]
async fn wrong_password_is_rejected_and_valid_login_hides_password(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    app.post("/api/v1/login")
        .json(json!({"email": user.email, "password": "wrong"}))
        .await
        .assert_status(422);
    app.post("/api/v1/login")
        .json(json!({"email": user.email, "password": "password"}))
        .await
        .assert_ok()
        .assert_json_path("data.id", user.id)
        .assert_json_missing_path("data.password");
    Ok(())
}

#[laravel::test]
async fn participants_cannot_view_admin_participant_list(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    app.get("/api/v1/admin/participants")
        .acting_as(&user)
        .header("Accept", "application/json")
        .await
        .assert_forbidden();
    Ok(())
}

#[laravel::test]
async fn onboarding_ignores_submitted_owner_and_does_not_leak_to_other_users(app: Application) -> laravel::Result<()> {
    let owner = User::factory().create().await?;
    let other = User::factory().create().await?;
    let profile = json!({
        "user_id": other.id, "education": "S1", "major": "Informatika",
        "target_institution": "Pilihan pribadi", "target_formation": "Analis",
        "exam_type": "SKD CPNS", "target_score": 430, "daily_study_minutes": 60,
        "initial_twk": 40, "initial_tiu": 50, "initial_tkp": 60, "exam_date": "2027-08-01"
    });
    app.put("/api/v1/profile")
        .acting_as(&owner)
        .json(profile.clone())
        .await
        .assert_ok()
        .assert_json_path("data.user_id", owner.id);
    app.put("/api/v1/profile")
        .acting_as(&owner)
        .json(profile)
        .await
        .assert_ok();
    app.assert_database_count("participant_profiles", 1).await;
    app.get("/api/v1/me")
        .acting_as(&owner)
        .header("Accept", "application/json")
        .await
        .assert_ok()
        .assert_json_path("profile.target_score", 430);
    app.get("/api/v1/me")
        .acting_as(&other)
        .header("Accept", "application/json")
        .await
        .assert_ok()
        .assert_json_path("profile", serde_json::Value::Null);
    Ok(())
}

#[laravel::test]
async fn invalid_onboarding_is_not_persisted(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    app.put("/api/v1/profile")
        .acting_as(&user)
        .json(json!({
            "education": "S1", "major": "Informatika", "target_institution": "Tujuan",
            "target_formation": "Analis", "exam_type": "SKD CPNS",
            "target_score": 430, "daily_study_minutes": -10, "initial_twk": 101
        }))
        .await
        .assert_status(422);
    app.assert_database_count("participant_profiles", 0).await;
    Ok(())
}
