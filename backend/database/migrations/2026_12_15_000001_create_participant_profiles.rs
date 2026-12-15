use laravel::db::Transaction;

pub async fn migrate(tx: &mut Transaction<'_>) -> laravel::Result<()> {
    tx.schema().create("participant_profiles", |table| {
        table.id();
        table.foreign_id("user_id").unique().constrained().cascade_on_delete();
        table.string("education").length(30);
        table.string("major").length(180);
        table.string("target_institution").length(200);
        table.string("target_formation").length(200);
        table.string("exam_type").length(40);
        table.integer("target_score");
        table.integer("daily_study_minutes");
        table.date("exam_date").nullable();
        table.integer("initial_twk").nullable();
        table.integer("initial_tiu").nullable();
        table.integer("initial_tkp").nullable();
        table.timestamp("onboarding_completed_at");
        table.timestamps();
    }).await?;

    tx.schema().create("audit_logs", |table| {
        table.id();
        table.foreign_id("user_id").nullable().constrained().null_on_delete();
        table.string("action").length(80);
        table.string("target_type").length(80);
        table.big_integer("target_id").nullable();
        table.timestamps();
        table.index(["user_id", "created_at"]);
    }).await
}
