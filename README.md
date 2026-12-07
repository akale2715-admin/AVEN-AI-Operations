# AVEN AI Operations

A secure foundation for AVEN's internal operations assistant. This is an initial API scaffold, not yet an autonomous agent or a live WhatsApp/email integration.

## Stack
- FastAPI
- SQLAlchemy 2
- PostgreSQL
- Docker

## Run locally
1. Copy `.env.example` to `.env`.
2. Set a unique `APP_API_KEY` and a local PostgreSQL `DATABASE_URL`.
3. Run `docker compose up --build`.
4. Open `/docs`; check `/health`.

## API
- `GET /health` public health check.
- `POST /v1/tasks` API-key protected task intake.
- `GET /v1/tasks` API-key protected task list.

Pass `X-API-Key: <APP_API_KEY>` for protected routes.

## Railway deployment
Create a PostgreSQL service and an app service from this repository. Set `APP_ENV=production`, a strong random `APP_API_KEY`, and `DATABASE_URL` to the Railway Postgres reference. Expose the app on Railway's `PORT`. Verify the generated domain's `/health` endpoint before calling it live.

## Safety boundaries
- Never point this app at AVEN's existing Supabase project during initial setup.
- Keep this app's task database separate.
- No service-role key, database migrations, writes, seeds, or schema changes against the existing AVEN Supabase project.
- Any future Supabase connection must use a dedicated restricted SELECT-only credential and explicitly approved views/tables.
- Customer messages, supplier purchases, unusual pricing, contracts, payment-detail changes, and money movement require owner approval.
- Samuel must receive only the minimum role-based access needed for assigned work.
- Never report a payment, message, or deployment as successful without provider confirmation.

## Current limitations
No LLM provider, Gmail, WhatsApp, Supabase, background worker, or dashboard is connected yet. Add each integration in a separate reviewed milestone with secrets stored only in deployment environment variables.
