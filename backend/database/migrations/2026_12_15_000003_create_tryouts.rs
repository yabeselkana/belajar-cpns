use laravel::db::{self, Transaction};

pub async fn migrate(tx: &mut Transaction<'_>) -> laravel::Result<()> {
    tx.schema().create("tryout_questions", |t| {
        t.id(); t.integer("package_index").index(); t.string("subject");
        t.text("body"); t.timestamps();
    }).await?;
    tx.schema().create("practice_sessions", |t| {
        t.id(); t.foreign_id("user_id").constrained().cascade_on_delete();
        t.integer("package_index"); t.string("status"); t.integer("duration_minutes");
        t.timestamp("started_at"); t.timestamp("deadline_at"); t.timestamp("finished_at").nullable();
        t.text("snapshot"); t.text("policy"); t.text("result").nullable(); t.timestamps();
        t.index(["user_id", "status"]);
    }).await?;
    tx.schema().create("practice_answers", |t| {
        t.id(); t.foreign_id("practice_session_id").constrained().cascade_on_delete();
        t.integer("position"); t.integer("selected_option").nullable(); t.boolean("flagged");
        t.timestamps(); t.unique(["practice_session_id", "position"]);
    }).await?;
    let bank: Vec<serde_json::Value> = serde_json::from_str(include_str!("../../resources/content/tryouts.json"))?;
    for q in bank {
        let package = q["package_index"].as_i64().unwrap();
        let subject = q["subject"].as_str().unwrap();
        let body = serde_json::to_string(&q)?;
        db::query!(tx, "INSERT INTO tryout_questions (package_index,subject,body,created_at,updated_at) VALUES ({package},{subject},{body},CURRENT_TIMESTAMP,CURRENT_TIMESTAMP)").insert().await?;
    }
    Ok(())
}
