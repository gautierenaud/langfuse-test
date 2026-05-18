# Langfuse Python Demo (Docker Compose)

This project demonstrates how to trace a Python workflow with Langfuse.

## What it does

- Uses `@observe` decorators to trace function calls.
- Logs a full run (`langfuse_demo_run`) and nested steps:
  - `retrieve_context`
  - `generate_answer`
- If `OPENAI_API_KEY` is set, it performs a real OpenAI call through Langfuse's OpenAI integration.
- If `OPENAI_API_KEY` is not set, it still runs and produces a mock answer so you can validate tracing setup.

## Prerequisites

- Docker
- Docker Compose
- Langfuse project keys

## Quick start

1. Create your environment file:

   cp .env.langfuse.example .env.langfuse

2. Edit `.env.langfuse` and set:

   - `LANGFUSE_PUBLIC_KEY`
   - `LANGFUSE_SECRET_KEY`
   - `LANGFUSE_BASE_URL`
   - Optional: `OPENAI_API_KEY`

3. Run the demo:

   docker compose up --build

4. Open Langfuse and inspect traces from `langfuse_demo_run`.

## Run local self-hosted Langfuse stack (Docker Compose)

The main `docker-compose.yml` includes both the full local Langfuse stack and the demo app.

1. Copy stack env template:

   cp .env.langfuse.example .env.langfuse

2. Start Langfuse stack:

   docker compose --env-file .env.langfuse up -d

3. Open Langfuse UI:

   http://localhost:3000


Notes:
- Default bootstrap credentials are configured via `LANGFUSE_INIT_*` vars in `.env.langfuse.example`.
- Replace all placeholder secrets before using this beyond local development.

## Run Demo

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
set -a && source .env.langfuse && set +a
python app/main.py
```

or just

```
.venv/bin/python -m dotenv -f .env.langfuse run -- .venv/bin/python app/main.py
```

## Notes

- `LANGFUSE_BASE_URL` can target Langfuse Cloud or your self-hosted deployment.
- This demo focuses on instrumentation shape and local reproducibility.
