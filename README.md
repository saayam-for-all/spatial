# Spatial

Saayam's **Spatial** microservice stores volunteer locations in PostgreSQL + PostGIS and finds nearby volunteers for in-person help requests.

## Architecture & Deployment

- **Entry point (AWS Lambda):** `geoSpatialAPI` (`us-east-1`, Python 3.13 / `x86_64`, `lambda_function.lambda_handler` → `app.py` via `serverless_wsgi`)
- **API Gateway:** `spatial-api` (`vzoydlfqvj`, stage `dev`), stripping `/v1/spatial` and `/dev/spatial/v0.0.1`
- **Database:** PostgreSQL + PostGIS (`<DB_SCHEMA>.volunteer_locations`, default schema `virginia_dev_saayam_rdbms`)

For full AWS, branch, testing, and contract details, see:
- [`API.md`](./API.md) — HTTP endpoints, defaults, response shapes, and examples
- [`docs/INTEGRATION_CONTRACTS.md`](./docs/INTEGRATION_CONTRACTS.md) — Request/response & DB contracts
- [`docs/DEPLOYMENT_FACTS.md`](./docs/DEPLOYMENT_FACTS.md) — Verified AWS Lambda, API Gateway, and IAM/SSM facts
- [`docs/BRANCHES.md`](./docs/BRANCHES.md) — Branching policy (PRs target `test`)
- [`docs/BRANCH_INVENTORY.md`](./docs/BRANCH_INVENTORY.md) — Remote branch inventory and cleanup status
- [`docs/MATCHING_IMPROVEMENTS.md`](./docs/MATCHING_IMPROVEMENTS.md) — Nearby-volunteer matching design proposal (SP-W2-009)
- [`docs/testing/REGRESSION_W2.md`](./docs/testing/REGRESSION_W2.md) — Week 2 regression & CI test summary
- [`docs/testing/BASELINE_W1.md`](./docs/testing/BASELINE_W1.md) — Week 1 testing baseline
- [Spatial GitHub Wiki](https://github.com/saayam-for-all/spatial/wiki) — Onboarding, active Lambda overview, branch policy, and error codes

## Project Structure

- `app.py` — Flask routes (`/updateVolunteerLocation`, `/findNearbyVolunteers`, `/getVolunteerLocation`)
- `lambda_function.py` — Active AWS Lambda handler (`geoSpatialAPI`) bridging API Gateway to Flask
- `location.py` — Geocoding (Nominatim), DB connection, and PostGIS queries
- `sql_query.py` — Parameterized SQL builders and schema identifier validation
- `sql/find_nearest_volunteers.sql` — PostGIS proximity query template
- `get_volunteer_location.py` — Latest volunteer location lookup
- `config.py` — DB config (`get_db_config()`), validation constants, and `SAAYAM-*` error messages
- `aws_param_store.py` — Optional DB credentials from AWS SSM Parameter Store
- `test_*.py` — Unit, security, contract, regression, and PostGIS integration tests

## Local Setup & Tests

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt -r requirements-dev.txt
   ```
3. Configure `.env` from `.env.example` and run the hermetic unit test suite (matches CI):
   ```bash
   python -m pytest -v -m "not integration"
   ```
   To also run DB-backed PostGIS integration tests (`test_integration_db.py`), provision a local PostGIS instance with `tests/sql/setup_local.sql` and run:
   ```bash
   python -m pytest -v -m integration
   ```
4. Run the Flask app locally:
   ```bash
   python app.py
   ```

## Database Credentials

By default the app reads `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` and `DB_PASSWORD`.

To use AWS SSM Parameter Store instead, set `PARAM_STORE_PARAM_NAME` to a `SecureString` parameter holding a JSON object with the keys `HOST`, `PORT`, `USERNAME`, `PASSWORD`, `DATABASE NAME` and optionally `SSL` (a PostgreSQL `sslmode`). `DB_SCHEMA` is still read from the environment. The Lambda role needs `ssm:GetParameter` (plus `kms:Decrypt` for a customer-managed key). A successful lookup is cached until the process restarts.
