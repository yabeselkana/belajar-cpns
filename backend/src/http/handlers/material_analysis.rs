use crate::models::{Material, ParticipantProfile, User};
use laravel::{db, prelude::*};
use serde::Serialize;
use serde_json::{Value, json};
use std::collections::{BTreeMap, BTreeSet};

#[derive(db::FromRow)]
struct Sample {
    material_id: i64,
    year: i64,
    samples: i64,
}

#[derive(db::FromRow, Serialize)]
struct Source {
    source_url: String,
    source_title: String,
    year: i64,
    samples: i64,
}

pub async fn index(Authenticated(user): Authenticated<User>) -> laravel::Result<Json<Value>> {
    let samples = db::query!("SELECT material_id, year, COUNT(*) AS samples FROM historical_questions WHERE verified = TRUE AND source_kind = 'released_exam' GROUP BY material_id, year ORDER BY year, material_id").select_as::<Sample>().await?;
    let sources = db::query!("SELECT source_url, source_title, year, COUNT(*) AS samples FROM historical_questions WHERE verified = TRUE AND source_kind = 'released_exam' GROUP BY source_url, source_title, year ORDER BY year, source_url").select_as::<Source>().await?;
    let excluded = db::query!(
        "SELECT COUNT(*) FROM historical_questions WHERE verified = FALSE OR source_kind <> 'released_exam'"
    )
    .scalar::<i64>()
    .await?
    .unwrap_or(0);
    let total: i64 = samples.iter().map(|s| s.samples).sum();
    let years: BTreeSet<i64> = samples.iter().map(|s| s.year).collect();
    let mut year_counts = BTreeMap::new();
    for sample in &samples {
        *year_counts.entry(sample.year).or_insert(0_i64) += sample.samples;
    }
    let recent: Vec<i64> = years.iter().rev().take(2).copied().collect();
    let sufficient = total >= 30 && years.len() >= 2;
    let profile = ParticipantProfile::query()
        .filter(ParticipantProfile::user_id.eq(user.id))
        .first()
        .await?;
    let materials = Material::query().order_by(Material::id.asc()).get().await?;
    let topics: Vec<Value> = materials
        .iter()
        .map(|material| {
            let count: i64 = samples
                .iter()
                .filter(|s| s.material_id == material.id as i64)
                .map(|s| s.samples)
                .sum();
            let frequency = if total > 0 {
                Some(count as f64 * 100.0 / total as f64)
            } else {
                None
            };
            let estimate = profile.as_ref().and_then(|p| match material.subject.as_str() {
                "TWK" => p.initial_twk,
                "TIU" => p.initial_tiu,
                "TKP" => p.initial_tkp,
                _ => None,
            });
            let trend = if recent.len() == 2 && recent.iter().all(|year| year_counts[year] >= 30) {
                let share = |year: i64| {
                    samples
                        .iter()
                        .filter(|s| s.year == year && s.material_id == material.id as i64)
                        .map(|s| s.samples)
                        .sum::<i64>() as f64
                        * 100.0
                        / year_counts[&year] as f64
                };
                Some(share(recent[0]) - share(recent[1]))
            } else {
                None
            };
            let priority = if sufficient && count >= 5 {
                frequency.map(|f| estimate.map_or(f, |e| f * 0.6 + (100 - e) as f64 * 0.4))
            } else {
                None
            };
            json!({"slug":material.slug,"title":material.title,"subject":material.subject,"sample_count":count,
            "frequency_percent":frequency,"trend":trend,"priority_score":priority,"self_estimate":estimate,
            "evidence":if count>=5 && sufficient {"limited_descriptive"} else {"insufficient_data"}})
        })
        .collect();
    Ok(Json(
        json!({"status":if sufficient {"descriptive_only"} else {"insufficient_data"},
        "sample_count":total,"excluded_count":excluded,"years":years,"sources":sources,"topics":topics,
        "coverage_years":[2021,2024],"verification":"admin_attested",
        "notice":"Cakupan kisi-kisi bukan frekuensi soal. Persentase hanya menggambarkan korpus yang tersedia, bukan peluang soal berikutnya. Recall dan soal latihan dikecualikan. Estimasi pribadi bukan hasil pengukuran kemampuan."}),
    ))
}
