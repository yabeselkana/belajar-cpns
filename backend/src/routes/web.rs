use laravel::prelude::*;

use crate::http::handlers::{accounts, dashboard, participants, profiles, registrations, sessions};
use crate::http::handlers::{historical_questions, material_analysis, material_reviews, materials};
use crate::http::handlers::{practice_answers, practice_submissions, tryouts};
use laravel::auth::Authenticate;
use laravel::http::middleware::Throttle;
use serde_json::json;

pub fn routes(route: &mut Router) {
    route.get("/", async || {
        Json(json!({ "name": "CPNS Smart Learning", "api": "/api/v1" }))
    });
    route.prefix("/api/v1").group(|route| {
        route.get("/csrf-cookie", async || Json(json!({ "status": "ready" })));
        route
            .post("/register", registrations::store)
            .middleware(Throttle::per_minute(5).bucket("registration"));
        route
            .post("/login", sessions::store)
            .middleware(Throttle::per_minute(20).bucket("login-requests"));
        route.middleware(Authenticate).group(|route| {
            route.get("/me", accounts::show);
            route.post("/logout", sessions::destroy);
            route.put("/profile", profiles::update);
            route.get("/dashboard", dashboard::show);
            route.get("/admin/participants", participants::index);
            route.get("/materials", materials::index);
            route.get("/materials/{slug}", materials::show);
            route
                .post("/materials/{slug}/review", material_reviews::store)
                .middleware(Throttle::per_minute(30).bucket("material-reviews"));
            route.get("/material-analysis", material_analysis::index);
            route.get("/tryouts", tryouts::index);
            route.post("/practice-sessions", tryouts::store);
            route.get("/practice-sessions/{id}", tryouts::show);
            route.put("/practice-sessions/{id}/answers/{position}", practice_answers::update);
            route.post("/practice-sessions/{id}/submission", practice_submissions::store);
            route
                .post("/admin/historical-questions", historical_questions::store)
                .middleware(Throttle::per_minute(30).bucket("historical-import"));
        });
    });

    route.fallback(async || laravel::abort(404));
}
