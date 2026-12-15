use app::models::User;
use laravel::{db, testing::prelude::*};

#[test]
fn authored_bank_has_complete_packages_valid_weights_and_no_duplicate_items() {
    use std::collections::BTreeSet;
    let bank: Vec<serde_json::Value> =
        serde_json::from_str(include_str!("../resources/content/tryouts_v2.json")).unwrap();
    assert_eq!(bank.len(), 330);
    let mut ids = BTreeSet::new();
    let mut signatures = BTreeSet::new();
    for package in 0..3 {
        let questions: Vec<_> = bank.iter().filter(|q| q["package_index"] == package).collect();
        for (subject, count) in [("TWK", 30), ("TIU", 35), ("TKP", 45)] {
            assert_eq!(questions.iter().filter(|q| q["subject"] == subject).count(), count);
        }
        for topic in [
            "Silogisme",
            "Penalaran induktif",
            "Penalaran analitis",
            "Figural serial",
            "Figural analogi",
            "Figural matriks",
            "Pelayanan publik",
            "Jejaring kerja",
            "Sosial budaya",
            "Teknologi informasi",
            "Profesionalisme",
            "Antiradikalisme",
        ] {
            assert!(questions.iter().any(|q| q["topic"] == topic), "missing {topic}");
        }
        for q in questions {
            assert!(ids.insert(q["id"].as_str().unwrap()));
            assert_eq!(q["origin"], "original_training");
            let options = q["options"].as_array().unwrap();
            assert_eq!(options.len(), 5);
            assert!(
                signatures.insert(serde_json::to_string(&(q["prompt"].clone(), q["figure"].clone(), options)).unwrap()),
                "duplicate {}",
                q["id"]
            );
            let mut points: Vec<_> = options.iter().map(|o| o["points"].as_i64().unwrap()).collect();
            points.sort();
            assert_eq!(
                points,
                if q["subject"] == "TKP" {
                    vec![1, 2, 3, 4, 5]
                } else {
                    vec![0, 0, 0, 0, 5]
                }
            );
            assert!(q["explanation"].as_str().unwrap().len() > 25);
            let labels: BTreeSet<_> = options
                .iter()
                .map(|o| serde_json::to_string(&(o["text"].clone(), o["figure"].clone())).unwrap())
                .collect();
            assert_eq!(labels.len(), 5, "duplicate option {}", q["id"]);
        }
    }
}

#[laravel::test]
async fn category_reference_boundaries_and_partial_tkp_are_scored_separately(app: Application) -> laravel::Result<()> {
    use app::actions::practice;
    use practice::score;
    let user = User::factory().create().await?;
    let id = start(&app, &user, false).await;
    let question =
        |subject: &str, points: i64| json!({"subject":subject,"topic":"fixture","options":[{"points":points}]});
    let mut questions = Vec::new();
    for _ in 0..30 {
        questions.push(question("TWK", 5));
    }
    for _ in 0..35 {
        questions.push(question("TIU", 5));
    }
    for i in 0..45 {
        questions.push(question("TKP", if i == 0 { 3 } else { 5 }));
    }
    for position in 1..=110 {
        db::query!("INSERT INTO practice_answers (practice_session_id,position,selected_option,flagged,created_at,updated_at) VALUES ({id},{position},0,FALSE,CURRENT_TIMESTAMP,CURRENT_TIMESTAMP)").insert().await?;
    }
    let answers = practice::answers(id).await?;
    let result = score(&questions, &answers, "general");
    assert_eq!(result["total"], 548);
    assert_eq!(result["partial_tkp"], 1);
    assert_eq!(result["best_answers"], 109);
    assert_eq!(result["meets_reference"], true);
    // Exactly 65,80,166 points reaches the general references; 165 TKP does not.
    for (i, q) in questions.iter_mut().enumerate() {
        q["options"][0]["points"] = json!(if i < 13 || (30..46).contains(&i) {
            5
        } else if i >= 65 {
            if i < 96 { 4 } else { 3 }
        } else {
            0
        });
    }
    let result = score(&questions, &answers, "general");
    assert_eq!(result["scores"]["TWK"], 65);
    assert_eq!(result["scores"]["TIU"], 80);
    assert_eq!(result["scores"]["TKP"], 166);
    assert_eq!(result["meets_reference"], true);
    questions[65]["options"][0]["points"] = json!(3);
    assert_eq!(score(&questions, &answers, "general")["meets_reference"], false);
    for (category, total, tiu) in [
        ("cumlaude", 311, 85),
        ("diaspora", 311, 85),
        ("disability", 286, 60),
        ("papua", 286, 60),
    ] {
        let result = score(&questions, &answers, category);
        assert_eq!(result["thresholds"]["total"], total);
        assert_eq!(result["thresholds"]["TIU"], tiu);
        for (i, q) in questions.iter_mut().enumerate() {
            q["options"][0]["points"] = json!(if i < 30 || (30..(30 + tiu / 5) as usize).contains(&i) {
                5
            } else if i >= 65 {
                if i < 96 { 2 } else { 1 }
            } else {
                0
            });
        }
        assert_eq!(score(&questions, &answers, category)["total"], total);
        assert_eq!(score(&questions, &answers, category)["meets_reference"], true);
        questions[65]["options"][0]["points"] = json!(1);
        assert_eq!(score(&questions, &answers, category)["meets_reference"], false);
        // Keep total at the reference while dropping TIU below its separate minimum.
        questions[65]["options"][0]["points"] = json!(5);
        questions[66]["options"][0]["points"] = json!(4);
        questions[30]["options"][0]["points"] = json!(0);
        assert_eq!(score(&questions, &answers, category)["total"], total);
        assert_eq!(score(&questions, &answers, category)["meets_reference"], false);
    }
    assert!(score(&questions, &answers, "athlete")["meets_reference"].is_null());
    Ok(())
}

