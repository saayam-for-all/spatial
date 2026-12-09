# Spatial — Integration Contracts

**Task:** SP-W1-011 (P1)  
**Owner:** Team Lead (@Tanmay-Godse) — covering Engineer 4  
**Last updated:** 2026-12-04  

---

## 1. Entry Point & Auth

- **Active Lambda:** `geoSpatialAPI` (`us-east-1`, `lambda_function.lambda_handler` → `app.py` via `serverless_wsgi`)
- **API Gateway:** `spatial-api` (`vzoydlfqvj`, stage `dev`)
- **Base paths stripped by `lambda_function.py`:** `/v1/spatial`, `/dev/spatial/v0.0.1`
- **Auth:** `POST /updateVolunteerLocation` and `POST /findNearbyVolunteers` require a **`COGNITO_USER_POOLS`** authorizer on API Gateway (frontend attaches the Cognito token). `ANY /{proxy+}` has `NONE`.

---

## 2. HTTP Endpoints

### 2.1 `POST /v1/spatial/updateVolunteerLocation`

Stores or updates a volunteer's current location. Supports GPS coordinates (preferred) or an `address` fallback (geocoded via Nominatim).

**Request (`application/json`):**

```json
{
  "user_id": "string (required)",
  "latitude": 37.3382,
  "longitude": -121.8863,
  "address": "optional fallback string if latitude/longitude omitted"
}
```

- `latitude`: `-90` to `90` (number)
- `longitude`: `-180` to `180` (number)

**Responses:**
- `200 OK`: `{"message": "Location updated successfully", "data": {"latitude": 37.3382, "longitude": -121.8863}}`
- `400 Bad Request`: `{"error": "<validation message>"}` (missing/invalid JSON, `user_id`, coordinates, or unresolvable address)
- `500 Internal Server Error`: `{"error": "<process failed>"}` (DB insert/update rolled back)

---

### 2.2 `POST /v1/spatial/findNearbyVolunteers`

Finds nearest available volunteers using PostGIS.

**Request (`application/json`):**

```json
{
  "latitude": 37.3382,
  "longitude": -121.8863,
  "radius": 10,
  "unit": "km",
  "limit": 20,
  "is_calamity": false
}
```

- `latitude`, `longitude` (required): finite numbers in `[-90, 90]` and `[-180, 180]`.
- `unit` (optional, default `"km"`): `"km"` or `"miles"`.
- `radius` (optional, default `25` km): search radius in `unit` (effective value must be `> 0` and `<= 1000` km).
- `radius_km` (optional, legacy): if provided, takes precedence over `radius` and is treated as km.
- `is_calamity` (optional, default `false`): if truthy, overrides radius to `CALAMITY_RADIUS_KM` (`200` km).
- `limit` (optional, default `10`): integer `1..50` (`config.MAX_SEARCH_LIMIT`).

**Responses:**
- `200 OK`: `{"volunteers": [{"user_id": "..."}]}`
- `400 Bad Request`: `{"error": "<validation message>"}`
- `500 Internal Server Error`: `{"error": "<find failed>"}`

---

### 2.3 `GET /v1/spatial/getVolunteerLocation`

Fetches the latest stored location for a volunteer.

**Query Parameters:**
- `user_id` (required)

**Responses:**
- `200 OK`: `{"user_id": "...", "latitude": 37.3382, "longitude": -121.8863, "last_updated": "<ISO-8601 timestamp or null>"}`
- `400 Bad Request`: `{"error": "SAAYAM-10002: User ID is required..."}`
- `404 Not Found`: `{"error": "SAAYAM-10005: User location not found..."}`
- `500 Internal Server Error`: `{"error": "SAAYAM-10501: Failed to get location..."}`

---

## 3. Database Contract

- **Engine:** PostgreSQL + PostGIS
- **Schema:** `DB_SCHEMA` env var (defaults to `virginia_dev_saayam_rdbms`, validated as a single unquoted identifier)
- **Table:** `<schema>.volunteer_locations`
  - `user_id`: volunteer identifier
  - `curr_loc`: `GEOGRAPHY(Point, 4326)` inserted via `ST_GeogFromText('SRID=4326;POINT(lon lat)')`
  - Upsert behavior is handled by a database trigger on insert.
