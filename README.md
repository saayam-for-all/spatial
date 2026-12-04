# Spatial

Saayam's **Spatial** microservice stores volunteer locations in PostgreSQL + PostGIS and finds nearby volunteers for in-person help requests.

## Architecture & Deployment

- **Entry point (AWS Lambda):** `geoSpatialAPI` (`us-east-1`, Python 3.13, `lambda_function.lambda_handler` → `app.py` via `serverless_wsgi`)
- **API Gateway:** `spatial-api` (`vzoydlfqvj`, stage `dev`), stripping `/v1/spatial` and `/dev/spatial/v0.0.1`
- **Database:** PostgreSQL + PostGIS (`<DB_SCHEMA>.volunteer_locations`)

For full AWS, branch, and contract details, see:
- [`API.md`](./API.md) — HTTP endpoints and examples
- [`docs/INTEGRATION_CONTRACTS.md`](./docs/INTEGRATION_CONTRACTS.md) — Request/response & DB contracts
- [`docs/DEPLOYMENT_FACTS.md`](./docs/DEPLOYMENT_FACTS.md) — Verified AWS Lambda, API Gateway, and IAM/SSM facts
- [`docs/BRANCHES.md`](./docs/BRANCHES.md) — Branching policy (PRs target `test`)

## Project Structure

- `app.py` — Flask routes (`/updateVolunteerLocation`, `/findNearbyVolunteers`, `/getVolunteerLocation`)
- `lambda_function.py` — AWS Lambda handler bridging API Gateway to Flask
- `location.py` — Geocoding (Nominatim), DB connection, and PostGIS queries
- `sql_query.py` — Parameterized SQL builders and schema identifier validation
- `get_volunteer_location.py` — Latest volunteer location lookup
- `config.py` — DB config (`get_db_config()`) and validation constants
- `aws_param_store.py` — Optional DB credentials from AWS SSM Parameter Store

## Local Setup & Tests

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt -r requirements-dev.txt
   ```
3. Configure `.env` from `.env.example` and run the test suite:
   ```bash
   pytest
   ```
4. Run the Flask app locally:
   ```bash
   python app.py
   ```

## Database Credentials

By default the app reads `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` and `DB_PASSWORD`.

To use AWS SSM Parameter Store instead, set `PARAM_STORE_PARAM_NAME` to a `SecureString` parameter holding a JSON object with the keys `HOST`, `PORT`, `USERNAME`, `PASSWORD`, `DATABASE NAME` and optionally `SSL` (a PostgreSQL `sslmode`). `DB_SCHEMA` is still read from the environment. The Lambda role needs `ssm:GetParameter` (plus `kms:Decrypt` for a customer-managed key). A successful lookup is cached until the process restarts.
