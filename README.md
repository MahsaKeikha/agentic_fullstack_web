# F15 | Agentic Full Stack Web

A reference implementation of a governed multi-agent system for web product design and full-stack engineering planning. The repository demonstrates how specialized agents can collaborate across product framing, UX design, frontend architecture, backend architecture, API contracts, data modeling, integration planning, review, and a final human ship gate.

This repository is part of the Agentic AI Library and is intended for education, engineering practice, architecture study, web-product prototyping, and adaptation into larger software delivery systems.

## What this system does

The workflow starts from an application brief and turns it into a structured implementation package. It is designed to keep product goals, user experience, frontend concerns, backend services, API boundaries, data design, and integration sequencing visible as separate artifacts.

A typical run can:

- clarify users, goals, scope, and non-goals
- define primary user flows and accessibility considerations
- outline pages, components, and frontend state
- define backend services, authentication boundaries, and background jobs
- specify API routes, payloads, and error behavior
- outline entities and storage requirements
- combine the frontend and backend plans into an implementation sequence
- perform a final design and engineering review
- stop before the package is treated as ready to implement or release until a human explicitly passes the ship gate

The repository produces design and engineering plans. It does not independently deploy a production application.

## Multi-agent architecture

| Agent | Responsibility | Typical output |
|---|---|---|
| Product Agent | Define users, goals, scope, requirements, and non-goals | product note |
| UX Agent | Define flows, layout direction, interaction, and accessibility considerations | UX note |
| Frontend Agent | Define pages, components, client state, and frontend responsibilities | frontend specification |
| Backend Agent | Define services, authentication boundaries, jobs, and server responsibilities | backend specification |
| API Agent | Define routes, payloads, contracts, and error behavior | API specification |
| Data Agent | Define entities, relationships, and storage assumptions | data specification |
| Fullstack Agent | Reconcile frontend and backend plans and define integration sequencing | full-stack implementation draft |
| Reviewer Agent | Review completeness, consistency, risks, and readiness | web-system review |

## Workflow

A typical application moves through product framing, UX design, frontend planning, backend planning, API specification, data modeling, full-stack integration, and review. The final artifact is held at the human ship gate until a qualified engineer accepts the remaining assumptions and risks.

The architecture prevents a frontend or backend proposal from being treated as complete while critical product, data, integration, or accessibility concerns remain unresolved.

## Repository structure

```text
agentic_fullstack_web/
  README.md
  config.py
  memory.py
  llm_client.py
  orchestrator.py
  run_app.py
  agents/
    product_agent.py
    ux_agent.py
    frontend_agent.py
    backend_agent.py
    api_agent.py
    data_agent.py
    fullstack_agent.py
    reviewer_agent.py
  tools/
  checklists/ship_gate.md
  examples/sample_app/
    briefs/
    notes/
    specs/
    drafts/
    exports/
```

## Quick start

```bash
python3 run_app.py --app task-board --offline
```

Live execution:

```bash
export ANTHROPIC_API_KEY=your_key_here
python3 run_app.py --app task-board --live
```

Offline mode is useful for studying orchestration and artifact generation without an external model API.

## Inputs and outputs

Typical inputs include an application brief, target users, product goals, constraints, authentication needs, integration requirements, data assumptions, accessibility requirements, and delivery constraints.

The sample application can produce artifacts such as:

```text
notes/task-board_product.md
notes/task-board_ux.md
specs/task-board_frontend.md
specs/task-board_backend.md
specs/task-board_api.md
specs/task-board_data.md
drafts/task-board_fullstack.md
exports/task-board_web_pack.md
```

The system prepares implementation guidance. It does not autonomously deploy code, create production infrastructure, modify databases, release credentials, or authorize a launch.

## Human ship gate

The repository includes `checklists/ship_gate.md` as the final boundary. Before a package is treated as implementation-ready, a human reviewer should confirm product requirements, UX assumptions, frontend and backend compatibility, API and data consistency, authentication and security boundaries, operational considerations, and unresolved risks.

Passing `--ship` records human approval within the workflow. It is not production deployment authorization.

## Governance boundaries

A production adaptation should keep deployment, database migrations, credential changes, production configuration, security-policy changes, and external release behind explicit engineering controls.

## How to use this repository as a reference

Reusable patterns include cross-functional agent decomposition, artifact-based handoffs between product and engineering roles, explicit interface design, separation of data modeling from API design, full-stack reconciliation before review, and a human gate before implementation or release.

## Extension points

Common extensions include codebase retrieval, design-system integration, Figma context, OpenAPI generation, database schema generation, security review, testing agents, performance budgets, accessibility testing, infrastructure planning, CI integration, pull-request generation, and deployment connectors behind authorization gates.

## Evaluation strategy

Useful evaluation dimensions include requirement coverage, UX completeness, frontend and backend consistency, API contract quality, data-model coherence, security-boundary coverage, integration-plan usefulness, reviewer defect detection, and correct enforcement of the ship gate.

## Appropriate use

Good uses include web architecture education, full-stack planning, product-engineering handoff design, internal prototyping, and research into governed multi-agent software development.

## Design principle

A web application is a coordinated system of product decisions, user flows, interfaces, services, and data. Separating those concerns into specialized agents creates clearer handoffs and more reviewable engineering plans than treating full-stack design as a single generation task.
