# Branch Inventory — SP-W1-008

**Repository:** `saayam-for-all/spatial`  
**Inventory updated:** 2026-12-04 (initial snapshot: 2026-11-18 against `origin/dev` @ `bbcc977`)  
**Merge-status baseline:** `origin/test` (default working branch per [#47](https://github.com/saayam-for-all/spatial/issues/47))  
**Baseline commit:** `f1b2d66` (PR #78)

## Remote Branch Inventory

| Remote branch | Last commit date | Author | Commit hash | Merge status (vs `origin/test`) |
| --- | --- | --- | --- | --- |
| `origin/AWSintegration` | 2026-05-12 | ashwinibailangadi | `6dce7f2` | Not merged into `origin/test` (reference for SP-W1-013 SSM) |
| `origin/Divya_Narahari` | 2026-04-08 | divyanarahari97 | `b7fa577` | Not merged into `origin/test` |
| `origin/Harsha_T13_Identify_nearest_volunteers` | 2025-11-19 | Harsha Vasinenku | `5ee51f6` | Not merged into `origin/test` |
| `origin/VidhiUpadhyay_integrationWithDb_issue19` | 2025-11-13 | VidhiUpadhyay | `f15c4ed` | Merged into `origin/test` |
| `origin/ci/SP-W1-012-hermetic-ci` | 2026-11-10 | poojan644 | `44cde66` | Merged into `origin/test` (PR #52) |
| `origin/dev` | 2026-11-13 | Tanmay Godse | `bbcc977` | Not merged into `origin/test` (contains PR #53 & PR #56) |
| `origin/docs/SP-W1-008-branch-inventory` | 2026-11-18 | poojan644 | `0ff5f52` | Not merged into `origin/test` (superseded by PR #68) |
| `origin/docs/SP-W1-008-clean` | 2026-11-18 | poojan644 | `36e6db4` | Merged into `origin/test` (PR #68) |
| `origin/docs/SP-W1-009-authorization-findings` | 2026-11-11 | Pranav Doshetty | `7daab52` | Not merged into `origin/test` (merged into `origin/dev`, PR #56) |
| `origin/docs/SP-W2-009-matching-design-vipul` | 2026-11-30 | vbodhani11 | `1065246` | Merged into `origin/test` (PR #74) |
| `origin/feature/SP-W2-001-integration-tests` | 2026-11-11 | Prajakta Wankhede | `88fe0fa` | Merged into `origin/test` (PR #54) |
| `origin/feature/SP-W2-006-client-contract-tests` | 2026-11-27 | Pranav Doshetty | `d9f6dd1` | Merged into `origin/test` (PR #72) |
| `origin/feature/get-volunteer-location-api` | 2026-04-28 | harsha-vasinenku | `099deaf` | Merged into `origin/test` (PR #35) |
| `origin/fix/SP-W1-007-configured-schema` | 2026-11-12 | vbodhani11 | `2903950` | Merged into `origin/test` (PR #55) |
| `origin/fix/SP-W1-010-geocoder-timeout` | 2026-11-11 | Pranav Doshetty | `20272f2` | Not merged into `origin/test` (merged into `origin/dev`, PR #53) |
| `origin/fix/SP-W2-002-validate-nearby-search` | 2026-11-25 | Tanmay-Godse | `1484ede` | Merged into `origin/test` (PR #70) |
| `origin/fix/SP-W2-004-get-user-id-error` | 2026-11-19 | Pranav Doshetty | `1ce489b` | Merged into `origin/test` (PR #69) |
| `origin/get-put-location` | 2025-09-08 | Vidhi Upadhyay | `e322083` | Not merged into `origin/test` |
| `origin/harsha_t13` | 2025-12-02 | harsha-vasinenku | `f795d07` | Merged into `origin/test` |
| `origin/issue-1` | 2024-10-17 | Aashrith Katukuri | `4006759` | Not merged into `origin/test` |
| `origin/lambda-ci-test-sudarshan` | 2025-05-10 | Sudarshan Powar | `18d7144` | Not merged into `origin/test` |
| `origin/lambda_handlers` | 2025-03-27 | Rishabh Ghosh | `d04799c` | Merged into `origin/test` |
| `origin/main` | 2025-09-08 | Vidhi Upadhyay | `e322083` | Not merged into `origin/test` |
| `origin/mytestBranch` | 2026-04-20 | ashwinibailangadi | `dba7989` | Not merged into `origin/test` |
| `origin/nearest_volunteer_location` | 2025-10-20 | BLTA | `b6fa3ed` | Not merged into `origin/test` |
| `origin/revert-15-test` | 2025-09-08 | Sayantan Shaw | `c68b06a` | Not merged into `origin/test` |
| `origin/sp-w2-005-regression-tests` | 2026-12-02 | poojan644 | `809054c` | Merged into `origin/test` (PR #73) |
| `origin/test` | 2026-12-04 | Tanmay Godse | `f1b2d66` | Default branch baseline |
| `origin/test_backup` | 2025-11-21 | Vidhi Upadhyay | `b5fa2c1` | Not merged into `origin/test` |
| `origin/tiling-logic` | 2024-11-11 | Aashrith Katukuri | `fe44f59` | Merged into `origin/test` |
| `origin/unittest-suite` | 2024-11-01 | Rishabh Ghosh | `dc71673` | Merged into `origin/test` |

## Environment Template

The root-level `.env.example` contains placeholders only:

- `DB_HOST`
- `DB_PORT`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_SCHEMA`
- `NOMINATIM_USER_AGENT`

## Repository Cleanup

- `.idea/` is excluded from version control; local files are preserved.
- `.venv/`, `.env`, `__pycache__/`, and `.pytest_cache/` are ignored.
- Merged sprint branches for PRs `#49`–`#51`, `#75`–`#78` were deleted on GitHub after merge; remaining merged feature branches above are safe cleanup candidates once reviewed with their owners.
- Review unmerged legacy branches with their owners before considering cleanup.

**Note:** This inventory reflects the Git state observed on `2026-12-04`, with merge status calculated against `origin/test` at commit `f1b2d66`.