#[laravel::test]
async fn simultaneous_starts_share_one_session_and_expiry_allows_a_new_attempt(
    app: Application,
) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let (first, second) = tokio::join!(start(&app, &user, false), start(&app, &user, false));
    assert_eq!(first, second);
    app.assert_database_count("practice_sessions", 1).await;
    app.travel(101.minutes());
    let third = start(&app, &user, false).await;
    assert_ne!(first, third);
    app.get(format!("/api/v1/practice-sessions/{first}"))
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("data.status", "completed");
    app.get(format!("/api/v1/practice-sessions/{third}"))
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("data.status", "active");
    Ok(())
}

#[laravel::test]
async fn invalid_package_position_and_role_are_rejected_and_other_packages_can_follow(
    app: Application,
) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    app.post("/api/v1/practice-sessions")
        .acting_as(&user)
        .json(json!({"package_index":3,"category":"general","accommodation":false,"acknowledge_rubric":true}))
        .await
        .assert_status(422);
    let id = start(&app, &user, false).await;
    for position in [0, 111] {
        app.put(format!("/api/v1/practice-sessions/{id}/answers/{position}"))
            .acting_as(&user)
            .json(json!({"selected_option":0,"flagged":false}))
            .await
            .assert_status(422);
    }
    app.put(format!("/api/v1/practice-sessions/{id}/answers/1"))
        .acting_as(&user)
        .json(json!({"selected_option":-1,"flagged":false}))
        .await
        .assert_status(422);
    app.post(format!("/api/v1/practice-sessions/{id}/submission"))
        .acting_as(&user)
        .await
        .assert_ok();
    let next = app
        .post("/api/v1/practice-sessions")
        .acting_as(&user)
        .json(json!({"package_index":1,"category":"diaspora","accommodation":false,"acknowledge_rubric":true}))
        .await;
    next.assert_ok()
        .assert_json_count_at("data.questions", 110)
        .assert_json_path("data.package_index", 1);
    assert_ne!(next.json()["data"]["id"], id);
    let mentor = User::factory().state(|u, _| u.role_id(User::MENTOR)).create().await?;
    app.post("/api/v1/practice-sessions")
        .acting_as(&mentor)
        .json(json!({"package_index":0,"category":"general","accommodation":false,"acknowledge_rubric":true}))
        .await
        .assert_forbidden();
    Ok(())
}

async fn start(app: &Application, user: &User, accommodation: bool) -> u64 {
    let response = app
        .post("/api/v1/practice-sessions")
        .acting_as(user)
        .json(json!({
            "package_index":0,"category":"general","accommodation":accommodation,"acknowledge_rubric":true
        }))
        .await;
    response.assert_ok();
    response.json()["data"]["id"].as_u64().unwrap()
}

#[laravel::test]
async fn cat_has_verified_structure_and_hides_keys_during_active_attempt(app: Application) -> laravel::Result<()> {
    app.get("/api/v1/tryouts")
        .header("Accept", "application/json")
        .await
        .assert_unauthorized();
    let user = User::factory().create().await?;
    app.get("/api/v1/tryouts")
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("bank.total", 330)
        .assert_json_path("policy.year", 2026)
        .assert_json_path("policy.counts.TWK", 30)
        .assert_json_path("policy.counts.TIU", 35)
        .assert_json_path("policy.counts.TKP", 45)
        .assert_json_path("policy.duration_minutes", 100);
    let id = start(&app, &user, false).await;
    let response = app
        .get(format!("/api/v1/practice-sessions/{id}"))
        .acting_as(&user)
        .await;
    response
        .assert_ok()
        .assert_json_count_at("data.questions", 110)
        .assert_json_path("data.duration_minutes", 100)
        .assert_json_path("data.result", serde_json::Value::Null)
        .assert_json_missing_path("data.snapshot")
        .assert_json_missing_path("data.questions.0.explanation")
        .assert_json_missing_path("data.questions.0.options.0.points");
    let data = response.json();
    let questions = data["data"]["questions"].as_array().unwrap();
    for (subject, count) in [("TWK", 30), ("TIU", 35), ("TKP", 45)] {
        assert_eq!(questions.iter().filter(|q| q["subject"] == subject).count(), count);
    }
    assert_eq!(start(&app, &user, false).await, id);
    app.assert_database_count("practice_sessions", 1).await;
    Ok(())
}

