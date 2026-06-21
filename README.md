# Mailer — Python email management (training repo)

Lightweight Mailer demo project used for exercises with GitHub Copilot Skills and Agents.

## Overview
This repository demonstrates how to structure Copilot Instructions, Skills, and Agents for a Python Mailer project. It includes:
- business logic under `mailer/`
- Flask templates under `templates/`
- static assets under `static/` (if added)
- tests under `tests/`
- Copilot skills in `.copilot/skills/`
- Agents in `.agents/`

## Quickstart
1. Create a virtual environment (recommended):

```bash
python -m venv .venv
source .venv/bin/activate    # macOS / Linux
.venv\Scripts\activate     # Windows (PowerShell)
```

2. Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Run tests:

```bash
python -m pytest -q
```

## Skills and Agents
- Skills are under `.copilot/skills/` and contain `.promptyaml` + `SKILL.md` documentation. Current skills include:
  - `email-validation` — email format validators and tests
  - `mailer-complete-testing` — test templates and coverage guidance
  - `email-templates` — templates inheritance, substitution and testing

- Agents are under `.agents/`. Current agent:
  - `docs-generator-agent.yaml` — specification for an agent that generates documentation from code and tests.

## CI
A GitHub Actions workflow is included at `.github/workflows/ci.yml` and runs `pytest` on push/PR.

## Contributing
- Follow the guidelines in `copilot-instructions.md` for code style, testing and security.
- Use skills (eg. `@copilot use email-validation skill`) to generate patterns and tests before implementing.

## License
This training repository has no license file. Add one if you intend to publish or reuse code.
