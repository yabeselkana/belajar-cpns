use laravel::db::Transaction;
use laravel::db;

pub async fn migrate(tx: &mut Transaction<'_>) -> laravel::Result<()> {
    tx.schema().create("roles", |table| {
        table.id();
        table.string("name").unique();
        table.timestamps();
    }).await?;

    db::query!(tx, "INSERT INTO roles (id, name, created_at, updated_at) VALUES (1, 'participant', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP), (2, 'mentor', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP), (3, 'super_admin', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)")
        .insert().await?;

    tx.schema()
        .create("users", |table| {
            table.id();
            table.foreign_id("role_id").default(1).references("roles").restrict_on_delete();
            table.index(["role_id", "id"]);
            table.string("name");
            table.string("email").unique();
            table.timestamp("email_verified_at").nullable();
            table.string("password");
            table.remember_token();
            table.timestamps();
        })
        .await?;

    tx.schema()
        .create("sessions", |table| {
            table.string("id").primary();
            table.big_integer("user_id").nullable().index();
            table.string("ip_address").length(45).nullable();
            table.text("user_agent").nullable();
            table.long_text("payload");
            table.timestamp("last_activity").index();
        })
        .await
}