#[laravel::test]
async fn attempts_are_owner_only_and_answers_are_validated_and_restored(app: Application) -> laravel::Result<()> {
    let owner = User::factory().create().await?;
    let other = User::factory().create().await?;
    let id = start(&app, &owner, false).await;
    app.get(format!("/api/v1/practice-sessions/{id}"))
        .acting_as(&other)
        .await
        .assert_not_found();
    app.put(format!("/api/v1/practice-sessions/{id}/answers/1"))
        .acting_as(&other)
        .json(json!({"selected_option":1,"flagged":false}))
        .await
        .assert_not_found();
    app.put(format!("/api/v1/practice-sessions/{id}/answers/1"))
        .acting_as(&owner)
        .json(json!({"selected_option":9,"flagged":false}))
        .await
        .assert_status(422);
    app.put(format!("/api/v1/practice-sessions/{id}/answers/1"))
        .acting_as(&owner)
        .json(json!({"selected_option":2,"flagged":true,"score":550}))
        .await
        .assert_ok();
    app.get(format!("/api/v1/practice-sessions/{id}"))
        .acting_as(&owner)
        .await
        .assert_ok()
        .assert_json_path("data.answers.0.selected_option", 2)
        .assert_json_path("data.answers.0.flagged", true);
    app.put(format!("/api/v1/practice-sessions/{id}/answers/1"))
        .acting_as(&owner)
        .json(json!({"selected_option":null,"flagged":false}))
        .await
        .assert_ok();
    app.assert_database_count("practice_answers", 1).await;
    Ok(())
}

#[laravel::test]
async fn best_answers_score_550_and_submission_is_idempotent(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let id = start(&app, &user, false).await;
    let snapshot = db::query!("SELECT snapshot FROM practice_sessions WHERE id={id}")
        .scalar::<String>()
        .await?
        .unwrap();
    let questions: serde_json::Value = serde_json::from_str(&snapshot)?;
    for (index, question) in questions.as_array().unwrap().iter().enumerate() {
        let selected = question["options"]
            .as_array()
            .unwrap()
            .iter()
            .position(|o| o["points"] == 5)
            .unwrap() as i64;
        let position = (index + 1) as i64;
        db::query!("INSERT INTO practice_answers (practice_session_id,position,selected_option,flagged,created_at,updated_at) VALUES ({id},{position},{selected},FALSE,CURRENT_TIMESTAMP,CURRENT_TIMESTAMP)").insert().await?;
    }
    let url = format!("/api/v1/practice-sessions/{id}/submission");
    for _ in 0..2 {
        app.post(&url)
            .acting_as(&user)
            .json(json!({"score":0}))
            .await
            .assert_ok()
            .assert_json_path("data.result.total", 550)
            .assert_json_path("data.result.scores.TWK", 150)
            .assert_json_path("data.result.scores.TIU", 175)
            .assert_json_path("data.result.scores.TKP", 225)
            .assert_json_path("data.result.unanswered", 0)
            .assert_json_path("data.status", "completed");
    }
    app.put(format!("/api/v1/practice-sessions/{id}/answers/1"))
        .acting_as(&user)
        .json(json!({"selected_option":0,"flagged":false}))
        .await
        .assert_status(409);
    Ok(())
}

#[laravel::test]
async fn server_deadline_expires_attempt_and_rejects_late_answers(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let id = start(&app, &user, false).await;
    app.travel(100.minutes());
    app.put(format!("/api/v1/practice-sessions/{id}/answers/1"))
        .acting_as(&user)
        .json(json!({"selected_option":0,"flagged":false}))
        .await
        .assert_status(409);
    app.get(format!("/api/v1/practice-sessions/{id}"))
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("data.status", "completed")
        .assert_json_path("data.result.total", 0)
        .assert_json_path("data.result.unanswered", 110);
    app.assert_database_count("practice_answers", 0).await;
    Ok(())
}

#[laravel::test]
async fn accommodation_is_130_minutes_and_editorial_weights_must_be_acknowledged(
    app: Application,
) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    app.post("/api/v1/practice-sessions")
        .acting_as(&user)
        .json(json!({
            "package_index":0,"category":"general","accommodation":false,"acknowledge_rubric":false
        }))
        .await
        .assert_status(422);
    let id = start(&app, &user, true).await;
    app.get(format!("/api/v1/practice-sessions/{id}"))
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("data.duration_minutes", 130);
    app.travel(101.minutes());
    app.get(format!("/api/v1/practice-sessions/{id}"))
        .acting_as(&user)
        .await
        .assert_ok()
        .assert_json_path("data.status", "active");
    Ok(())
}
