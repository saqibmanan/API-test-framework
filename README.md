# API + UI Test Automation Framework (Python / PyTest / Requests / Selenium)

This repository is a **scalable template** for testing a web application's APIs (and optional UI smoke)
using **Python, PyTest, Requests, Selenium**, with **GitHub Actions CI**, **Allure + HTML reports**,
and **optional email notifications**.

> Default sample API used: [`https://reqres.in`](https://reqres.in) for GET/POST examples.

---

## Architecture Diagram

```mermaid
graph TD
    A[Developer writes tests<br/>PyTest + Requests + Selenium + POM] --> B[GitHub Repo]
    B --> C[GitHub Actions CI]
    C --> D[Setup Python & Install deps <br/>(pip, caching)]
    D --> E[Run Tests with PyTest]
    E --> F[Artifacts: JUnit XML, Allure Results, HTML Report]
    F --> G[Upload CI Artifacts]
    F --> H{Email notify?}
    H -->|If secrets present| I[Send email via SMTP or Action]
    E --> J{Status Check for Deploy?}
    J -->|Pass| K[Downstream job: Deploy / Merge]
    E --> L[Optional UI Smoke (Selenium)<br/>skips if UI_BASE_URL unset]
```

---

## Why this design scales

- **Separation of concerns**: `src/api` (client, endpoints, schemas) vs `tests/api` (scenarios). UI lives under `src/ui` + `tests/ui`.
- **Configurable environments** via environment variables (`BASE_URL`, timeouts, creds) — no hard-coded values.
- **Retry + session pooling** for flaky networks using `requests` + `HTTPAdapter`.
- **Data factories** with `faker` for robust, varied test data.
- **Contract checks** with JSON Schema (can be replaced with Pydantic or OpenAPI tools).
- **Fast parallelism** via `pytest-xdist` and tagging with markers (`api`, `ui`, `smoke`, `regression`, `contract`).
- **CI-ready** with reproducible installs, caching, and artifact uploads.
- **Reports**: JUnit XML (CI), **Allure** (rich), and **pytest-html** (single-file HTML).
- **Email integration** either via GitHub Action or Python `smtplib` script.

---

## Quick Start (Local)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run API tests against default BASE_URL=https://reqres.in
pytest -m api -n auto --alluredir=allure-results --junitxml=junit.xml --html=reports/report.html --self-contained-html
```

### Environment Variables

- `BASE_URL` → API base. Default: `https://reqres.in`
- `TIMEOUT` → Request timeout seconds. Default: `10`
- `UI_BASE_URL` → Optional UI under test (enables Selenium smoke). If absent, UI tests are skipped.
- `EMAIL_*` → (Optional) For local email sender script. In CI you can use GitHub Action secrets instead.

---

## Repo Layout

```
src/
  api/
    client.py
    endpoints/
      users.py
    schemas/
      users_create_response.json
  utils/
    config.py
    logger.py
    emailer.py
  data/
    factories.py
  ui/
    pages/
      base_page.py
      login_page.py

tests/
  api/
    test_users_get.py
    test_users_post.py
  ui/
    test_login_smoke.py

pytest.ini
requirements.txt
.github/workflows/ci.yml
```

---

## Run Only API or UI

```bash
pytest -m api
pytest -m ui
pytest -m "smoke and api"
```

---

## Reports

- **Allure**: `--alluredir=allure-results` then `allure serve allure-results` (locally, if allure CLI installed).
- **HTML**: `--html=reports/report.html --self-contained-html` (embedded single file).
- **JUnit**: `--junitxml=junit.xml` (CI friendly).

---

## Email Notifications

- **Option A (CI)**: Use the pre-wired step with `dawidd6/action-send-mail`. Provide secrets in repo settings.
- **Option B (Local/Python)**: `src/utils/emailer.py` can send a brief summary via SMTP.

---

## Extending

- Add new **endpoints** under `src/api/endpoints/` and schemas in `src/api/schemas/`.
- New **test suites** under `tests/api/` or `tests/ui/` with markers.
- Swap schemas with Pydantic models or OpenAPI-based validators (e.g., `schemathesis`).