use crate::models::{PracticeAnswer, PracticeSession, TryoutQuestion};
use laravel::{
    db,
    model::{create, update},
    prelude::*,
};
use serde_json::{Value, json};
use std::collections::BTreeMap;

pub const SOURCE: &str = "https://data-jdih.menpan.go.id/dokumen/2026kepmenpanrb674.pdf";

pub fn policy() -> Value {
    json!({"version":"skd-2026-editorial-v2","content_version":"reasoning-v2","year":2026,"source_url":SOURCE,
      "source_title":"Kepmen PANRB 674/2026","counts":{"TWK":30,"TIU":35,"TKP":45},
      "duration_minutes":100,"accommodation_minutes":130,"maximum":{"TWK":150,"TIU":175,"TKP":225,"total":550},
      "general_thresholds":{"TWK":65,"TIU":80,"TKP":166},
      "notice":"Soal orisinal latihan, bukan soal asli atau bocoran BKN. Bobot opsi TKP merupakan rubrik editorial, belum dikalibrasi dengan penilaian BKN. Distribusi subtopik adalah rancangan latihan, bukan peluang keluar.",
      "evidence":"Korpus soal historis terverifikasi saat penyusunan: 0. Tidak tersedia dasar untuk mengklaim frekuensi atau probabilitas soal mendatang.",
      "variants":"330 butir dalam 3 paket; sebagian merupakan variasi parameter, premis atau konteks dari keluarga kompetensi yang sama. Paket bukan 330 kompetensi independen.",
      "accommodation_notice":"130 menit mencontoh ketentuan bagi pelamar disabilitas sensorik netra yang melamar kebutuhan khusus disabilitas; pilihan di sini hanya mode latihan."})
}

pub async fn start(
    user_id: u64,
    package: i64,
    category: &str,
    accommodation: bool,
) -> laravel::Result<PracticeSession> {
    db::transaction(async |_tx| {
        // Serializes creation across tabs so one participant cannot obtain overlapping active attempts.
        db::query!("SELECT id FROM users WHERE id={user_id} FOR UPDATE")
            .select_one()
            .await?
            .or_abort(404)?;
        if let Some(mut active) = PracticeSession::query()
            .filter(PracticeSession::user_id.eq(user_id) & PracticeSession::status.eq("active"))
            .first()
            .await?
        {
            if active.deadline_at > laravel::now().into() {
                return Ok(active);
            }
            active = lock(active.id, user_id).await?;
            finish(&mut active).await?;
        }
        let rows = TryoutQuestion::query()
            .filter(TryoutQuestion::package_index.eq(package))
            .order_by(TryoutQuestion::id.asc())
            .get()
            .await?;
        let mut questions: Vec<Value> = rows
            .iter()
            .map(|r| serde_json::from_str(&r.body))
            .collect::<Result<_, _>>()?;
        // Group sections in the CAT order; authored option order varies per family and package.
        questions.sort_by_key(|q| match q["subject"].as_str() {
            Some("TWK") => 0,
            Some("TIU") => 1,
            _ => 2,
        });
        if questions.len() != 110 {
            return Err(laravel::abort(503));
        }
        let duration = if accommodation { 130 } else { 100 };
        let started = laravel::now();
        let deadline = started.plus(duration.minutes());
        let mut rules = policy();
        rules["category"] = json!(category);
        create!(PracticeSession {
            user_id,
            package_index: package,
            status: "active",
            duration_minutes: duration,
            started_at: started,
            deadline_at: deadline,
            snapshot: serde_json::to_string(&questions)?,
            policy: serde_json::to_string(&rules)?
        })
        .await
    })
    .await
}

pub async fn lock(id: u64, user_id: u64) -> laravel::Result<PracticeSession> {
    db::query!("SELECT id FROM practice_sessions WHERE id={id} AND user_id={user_id} FOR UPDATE")
        .select_one()
        .await?
        .or_abort(404)?;
    PracticeSession::query()
        .filter(PracticeSession::id.eq(id))
        .first()
        .await?
        .or_abort(404)
}

pub async fn answers(id: u64) -> laravel::Result<Vec<PracticeAnswer>> {
    PracticeAnswer::query()
        .filter(PracticeAnswer::practice_session_id.eq(id))
        .order_by(PracticeAnswer::position.asc())
        .get()
        .await
}

