# Spatial API Reference

Base URL (API Gateway `dev` stage): `https://vzoydlfqvj.execute-api.us-east-1.amazonaws.com/dev`  
Custom domain prefix: `/v1/spatial`

> **Auth:** `POST /updateVolunteerLocation` and `POST /findNearbyVolunteers` enforce a `COGNITO_USER_POOLS` authorizer on API Gateway (`spatial-api`, stage `dev`). The REST API Cognito authorizer accepts the raw Cognito ID token in the `Authorization` header (as sent by the webapp); `ANY /{proxy+}` currently has `NONE`.

---

## 1. `POST /updateVolunteerLocation`

Stores or updates a volunteer's location using GPS coordinates (preferred) or an `address` fallback (geocoded via Nominatim).

```bash
curl -X POST https://vzoydlfqvj.execute-api.us-east-1.amazonaws.com/dev/updateVolunteerLocation \
  -H "Content-Type: application/json" \
  -H "Authorization: <COGNITO_ID_TOKEN>" \
  -d '{
    "user_id": "volunteer-123",
    "latitude": 37.3382,
    "longitude": -121.8863
  }'
```

- **200 OK:**
  ```json
  {
    "message": "Location updated successfully",
    "data": {
      "latitude": 37.3382,
      "longitude": -121.8863
    }
  }
  ```
- **400 Bad Request:** `{"error": "<SAAYAM-10001..10007 validation message>"}`
- **500 Internal Server Error:** `{"error": "SAAYAM-10500: Failed to process location..."}`

---

## 2. `POST /findNearbyVolunteers`

Finds nearest volunteers within a radius using PostGIS (`ST_DWithin` / `ST_Distance`).

```bash
curl -X POST https://vzoydlfqvj.execute-api.us-east-1.amazonaws.com/dev/findNearbyVolunteers \
  -H "Content-Type: application/json" \
  -H "Authorization: <COGNITO_ID_TOKEN>" \
  -d '{
    "latitude": 37.3382,
    "longitude": -121.8863,
    "radius": 10,
    "unit": "km",
    "limit": 20,
    "is_calamity": false
  }'
```

**Parameters & defaults:**
- `latitude`, `longitude` (required): finite numbers (`-90..90`, `-180..180`; booleans rejected)
- `unit` (optional, default `"km"`): `"km"` or `"miles"`
- `radius` (optional, default `25` km): effective radius must be `> 0` and `<= 1000` km
- `radius_km` (optional, legacy): takes precedence over `radius` and is interpreted in kilometers
- `is_calamity` (optional, default `false`): truthy values override the search radius to `200` km
- `limit` (optional, default `10`): integer `1..50`

**Responses:**
- **200 OK:**
  ```json
  {
    "volunteers": [
      { "user_id": "volunteer-123" }
    ]
  }
  ```
- **400 Bad Request:** `{"error": "<SAAYAM-10001, 10004, 10006, 10007, 10009, 10010, or 10011>"}`
- **500 Internal Server Error:** `{"error": "SAAYAM-10502: Failed to find volunteers..."}`

---

## 3. `GET /getVolunteerLocation`

Returns the latest stored location for a `user_id`.

```bash
curl "https://vzoydlfqvj.execute-api.us-east-1.amazonaws.com/dev/getVolunteerLocation?user_id=volunteer-123"
```

- **200 OK:**
  ```json
  {
    "user_id": "volunteer-123",
    "latitude": 37.3382,
    "longitude": -121.8863,
    "last_updated": "2026-12-04T18:30:00+00:00"
  }
  ```
- **400 Bad Request:** `{"error": "SAAYAM-10002: User ID is required..."}`
- **404 Not Found:** `{"error": "SAAYAM-10005: User location not found..."}`
- **500 Internal Server Error:** `{"error": "SAAYAM-10501: Failed to get location..."}`
