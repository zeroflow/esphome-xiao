# Tasks

## 1. Baseline specs

- [x] 1.1 Check every scenario in the six delta specs against a test config, a package file or a CI step, and correct the spec where it differs. Verify: each scenario has a named piece of evidence in the review notes, and `openspec validate adopt-openspec --strict` passes.
- [x] 1.2 Run the harness tests and `scripts/validate.py --board-matrix` with ESPHome 2026.11.1. Verify: both exit with status 0.

## 2. Project configuration

- [x] 2.1 Replace the template comments in `openspec/config.yaml` with the context and rules from design decision 6. Verify: `openspec instructions proposal --change adopt-openspec --json` and the same command for `tasks` return the context and the matching rules.

## 3. Documentation

- [x] 3.1 Restructure `docs/BACKLOG.md` into follow-up changes (the table in design decision 5), maintainer hardware checks, release, and decisions already made. Verify: every item of the old file is in the new one, compared with `git diff`.
- [x] 3.2 Link `openspec/specs/` in the README as the current reference and describe `docs/superpowers/specs/` as design history. Verify: both paths exist once the change is archived, and `scripts/validate.py` still reports no README gaps.

## 4. Integration check

- [x] 4.1 Review everything under `openspec/` for private data, then commit it with the documentation changes on a feature branch. Verify: `git status --short` is empty and `git diff --stat` against the parent branch shows only `openspec/`, `README.md` and `docs/BACKLOG.md`.

## Workflow follow-up

- Merge `claude/feature-wio-sx1262` into `claude/main` before this change.
- Archive this change, which creates the six main specs, then run `openspec validate --specs --strict`.
- After the push, check that CI passes, including the remote import tests.