pub fn score(questions: &[Value], answers: &[PracticeAnswer], category: &str) -> Value {
    let mut scores = BTreeMap::from([("TWK", 0_i64), ("TIU", 0), ("TKP", 0)]);
    let mut topics: BTreeMap<String, (i64, i64)> = BTreeMap::new();
    let (mut answered, mut best, mut partial, mut wrong) = (0, 0, 0, 0);
    for (i, q) in questions.iter().enumerate() {
        let chosen = answers
            .iter()
            .find(|a| a.position == (i + 1) as i64)
            .and_then(|a| a.selected_option);
        let points = chosen
            .and_then(|v| q["options"].get(v as usize))
            .and_then(|o| o["points"].as_i64())
            .unwrap_or(0);
        let subject = q["subject"].as_str().unwrap();
        *scores.get_mut(subject).unwrap() += points;
        let item = topics
            .entry(format!("{} · {}", subject, q["topic"].as_str().unwrap()))
            .or_default();
        item.0 += points;
        item.1 += 5;
        if chosen.is_some() {
            answered += 1;
            if points == 5 {
                best += 1;
            } else if subject == "TKP" {
                partial += 1;
            } else {
                wrong += 1;
            }
        }
    }
    let total: i64 = scores.values().sum();
    let (meets, thresholds) = match category {
        "cumlaude" | "diaspora" => (Some(total >= 311 && scores["TIU"] >= 85), json!({"total":311,"TIU":85})),
        "disability" | "papua" => (Some(total >= 286 && scores["TIU"] >= 60), json!({"total":286,"TIU":60})),
        "athlete" => (
            None,
            json!({"notice":"Mengacu peserta terendah pada kelompok pembanding; tidak dapat ditentukan dari simulasi tunggal."}),
        ),
        _ => (
            Some(scores["TWK"] >= 65 && scores["TIU"] >= 80 && scores["TKP"] >= 166),
            json!({"TWK":65,"TIU":80,"TKP":166}),
        ),
    };
    let mut topic_scores:Vec<Value>=topics.into_iter().map(|(topic,(earned,max))|json!({"topic":topic,"earned":earned,"maximum":max,"ratio":earned as f64/max as f64})).collect();
    topic_scores.sort_by(|a, b| a["ratio"].as_f64().partial_cmp(&b["ratio"].as_f64()).unwrap());
    json!({"scores":scores,"total":total,"maximum":550,"answered":answered,"unanswered":110-answered,
      "best_answers":best,"partial_tkp":partial,"wrong_twk_tiu":wrong,"category":category,
      "meets_reference":meets,"thresholds":thresholds,"topic_scores":topic_scores,
      "notice":"Perbandingan ambang batas latihan bukan keputusan kelulusan. Seleksi juga bergantung kategori, peringkat dan ketentuan resmi. Bobot TKP editorial; satu paket tidak mengukur seluruh kesiapan."})
}

pub async fn finish(session: &mut PracticeSession) -> laravel::Result<()> {
    if session.status == "completed" {
        return Ok(());
    }
    let questions: Vec<Value> = serde_json::from_str(&session.snapshot)?;
    let policy: Value = serde_json::from_str(&session.policy)?;
    let result = score(
        &questions,
        &answers(session.id).await?,
        policy["category"].as_str().unwrap_or("general"),
    );
    update!(session {
        status: "completed",
        finished_at: laravel::now(),
        result: serde_json::to_string(&result)?
    })
    .await?;
    Ok(())
}

pub async fn view(session: &PracticeSession) -> laravel::Result<Value> {
    let mut questions: Vec<Value> = serde_json::from_str(&session.snapshot)?;
    for (i, q) in questions.iter_mut().enumerate() {
        q["position"] = json!(i + 1);
        // Build a public allowlist instead of relying on authors to remember private fields.
        if session.status == "active" {
            *q = json!({"position":i+1,"subject":q["subject"],"topic":q["topic"],"prompt":q["prompt"],"figure":q["figure"],
              "options":q["options"].as_array().unwrap().iter().map(|o|json!({"text":o["text"],"figure":o["figure"]})).collect::<Vec<_>>()});
        }
    }
    let now: laravel::time::Timestamp = laravel::now().into();
    let mut data = serde_json::to_value(session)?;
    data["questions"] = json!(questions);
    data["answers"] = json!(answers(session.id).await?);
    data["policy"] = serde_json::from_str(&session.policy)?;
    data["result"] = match &session.result {
        Some(v) => serde_json::from_str(v)?,
        None => Value::Null,
    };
    data["server_now"] = json!(now);
    data["remaining_seconds"] = json!(if session.status == "active" {
        (session.deadline_at.as_second() - now.as_second()).max(0)
    } else {
        0
    });
    Ok(data)
}

pub async fn show(id: u64, user_id: u64) -> laravel::Result<Value> {
    db::transaction(async |_tx| {
        let mut session = lock(id, user_id).await?;
        if session.status == "active" && session.deadline_at <= laravel::now().into() {
            finish(&mut session).await?;
        }
        view(&session).await
    })
    .await
}

pub async fn save(id: u64, user_id: u64, position: i64, selected: Option<i64>, flagged: bool) -> laravel::Result<bool> {
    db::transaction(async |_tx| {
        let mut session = lock(id, user_id).await?;
        if session.status == "completed" {
            return Ok(false);
        }
        if session.deadline_at <= laravel::now().into() {
            finish(&mut session).await?;
            // Commit expiry before the HTTP layer returns 409; an error here would roll it back.
            return Ok(false);
        }
        if !(1..=110).contains(&position) {
            return Err(laravel::abort(422));
        }
        PracticeAnswer::update_or_create(
            PracticeAnswer::practice_session_id.eq(id) & PracticeAnswer::position.eq(position),
            create!(PracticeAnswer {
                practice_session_id: id,
                position,
                selected_option: selected,
                flagged
            }),
        )
        .await?;
        Ok(true)
    })
    .await
}

pub async fn submit(id: u64, user_id: u64) -> laravel::Result<Value> {
    db::transaction(async |_tx| {
        let mut session = lock(id, user_id).await?;
        finish(&mut session).await?;
        view(&session).await
    })
    .await
}
