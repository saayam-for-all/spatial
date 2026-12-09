## Regression Run

- **Branch:** `sp-w2-005-regression-tests`
- **HEAD commit:** `809054c5aa501298ae494c06605d1c9594a0457f`
- **Python:** 3.12.10
- **Date:** December 8, 2026
- **Working tree:** Only `docs/testing/REGRESSION_W2.md` has an uncommitted change.

## Test Command

```powershell
python -m pytest test_app.py test_location_write.py test_location_search.py test_location.py -v
```

## Results

- **Total tests:** 43
- **Passed:** 43
- **Failed:** 0
- **Warnings:** 97
- **Execution time:** Approximately 0.95 seconds

## Notes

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
