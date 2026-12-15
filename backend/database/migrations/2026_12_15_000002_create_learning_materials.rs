use laravel::db::{self, Transaction};

pub async fn migrate(tx: &mut Transaction<'_>) -> laravel::Result<()> {
    tx.schema().create("materials", |table| {
        table.id();
        table.string("slug").unique();
        table.string("subject").length(3).index();
        table.string("title");
        table.text("summary");
        table.integer("minutes");
        table.text("body");
        table.timestamps();
    }).await?;
    tx.schema().create("material_reviews", |table| {
        table.id();
        table.foreign_id("user_id").constrained().cascade_on_delete();
        table.foreign_id("material_id").constrained().cascade_on_delete();
        table.integer("selected_option");
        table.boolean("is_correct");
        table.timestamps();
        table.unique(["user_id", "material_id"]);
    }).await?;
    tx.schema().create("historical_questions", |table| {
        table.id();
        table.string("fingerprint").length(64).unique();
        table.foreign_id("material_id").constrained().restrict_on_delete();
        table.integer("year").index();
        table.text("statement");
        table.text("source_url");
        table.string("source_title");
        table.string("source_locator");
        table.string("source_kind").length(30);
        table.boolean("verified").default(false);
        table.timestamps();
        table.index(["source_kind", "verified", "material_id"]);
    }).await?;
    let catalogue: Vec<serde_json::Value> = serde_json::from_str(include_str!("../../resources/content/materials.json"))?;
    for item in catalogue {
        let slug = item["slug"].as_str().unwrap();
        let subject = item["subject"].as_str().unwrap();
        let title = item["title"].as_str().unwrap();
        let summary = item["summary"].as_str().unwrap();
        let minutes = item["minutes"].as_i64().unwrap();
        let body = serde_json::to_string(&item)?;
        db::query!(tx, "INSERT INTO materials (slug, subject, title, summary, minutes, body, created_at, updated_at) VALUES ({slug}, {subject}, {title}, {summary}, {minutes}, {body}, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)").insert().await?;
    }
    Ok(())
}
