use laravel::auth::policy;
use laravel::auth::{Authenticatable, RememberToken};
use laravel::hash::PasswordHash;
use laravel::model::{Faker, IntoCreate, create, factory, model};
use laravel::time::Timestamp;

#[model]
#[derive(Authenticatable)]
pub struct User {
    pub id: u64,
    #[default]
    pub role_id: u64,
    pub name: String,
    pub email: String,
    pub email_verified_at: Option<Timestamp>,
    #[serde(skip)]
    pub password: PasswordHash,
    #[serde(skip)]
    pub remember_token: Option<RememberToken>,
    pub created_at: Timestamp,
    pub updated_at: Timestamp,
}

impl User {
    pub const PARTICIPANT: u64 = 1;
    pub const MENTOR: u64 = 2;
    pub const SUPER_ADMIN: u64 = 3;

    pub fn role_name(&self) -> &'static str {
        match self.role_id {
            Self::PARTICIPANT => "participant",
            Self::MENTOR => "mentor",
            Self::SUPER_ADMIN => "super_admin",
            _ => "unknown",
        }
    }
}

pub struct UserPolicy;

#[policy]
impl UserPolicy {
    pub fn view_participants(user: &User) -> bool {
        user.role_id == User::SUPER_ADMIN
    }

    pub fn manage_profile(user: &User) -> bool {
        user.role_id == User::PARTICIPANT
    }
}

#[factory(User)]
pub struct UserFactory;

impl UserFactory {
    fn definition(fake: &mut Faker) -> impl IntoCreate<User> {
        create!(User {
            name: fake.name(),
            email: fake.unique().email(),
            email_verified_at: laravel::now(),
            password: "password",
        })
    }

    pub fn unverified(self) -> Self {
        self.state(|user, _| user.email_verified_at(None::<Timestamp>))
    }
}
