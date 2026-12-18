# Customer support automation

Automate support for **Harbor & Pine**, a fictional home and outdoor shop. A poller reads a Gmail inbox, an AI pipeline classifies each email and drafts a reply from a knowledge base, and Python decides whether to send that reply or hand the thread to a person. Events, tickets, messages, and the knowledge base live in Supabase.

This repository follows the [Datalumina course](https://learn.datalumina.com/docs/customer-support-automation). The local project setup is in place: Python 3.13, dependencies, settings, and a FastAPI app that answers on `/health`. Gmail, the database, the pipeline, evals, the dashboard, and deployment come from the later chapters.

## Prerequisites

- Python 3.13 and [uv](https://docs.astral.sh/uv/)
- Git
- Node 22 or later (needed when you build the dashboard; this machine currently has Node 20)
- A new Gmail account for the demo inbox
- A Supabase project (free plan is enough)
- A Groq API key (or another provider key; switch with `LLM_PROVIDER`)
- A Hostinger VPS when you reach the deploy chapter

## Setup

```bash
uv sync
cp .env.example .env
```

`uv sync` creates `.venv` and installs the locked dependencies, including the dev group (Gmail login script, evals, and the notebook kernel). Fill in `.env` before you import `app.config`. The health check does not read those values.

| Variable | Purpose |
| --- | --- |
| `GOOGLE_CLIENT_ID` | OAuth client from Google Cloud |
| `GOOGLE_CLIENT_SECRET` | OAuth client secret |
| `GOOGLE_REFRESH_TOKEN` | Refresh token from the one-time Gmail login script |
| `DATABASE_URL` | Supabase **session pooler** URL (port 5432) |
| `LLM_PROVIDER` | Provider for model names that have no `:`. Default `groq` |
| `GROQ_API_KEY` | Groq API key. Pydantic AI reads this from the environment |
| `ANTHROPIC_API_KEY` | Claude API key, used when a model id starts with `anthropic:` |
| `CLASSIFIER_MODEL` | Model that classifies mail. Default `openai/gpt-oss-20b` |
| `AGENT_MODEL` | Model that drafts replies. Default `openai/gpt-oss-120b` |
| `REPLY_ALLOW_FROM` | Comma-separated senders the poller may answer. Empty replies to everyone |
| `REPLY_AFTER` | First day to answer, `YYYY-MM-DD`. Older mail stays in the inbox. Empty means no date limit |
| `POLL_INTERVAL_SECONDS` | How often the poller checks the inbox. Use `30` while building, `600` in real use |
| `DASHBOARD_USERNAME` | Dashboard login. Default `admin` |
| `DASHBOARD_PASSWORD` | Dashboard password |
| `PYDANTIC_AI_NO_BANNER` | Hides the Pydantic AI welcome banner. Leave as `1` |

`.env` and `credentials.json` are gitignored. Do not commit them.

## Run

```bash
uv run fastapi dev app/main.py
```

Open [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health). A working app returns:

```json
{"status":"ok"}
```

## Layout

```
app/
  config.py    # settings loaded from .env
  main.py      # FastAPI app and /health
scripts/       # one-time helpers (Gmail login comes later)
.env.example   # variable names, no secrets
```

`app/config.py` loads `.env` into the process so both the settings object and Pydantic AI see the same keys. Change `LLM_PROVIDER`, `CLASSIFIER_MODEL`, and `AGENT_MODEL` in `.env`. A model value with `:` is a full id (`groq:openai/gpt-oss-20b`) and ignores `LLM_PROVIDER`.

## Course chapters

Work through these in order. Each page ends with a check.

1. [Project setup](https://learn.datalumina.com/docs/customer-support-automation/project-setup) — done in this repo
2. [Gmail API access](https://learn.datalumina.com/docs/customer-support-automation/google-cloud)
3. [Gmail client](https://learn.datalumina.com/docs/customer-support-automation/gmail-client)
4. [Database](https://learn.datalumina.com/docs/customer-support-automation/database)
5. [Knowledge base](https://learn.datalumina.com/docs/customer-support-automation/knowledge-base)
6. [First reply](https://learn.datalumina.com/docs/customer-support-automation/first-reply)
7. [The poller](https://learn.datalumina.com/docs/customer-support-automation/poller)
8. [AI pipeline](https://learn.datalumina.com/docs/customer-support-automation/ai-pipeline)
9. [Evals](https://learn.datalumina.com/docs/customer-support-automation/evals)
10. [Dashboard](https://learn.datalumina.com/docs/customer-support-automation/dashboard)
11. [Server setup](https://learn.datalumina.com/docs/customer-support-automation/server-setup)
12. [Deploy with Docker](https://learn.datalumina.com/docs/customer-support-automation/deploy)
13. [Wrap up](https://learn.datalumina.com/docs/customer-support-automation/wrap-up)

The server only makes outgoing calls. Nothing on it is reachable from the internet except SSH from your IP. There are no webhooks, queues, or a public web port in this build.


"uv run fastapi dev app/main.py --host 127.0.0.1 --port 8000"
for running poller
uv run watchfiles "python -m app.poller" app .env