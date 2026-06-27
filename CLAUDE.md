# CampusMate — Claude Context

## Product Summary
CampusMate is an AI-powered multilingual student-query assistant for Indian colleges. It answers student questions from a college's own documents using RAG (Retrieval-Augmented Generation), responding in the student's preferred language.

## Tech Stack

### Backend
- **Runtime:** Python 3.12
- **Framework:** FastAPI
- **ORM:** SQLAlchemy 2.0 (sync)
- **DB Driver:** psycopg3
- **Validation:** Pydantic v2
- **Migrations:** Alembic
- **Auth:** python-jose (JWT), passlib[bcrypt]
- **AI/Embeddings:** google-generativeai — `text-embedding-004` (768 dims), `gemini-2.0-flash` for generation
- **PDF parsing:** pypdf
- **Vector search:** pgvector

### Frontend
- **Bundler:** Vite
- **Framework:** React + React Router
- **Styling:** Tailwind CSS
- **HTTP:** axios
- **PWA:** vite-plugin-pwa

### Infrastructure
- **Database:** Neon Postgres + pgvector extension
- **API hosting:** Render
- **Frontend hosting:** Vercel
- **Secrets:** All secrets in `.env`; never commit `.env`

## Conventions
- REST JSON APIs throughout
- JWT Bearer token authentication
- Python: `snake_case` for variables, functions, modules
- JavaScript/TypeScript: `camelCase` for variables and functions
- All secrets live in `.env`; `.env.example` documents required keys with empty values
- Alembic manages all schema changes (no `create_all` in production)

## Repo Layout
```
CampusMate/
├── backend/          # FastAPI application
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   └── ...
│   ├── alembic/
│   ├── requirements.txt
│   └── .env.example
└── frontend/         # Vite + React PWA
```

## API Endpoints

### Health
| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/health` | None | Liveness check → `{"status":"ok"}` |

### Auth
| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/auth/signup` | None | Register a new student; returns `Token` (201) |
| POST | `/auth/login` | None | Verify credentials; returns `Token` (200) |
| GET | `/auth/me` | Bearer | Returns `UserOut` for the token holder |

<!-- Append new endpoints here each day as they are built -->
