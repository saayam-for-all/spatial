# Week 2 Regression Test Results — SP-W2-005 / SP-W2-010

## Latest Verified Run (GitHub Actions — `Spatial CI`)

- **Branch:** `test` (verified via PR [#78](https://github.com/saayam-for-all/spatial/pull/78) merge)
- **HEAD commit:** `f1b2d66` (`8e428d5` / `8a26b60`)
- **CI Workflow Run:** [#47399153162](https://github.com/saayam-for-all/spatial/actions/runs/47399153162) (Job `145272567752`)
- **Runner / Python:** `ubuntu-latest`, Python 3.12.16
- **Date:** December 4, 2026
- **Working tree:** Clean

### Test Command

```bash
python -m pytest -v -m "not integration"
```

### Summary Results

- **Collected:** 142 tests
- **Selected (unit / contract / security):** 139
- **Deselected (`@pytest.mark.integration`, local PostGIS DB required):** 3 (`test_integration_db.py`)
- **Passed:** 139
- **Failed:** 0
- **Warnings:** 193 (Werkzeug `ast.Str` deprecation warnings on Python 3.12)
- **Execution time:** 0.52s

### Breakdown by Test File

| File | Passed | Scope |
| --- | ---: | --- |
| `test_api_security.py` | 46 | Secret non-logging, nearby-search validation (`SP-W2-002`), GET `user_id` error (`SP-W2-004`) |
| `test_configured_schema.py` | 28 | `DB_SCHEMA` identifier validation and parameterized SQL (`SP-W1-007`) |
| `test_app.py` | 24 | Flask route unit tests (`/updateVolunteerLocation`, `/findNearbyVolunteers`, `/getVolunteerLocation`) |
| `test_location.py` | 12 | PostGIS nearby-search regression, distance calculation, Nominatim geocoding (`SP-W2-005`) |
| `test_contract_webapp.py` | 11 | Webapp/mobileapp client payload contract tests (`SP-W2-006`, PR #72) |
| `test_contracts.py` | 11 | HTTP endpoint and Lambda base-path stripping contract tests (`SP-W2-006`, PR #76) |
| `test_location_write.py` | 4 | Location write rollback and error propagation (`SP-W1-006`) |
| `test_location_search.py` | 3 | Nearest-volunteer PostGIS query helper tests |
| `test_integration_db.py` | *(3 deselected in CI)* | DB-backed PostGIS write-path integration tests (`SP-W2-001`, run locally with PostGIS) |

---

## Historical Run (SP-W2-005 Local Verification — 2026-12-02)

Prior to merging PRs `#72`, `#76`, and `#78`, the SP-W2-005 regression slice was verified locally on branch `sp-w2-005-regression-tests` (`af530ad`, Python 3.12.10) with:

```powershell
python -m pytest test_app.py test_location_write.py test_location_search.py test_location.py -v
```

- Updated `test_location.py` according to the approved D3 proposal.
- Added regression coverage for `find_nearest_volunteers_postgis()`.
- Retained distance calculation and address lookup tests.
- Combined test suite completed successfully.

## Post-Merge Regression Run

- **Branch:** test
- **HEAD commit:** f1b2d66
- **Python:** 3.12.10
- **Date:** December 8, 2026

### Test Command

python -m pytest test_app.py test_location_write.py test_location_search.py test_location.py -v

### Results

- **Total tests:** 43
- **Passed:** 43
- **Failed:** 0
- **Warnings:** 97
- **Execution time:** Approximately 0.58 seconds

### Notes

- All 43 tests passed on the updated test branch after PR #73 was merged.
- The 97 warnings were Werkzeug deprecation warnings.
