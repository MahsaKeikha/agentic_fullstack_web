# Agentic Full Stack Web (Design + Frontend + Backend)

Multi agent workflow for a **web designer and full stack developer**: product brief, UX notes, frontend plan, backend plan, API contract, data model, integration checklist, and a human ship gate before anything is treated as ready to build or deploy.

This produces design and engineering **plans and specs**. It does not deploy production systems by itself.

## Quick start

```bash
cd agentic_fullstack_web
python3 run_app.py --app task-board --offline
```

Live (optional):

```bash
export ANTHROPIC_API_KEY=sk-...
python3 run_app.py --app task-board --live
```

## Agents

| Agent | Role |
|-------|------|
| Product | Goals, users, scope, non goals |
| UX designer | Flows, layout, accessibility notes |
| Frontend | Components, state, pages |
| Backend | Services, auth boundaries, jobs |
| API | Routes, payloads, errors |
| Data | Entities and storage notes |
| Full stack | Integration and sequencing |
| Reviewer | Spec review and ship checklist |

## Human gate

Nothing is marked ready to implement or release unless you pass `--ship`.
