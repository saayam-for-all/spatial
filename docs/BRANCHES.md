# Spatial — Branch policy (`test` / `dev` / `main`)

**Decision recorded:** [#47](https://github.com/saayam-for-all/spatial/issues/47) (2026-11-10)  
**Last updated:** 2026-12-04  
**Team Lead (merge to `dev` / `main`):** @Tanmay-Godse  
**Wiki:** Mirrored on the [Spatial Wiki — Branch Policy](https://github.com/saayam-for-all/spatial/wiki/Branch-Policy).

---

## Roles of each branch

| Branch | Role | Who writes | Who merges |
| --- | --- | --- | --- |
| **`test`** | **Default branch.** Day-to-day integration line for ongoing Spatial work. | Engineers (feature / fix / docs / ci branches) | Peer review; Team Lead approval for P0 |
| **`dev`** | Stabilized integration line. Team Lead promotes from `test` when a set of changes is ready. | Team Lead (merge from `test`) | Team Lead only |
| **`main`** | Release / protected line. Historically thin (README and LICENSE). Team Lead promotes when appropriate. | Team Lead (merge from `dev` or an agreed cut) | Team Lead only |

---

## Engineer workflow

1. `git fetch origin && git switch test && git pull`
2. Create a branch: `fix/SP-…`, `feature/SP-…`, `docs/SP-…`, or `ci/SP-…`
3. Run unit tests locally: `python -m pytest -v -m "not integration"`
4. Open a pull request **into `test`** (GitHub Actions `Spatial CI` runs automatically)
5. Do **not** open routine pull requests into `dev` or `main` unless the Team Lead asks

### Earlier sprint note (superseded)

Earlier guidance said “branch only from `dev` after SP-W1-004.” **That guidance is superseded.** Per organization decision on [#47](https://github.com/saayam-for-all/spatial/issues/47): use **`test`** as the default integration branch; the Team Lead owns promotion to `dev` and `main`.

---

## Team Lead promotion checklist

When promoting `test` → `dev` (or `dev` → `main`):

- [ ] P0 fixes included (secrets, data integrity, and related)
- [ ] Verify no commits on `dev` are missing from `test` before promoting (e.g., PR #53 geocoder timeout and PR #56 authorization findings currently sit on `dev` only)
- [ ] Unit suite green locally and in `Spatial CI` (`python -m pytest -v -m "not integration"`)
- [ ] [`docs/DEPLOYMENT_FACTS.md`](./DEPLOYMENT_FACTS.md) still accurate for deploy-related facts
- [ ] Wiki updated if branch roles or deploy targets changed
- [ ] Team notified which commits landed on `dev` / `main`

---

## Alignment status (as of 2026-12-04)

| Branch | HEAD | Notable content | Notes |
| --- | --- | --- | --- |
| `test` | `f1b2d66` | Full Week 1 & Week 2 sprint work through PR #78 (secret-print removal #43, test deps #44, baseline #49, deploy/branch docs #50/#51/#75, hermetic CI #52/#78, DB integration tests #54, configured schema #55, branch inventory #68, GET error fix #69, nearby-search validation #70, contract tests #72/#76, regression suite #73, matching design note #74, README & API docs #77) | Default working branch; 139 unit tests green in CI |
| `dev` | `bbcc977` | #48 baseline from `test`, #45 write-failure fix, #53 geocoder timeout (`SP-W1-010`), #56 authorization findings (`docs/security/authorization-findings.md`) | Stabilized line; behind `test` on Week 2 code/docs, ahead on #53 and #56 — reconcile before promotion |
| `main` | `e322083` | Historically README / LICENSE only | Needs deliberate Lead promotion later — do not merge unfinished sprint work |

---

## Related

- [`docs/DEPLOYMENT_FACTS.md`](./DEPLOYMENT_FACTS.md) — AWS / Lambda / Cognito / SSM facts  
- [`docs/BRANCH_INVENTORY.md`](./BRANCH_INVENTORY.md) — Full remote branch inventory  
- Tracking issue: [#47](https://github.com/saayam-for-all/spatial/issues/47)
