# Spatial — Deployment Facts

**Task:** SP-W1-002 (P0)  
**Owner:** Team Lead (@Tanmay-Godse) — covering Engineer 4 until assigned  
**Last updated:** 2026-12-04  
**Tracking:** [#47](https://github.com/saayam-for-all/spatial/issues/47)

Status labels used below:

| Label | Meaning |
| --- | --- |
| **Verified** | Confirmed from repository source, Git history, or an admin decision recorded on #47 |
| **Unknown** | Needs AWS console / DevSecOps / frontend confirmation |
| **Decision** | Organization process rule recorded on #47 (2026-11-10) |

---

## 1. Branch and merge policy

| Fact | Status | Source |
| --- | --- | --- |
| Default working branch is **`test`** | **Decision** | [#47](https://github.com/saayam-for-all/spatial/issues/47) (2026-11-10) |
| Team Lead merges into **`dev`** and **`main`** | **Decision** | [#47](https://github.com/saayam-for-all/spatial/issues/47) (2026-11-10) |
| Engineers open pull requests against **`test`** | **Decision** | Follows default-branch rule |
| `main` currently contains primarily README and LICENSE | **Verified** | Git history on `main` (`e322083`) |
| Sprint security, reliability, testing, and documentation updates through PR #78 are on `test` (`f1b2d66`); `dev` (`bbcc977`) has PRs #43–#45, #48, #53 (geocoder timeout), and #56 (authorization findings) | **Verified** | GitHub pull requests |

See also: [`docs/BRANCHES.md`](./BRANCHES.md).

---

## 2. Lambda handlers in this repository

Inventory of every `lambda_handler` defined in the repository:

| # | File | Handler string (typical) | Purpose | Likely status |
| --- | --- | --- | --- | --- |
| A | [`lambda_function.py`](../lambda_function.py) | `lambda_function.lambda_handler` | Bridges API Gateway to Flask (`serverless_wsgi`). Strips `/v1/spatial` and `/dev/spatial/v0.0.1`, then routes to `app.py`. | **Verified Active** — live target for `geoSpatialAPI` (`us-east-1`); see AWS inventory table below |
| B | [`find_nearest_volunteers.py`](../find_nearest_volunteers.py) | `find_nearest_volunteers.lambda_handler` | Standalone POST nearby-volunteer search using tile-based lookup and older `user_location` / `users` tables | Legacy — not bound to any active `us-east-1` Lambda; confirm unused with frontend before deleting |
| C | [`get_user_location.py`](../get_user_location.py) | `get_user_location.lambda_handler` | Standalone GET location by `user_id` path parameter; older schema | Legacy — not bound to any active `us-east-1` Lambda; confirm unused with frontend before deleting |
| D | [`put_user_location.py`](../put_user_location.py) | `put_user_location.lambda_handler` | Standalone POST location update (IP / address); older schema | Legacy — not bound to any active `us-east-1` Lambda; confirm unused with frontend before deleting |

Flask routes served when handler A is configured ([`app.py`](../app.py)):

| Method | Path (after prefix strip) | Purpose |
| --- | --- | --- |
| POST | `/updateVolunteerLocation` | Save volunteer location (GPS or address) |
| POST | `/findNearbyVolunteers` | Nearby search via PostGIS helper |
| GET | `/getVolunteerLocation` | Latest location for a `user_id` |

### Historical deployment clue (not live proof)

| Fact | Status | Source |
| --- | --- | --- |
| Branch `lambda-ci-test-sudarshan` referenced Lambda **`saayam-geo-spatial-lambda`** (`us-east-1`), Python 3.9, handler **`find_nearest_volunteers.lambda_handler`** | **Verified** (Git history only) | Branch audit / [#47](https://github.com/saayam-for-all/spatial/issues/47) |
| Whether that function still exists or still uses that handler | **Verified (Not found)** | Checked `us-east-1` on 2026-12-04 — `saayam-geo-spatial-lambda` does not exist |

### AWS Lambda inventory (`us-east-1`, Verified 2026-12-04)

| Function name | Runtime / Arch | Handler | Triggers | Last modified | Status |
| --- | --- | --- | --- | --- | --- |
| **`geoSpatialAPI`** | Python 3.13 / x86_64 | `lambda_function.lambda_handler` | 8 API Gateway triggers (`spatial-api` + stale) | ~8 months ago | **Active** (live `v1/spatial` target; `psycopg2` layer v2; note: deployed `lambda_function.py` strips `/dev` & `/v1/spatial` and adds CORS headers, whereas repo strips `/dev/spatial/v0.0.1` & `/v1/spatial` without CORS) |
| `updatedgeospatialapi` | Python 3.14 / arm64 | `lambda_function.lambda_handler` | None | ~10 months ago | **Inactive / Stale** (candidate for deletion) |
| `spatial-dev` | Python 3.11 / x86_64 | `handler.lambda_handler` (Zappa) | None | ~2 years ago | **Inactive / Stale** (candidate for deletion) |
| `saayam-geo-spatial-lambda` | — | — | — | — | **Not found** in `us-east-1` |

### Follow-up once AWS is checked

Per admin guidance on [#47](https://github.com/saayam-for-all/spatial/issues/47):

1. If a function or handler is **not active**, remove it (AWS configuration, and eventually unused repository code).
2. If a function or handler **is active**, publish a wiki page describing it.
3. For standalone Lambdas (B–D): confirm whether each is **stale (delete)** or **still used by the frontend** (AWS inventory plus frontend confirmation).

---

## 3. API Gateway and Cognito

| Fact | Status | Source |
| --- | --- | --- |
| Clients call `v1/spatial/...` (webapp and mobileapp endpoint maps) | **Verified** | Client `endpoints.json` (see SP-W1-011) |
| Cognito authentication and authorization are owned by the **frontend** team | **Decision** | [#47](https://github.com/saayam-for-all/spatial/issues/47) (2026-11-10) |
| Whether the Spatial API Gateway stage still requires a Cognito authorizer on the Spatial side | **Verified** | `spatial-api` (`vzoydlfqvj`, stage `dev`) has `COGNITO_USER_POOLS` on `POST /updateVolunteerLocation` and `POST /findNearbyVolunteers`; `ANY /{proxy+}` has `NONE` |
| Authorizer type / name on `v1/spatial` today | **Verified** | `COGNITO_USER_POOLS` on `POST /updateVolunteerLocation` and `POST /findNearbyVolunteers` (`vzoydlfqvj`, stage `dev`); `NONE` on `ANY /{proxy+}` |

---

## 4. Credentials, Parameter Store, and secrets

| Fact | Status | Source |
| --- | --- | --- |
| Database configuration print statements removed from `test` / `dev` | **Verified** | [PR #43](https://github.com/saayam-for-all/spatial/pull/43) |
| Rotate the database password because of those prints | **Not required** (database refreshed) | [#46](https://github.com/saayam-for-all/spatial/issues/46) (closed) |
| Branch `AWSintegration` includes an SSM helper; example parameter path `/dev/saayam/db/Virginia/Spatial/user` | **Verified** (code on branch) | [`AWSintegration`](https://github.com/saayam-for-all/spatial/tree/AWSintegration) |
| Whether SSM is live for the **currently deployed** Lambda | **Unknown** (blocked on IAM) | `TanmayG` lacks `ssm:DescribeParameters`; `geoSpatialAPI` does not use SSM yet |
| Lambda IAM permissions for `ssm:GetParameter` / `kms:Decrypt` | **Verified (Missing)** | `geoSpatialAPI-role-2xvfn4j0` only has `AWSLambdaBasicExecutionRole` (CloudWatch Logs); needs `ssm:GetParameter` + `kms:Decrypt` for SP-W1-013 |

---

## 5. CloudWatch

| Fact | Status | Source |
| --- | --- | --- |
| CloudWatch access can be granted once an active Lambda is identified | **Decision** | [#47](https://github.com/saayam-for-all/spatial/issues/47) (2026-11-10) |
| Team Lead will request access by naming specific function(s) after inventory | **Ready** | Active function identified: **`geoSpatialAPI`** (`us-east-1`) |

---

## 6. Open checklist (Team Lead / DevSecOps)

Use during the AWS review; mark items **Verified** when complete.

- [x] List all Lambdas whose name or tags suggest Spatial / geo / location
- [x] For each: **function name**, **runtime**, **handler**, **last modified**, **last invoke** (if available)
- [x] Match handler string to row A–D above (or “other”)
- [x] Confirm API Gateway routes for `v1/spatial` → which Lambda (`geoSpatialAPI` via `spatial-api` `vzoydlfqvj`)
- [x] For each **active** function: publish wiki page ([`Active-Lambda-geoSpatialAPI`](https://github.com/saayam-for-all/spatial/wiki/Active-Lambda-geoSpatialAPI)); request CloudWatch for the Team Lead (`geoSpatialAPI`)
- [ ] Confirm whether B–D are referenced by any frontend or other region before deleting from repo
- [ ] For each **inactive** function: propose deletion (admin approval: `spatial-dev`, `updatedgeospatialapi`)
- [ ] Resume SP-W1-013 (SSM) against `geoSpatialAPI` once `ssm:GetParameter` + `kms:Decrypt` are added to `geoSpatialAPI-role-2xvfn4j0`

---

## 7. Related sprint work

| ID | Impact of this document |
| --- | --- |
| SP-W1-013 | Live handler confirmed (`geoSpatialAPI`); blocked on IAM (`ssm:GetParameter` + `kms:Decrypt` on `geoSpatialAPI-role-2xvfn4j0`) |
| SP-W1-009 | Prefer “frontend owns Cognito”; API Gateway enforces `COGNITO_USER_POOLS` on POST routes (`ANY /{proxy+}` has `NONE`) |
| SP-W1-011 | Client paths assume `v1/spatial` and a Cognito token attached by the frontend |
| SP-W2-007 | Wiki pages for active Lambda (`geoSpatialAPI`) and the three Git branches (`test` / `dev` / `main`) |

---

## 8. Change log

| Date | Change |
| --- | --- |
| 2026-11-10 | Initial document: repository handler inventory, admin decisions from [#47](https://github.com/saayam-for-all/spatial/issues/47), [#46](https://github.com/saayam-for-all/spatial/issues/46) closed; Team Lead owns E4 / SP-W1-002 |
| 2026-11-10 | Editorial pass: professional wording for repository documentation |
| 2026-12-04 | Added verified `us-east-1` AWS Lambda inventory (`geoSpatialAPI` active; `updatedgeospatialapi` and `spatial-dev` inactive; `saayam-geo-spatial-lambda` not found), API Gateway (`spatial-api` `vzoydlfqvj`) & Cognito authorizer facts, and IAM role gaps (`geoSpatialAPI-role-2xvfn4j0`) |
| 2026-12-04 | Reconciled handler inventory, checklist, and related sprint notes with verified AWS facts and published wiki pages |
