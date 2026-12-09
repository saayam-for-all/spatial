# Branch Inventory — SP-W1-008

**Repository:** saayam-for-all/spatial
**Inventory date:** 2026-12-09
**Remote branches counted:** 35, excluding the symbolic `origin/HEAD` reference
**`origin/test` baseline:** `a4e80e4` (2026-12-08, Tanmay Godse)
**`origin/dev` baseline:** `bbcc977` (2026-11-13, Tanmay Godse)

This inventory records Git ancestry on the date above. It does not delete branches and it does not classify any branch as safe to delete. A recommended status of "potential cleanup candidate" only marks a duplicate ref for owner review.

"In `origin/test`" and "In `origin/dev`" mean the branch tip is an ancestor of that baseline. Ahead is the number of commits on the branch that are not in `origin/test`. Behind is the number of commits on `origin/test` that are not on the branch. Both counts come from `git rev-list --left-right --count origin/test...<branch>`.

Merged pull requests that still have a remote head used two-parent merge commits. No current remote head was identified as a squash-only merge. A merged pull request can still leave the current tip outside `origin/test` when the merge commit is not in today's `test` history, or when the branch moved after an earlier merge.

The table lists 34 branches. The 35th remote is `origin/vipul/SP-W1-008-repo-cleanup`, which is this pull request (#81). Its previous remote tip was `b13d964`. That hash is omitted because this update replaces it.

## Summary

| Recommended status | Count | Branches |
| --- | ---: | --- |
| Core branch | 3 | `origin/main`, `origin/dev`, `origin/test` |
| Merged | 17 | Tips contained in `origin/test` |
| Requires review | 13 | Unique commits, open pull requests, or history that is not in `origin/test` |
| Potential cleanup candidate | 1 | `origin/get-put-location`, whose tip is the same commit as `origin/main` |

`origin/dev` is a core branch and is not contained in `origin/test`. It is 9 commits ahead of `origin/test` and 47 behind. Those 9 commits include the merges of pull requests #56, #53, #48, #45, and #31. Pull requests #79 and #80 are now in `origin/test`.

## Remote Branch Inventory

| Remote branch | Last commit date | Author | Commit | In `origin/dev` | In `origin/test` | Ahead | Behind | Ancestry note | Recommended status |
| --- | --- | --- | --- | --- | --- | ---: | ---: | --- | --- |
| origin/AWSintegration | 2026-05-12 | ashwinibailangadi | 6dce7f2 | No | No | 2 | 51 | No merged pull request for this head | Requires review |
| origin/Divya_Narahari | 2026-04-08 | divyanarahari97 | b7fa577 | No | No | 2 | 53 | No merged pull request for this head | Requires review |
| origin/Harsha_T13_Identify_nearest_volunteers | 2025-11-19 | Harsha Vasinenku | 5ee51f6 | No | No | 21 | 54 | PR #29 was a two-parent merge, and that merge commit is not in current `origin/test` or `origin/dev` | Requires review |
| origin/VidhiUpadhyay_integrationWithDb_issue19 | 2025-11-13 | VidhiUpadhyay | f15c4ed | Yes | Yes | 0 | 58 | Tip is in the PR #27 merge commit, which is in both baselines | Merged |
| origin/ci/SP-W1-012-hermetic-ci | 2026-11-10 | poojan644 | 44cde66 | No | Yes | 0 | 37 | Tip is in the PR #52 merge commit on `test` | Merged |
| origin/dev | 2026-11-13 | Tanmay Godse | bbcc977 | Yes | No | 9 | 47 | Core line. Nine commits are not in `origin/test` | Core branch |
| origin/docs/SP-W1-008-branch-inventory | 2026-11-18 | poojan644 | 0ff5f52 | No | No | 6 | 47 | PR #67 was closed without merge; PR #68 replaced that work on `test` | Requires review |
| origin/docs/SP-W1-008-clean | 2026-11-18 | poojan644 | 36e6db4 | No | Yes | 0 | 31 | Tip is in the PR #68 merge commit on `test` | Merged |
| origin/docs/SP-W1-009-authorization-findings | 2026-11-11 | Pranav Doshetty | 7daab52 | Yes | No | 6 | 47 | Tip is in the PR #56 merge commit on `dev` only | Requires review |
| origin/docs/SP-W2-005-post-merge-regression | 2026-12-09 | Pooja Borade | 6ed3731 | No | No | 2 | 0 | Open PR #82. Not merged | Requires review |
| origin/docs/SP-W2-009-matching-design-vipul | 2026-11-30 | vbodhani11 | 1065246 | No | Yes | 0 | 24 | Tip is in the PR #74 merge commit on `test` | Merged |
| origin/docs/SP-W2-010-sync-stale-docs | 2026-12-08 | Tanmay-Godse | f9e007f | No | Yes | 0 | 1 | Tip is contained in the PR #79 merge on `test` | Merged |
| origin/feature/SP-W1-013-ssm-db-config | 2026-12-04 | Pranav Doshetty | d20560a | No | Yes | 0 | 3 | Tip is contained in the PR #80 merge on `test` | Merged |
| origin/feature/SP-W2-001-integration-tests | 2026-11-11 | Prajakta Wankhede | 88fe0fa | No | Yes | 0 | 37 | Tip is in the PR #54 merge commit on `test` | Merged |
| origin/feature/SP-W2-006-client-contract-tests | 2026-11-27 | Pranav Doshetty | d9f6dd1 | No | Yes | 0 | 23 | Tip is in the PR #72 merge commit on `test` | Merged |
| origin/feature/get-volunteer-location-api | 2026-04-28 | harsha-vasinenku | 099deaf | Yes | Yes | 0 | 52 | Tip is in the PR #35 merge commit, which is in both baselines | Merged |
| origin/fix/SP-W1-007-configured-schema | 2026-11-12 | vbodhani11 | 2903950 | No | Yes | 0 | 37 | Tip is in the PR #55 merge commit on `test` | Merged |
| origin/fix/SP-W1-010-geocoder-timeout | 2026-11-11 | Pranav Doshetty | 20272f2 | Yes | No | 6 | 47 | Tip is in the PR #53 merge commit on `dev` only | Requires review |
| origin/fix/SP-W2-002-validate-nearby-search | 2026-11-25 | Tanmay-Godse | 1484ede | No | Yes | 0 | 26 | Tip is in the PR #70 merge commit on `test` | Merged |
| origin/fix/SP-W2-004-get-user-id-error | 2026-11-19 | Pranav Doshetty | 1ce489b | No | Yes | 0 | 31 | Tip is in the PR #69 merge commit on `test` | Merged |
| origin/get-put-location | 2025-09-08 | Vidhi Upadhyay | e322083 | No | No | 3 | 70 | Tip equals `origin/main`. An earlier PR #14 merge is in `origin/test`, but this tip is not | Potential cleanup candidate |
| origin/harsha_t13 | 2025-12-02 | harsha-vasinenku | f795d07 | Yes | Yes | 0 | 53 | Tip is contained in `origin/test`. PR #31 merged into `dev` | Merged |
| origin/issue-1 | 2024-10-17 | Aashrith Katukuri | 4006759 | No | No | 1 | 80 | No current merged pull request contains this tip | Requires review |
| origin/lambda-ci-test-sudarshan | 2025-05-10 | Sudarshan Powar | 18d7144 | No | No | 6 | 82 | No merged pull request for this head | Requires review |
| origin/lambda_handlers | 2025-03-27 | Rishabh Ghosh | d04799c | Yes | Yes | 0 | 82 | Tip is contained in both baselines | Merged |
| origin/main | 2025-09-08 | Vidhi Upadhyay | e322083 | No | No | 3 | 70 | Core release line. Tip is not contained in `origin/test` | Core branch |
| origin/mytestBranch | 2026-04-20 | ashwinibailangadi | dba7989 | No | No | 1 | 53 | No merged pull request for this head | Requires review |
| origin/nearest_volunteer_location | 2025-10-20 | BLTA | b6fa3ed | No | No | 1 | 69 | No merged pull request for this head | Requires review |
| origin/revert-15-test | 2025-09-08 | Sayantan Shaw | c68b06a | No | No | 2 | 70 | PR #16 merge commit is `origin/main`; this tip is contained in that merge and not in `origin/test` | Requires review |
| origin/sp-w2-005-regression-tests | 2026-12-02 | poojan644 | 809054c | No | Yes | 0 | 28 | Tip is in the PR #73 merge commit on `test` | Merged |
| origin/test | 2026-12-08 | Tanmay Godse | a4e80e4 | No | Yes | 0 | 0 | Default working branch | Core branch |
| origin/test_backup | 2025-11-21 | Vidhi Upadhyay | b5fa2c1 | No | No | 22 | 54 | Backup name only. Twenty-two commits are not in `origin/test` | Requires review |
| origin/tiling-logic | 2024-11-11 | Aashrith Katukuri | fe44f59 | Yes | Yes | 0 | 74 | Tip is contained in both baselines | Merged |
| origin/unittest-suite | 2024-11-01 | Rishabh Ghosh | dc71673 | Yes | Yes | 0 | 75 | Tip is contained in both baselines | Merged |

## Environment Template

`.env.example` on `origin/test` lists the variables read by the Flask and Lambda runtime, using `<ask-admin>` placeholders and no real credentials:

- `DB_HOST`
- `DB_PORT` (code default `5432` when unset)
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_SCHEMA` (code default `virginia_dev_saayam_rdbms` when unset)
- `NOMINATIM_USER_AGENT` (code default `saayam-app` when unset)

Pull request #80 added an optional commented `PARAM_STORE_PARAM_NAME` placeholder. It is not required to run the application. The legacy handlers read `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, and `DB_PASSWORD` directly. Those names are already in the example. `test_integration_db.py` also reads optional `SPATIAL_IT_DB_HOST`, `SPATIAL_IT_DB_PORT`, `SPATIAL_IT_DB_NAME`, `SPATIAL_IT_DB_USER`, and `SPATIAL_IT_DB_PASSWORD`. Those are not required to run the application. The tests skip when `SPATIAL_IT_DB_HOST` is unset. They were not added to `.env.example`.

## Repository Cleanup

Checked on 2026-12-08 with `git ls-files`, and unchanged by this update:

- No tracked `.idea/`, `.venv/`, `__pycache__/`, `.pyc`, `.env`, `.pytest_cache`, or `.DS_Store` files remain.
- `.gitignore` already ignores `.env`, `.idea/`, `venv/`, `.venv/`, `__pycache__/`, and `.pytest_cache/`. Pull request #68 added those ignores and removed `.idea/` from the index while leaving local IDE files in place.
- No further tracked artifacts were removed in this update.

The legacy files `find_nearest_volunteers.py`, `get_user_location.py`, and `put_user_location.py` are still tracked. Deletion was not approved, so they were not changed. The dependency audit and retention decision are in [`docs/DEPLOYMENT_FACTS.md`](./DEPLOYMENT_FACTS.md). No remote branch was deleted or modified.

**Important:** Merge status is ancestry against `origin/test` at `a4e80e4` and `origin/dev` at `bbcc977`. It is not approval to delete a branch.
