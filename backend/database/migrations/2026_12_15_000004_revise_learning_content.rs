use laravel::db::{self,Transaction};

pub async fn migrate(tx:&mut Transaction<'_>)->laravel::Result<()> {
    tx.schema().alter("material_reviews",|t|{t.string("content_version").default("foundation-v1");}).await?;
    let materials:Vec<serde_json::Value>=serde_json::from_str(include_str!("../../resources/content/materials_v2.json"))?;
    for m in materials {
        let slug=m["slug"].as_str().unwrap();let title=m["title"].as_str().unwrap();
        let summary=m["summary"].as_str().unwrap();let minutes=m["minutes"].as_i64().unwrap();
        let body=serde_json::to_string(&m)?;
        db::query!(tx,"UPDATE materials SET title={title},summary={summary},minutes={minutes},body={body},updated_at=CURRENT_TIMESTAMP WHERE slug={slug}").update().await?;
    }
    let bank:Vec<serde_json::Value>=serde_json::from_str(include_str!("../../resources/content/tryouts_v2.json"))?;
    for q in bank {
        let id=q["id"].as_str().unwrap();let package=q["package_index"].as_i64().unwrap();
        let body=serde_json::to_string(&q)?;
        db::query!(tx,"UPDATE tryout_questions SET body={body},updated_at=CURRENT_TIMESTAMP WHERE package_index={package} AND body::jsonb->>'id'={id}").update().await?;
    }
    // Session snapshots and historical-question provenance are deliberately not rewritten.
    Ok(())
}
