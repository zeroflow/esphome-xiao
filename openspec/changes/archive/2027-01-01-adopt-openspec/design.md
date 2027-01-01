# Design

## Context

See proposal.md for the motivation. The current state:

- `openspec/` holds the untouched default template and is not tracked in git.
- Designs: `docs/superpowers/specs/` has three documents (v1, v1.1 add-ons, Wio-SX1262). Parts of the v1 document are out of date, for example `scripts/validate.sh` (now `validate.py`) and the list of add-ons with unverified pins.
- Open work is in `docs/BACKLOG.md`, which mixes code changes, hardware checks by the maintainer and release decisions.
- Baseline check on 2027-01-01 at `ac6299a` with ESPHome 2026.11.1: all local test configs and the board x add-on matrix pass (160 cases), and the 16 harness tests pass. The remote tests were not run, because this branch is not pushed.

## Goals / Non-Goals

**Goals:**
- Every baseline requirement is true of the code today, so that later deltas start from facts.
- A new session finds constraints, current behavior and open work without reading the old designs.

**Non-Goals:**
- Recording pin tables or ids in specs. They stay in the package headers and `ID-REGISTER.md`.
- Stricter checks, for example a check of `ID-REGISTER.md` in the validation. That would be its own change.

## Decisions

**1. Baseline as a delta in this change, not written directly to `openspec/specs/`.**
Archiving creates the main specs, and the baseline gets reviewed like any other change. Alternative: write the main specs by hand. Rejected, because it skips that review.

**2. Six capabilities by rule, not one per package.**
Packages follow shared rules, and about 25 package specs would repeat them. A new add-on normally needs no new capability: it adds a requirement only if it brings behavior that the shared rules do not cover, as the radio defaults do. An add-on that only follows the rules changes no requirement and uses `skip_specs: true`.

**3. Old designs stay unchanged.**
They record reasons and rejected alternatives. Where they disagree with the specs, the specs apply. Alternative: move them into the archive as past changes. Rejected, because they do not have that format.

**4. `openspec/` is tracked and public.**
The designs are already public in this repo, and `esphome-sil` does the same. Artifacts must therefore contain no private data. Alternative: keep it private as in `wifi-fancontroller`. That repo does it because of its vulnerability and compliance documents, which do not exist here.

**5. Follow-up changes are named in the backlog, not created in advance.**
Empty changes go stale and clutter `openspec list`. Each one is proposed when its work starts:

| Change | Content | Waiting for |
|---|---|---|
| `silkscreen-pin-names` | C5 and S3 Plus use names instead of GPIO numbers | ESPHome release with the upstream PR |
| `s3-sense-back-pads` | `xiao_d11` to `xiao_d19` on the S3 Sense | proof that current base boards have the pads |
| `grove-sensor-examples` | five to six themed example configs | nothing |
| `xiaoml-imu-kit` | package for the IMU kit | schematic or hardware |
| `phase-2-kits` | kits without a Seeed config, split per kit when started | nothing |

The hardware checks and the v1.1.0 release stay in the backlog as maintainer items. Headers and examples of the v1.1 add-ons already name `ref: v1.1.0`, which does not exist yet, so they only work for users after that release.

**6. Project context in `openspec/config.yaml`.**
The `context` field contains only what the code does not show:
- Artifacts are in English. The repo is public: no private data in artifacts.
- ESPHome YAML features are fixed upstream. Use only existing tags and behavior.
- Take facts such as pins from Seeed's GPL-3.0 repo, never YAML. This repo is MIT.
- Pins need a source (schematic, wiki or hardware). Unverified pins are not implemented.
- Claude cannot run hardware tests. They are maintainer checkpoints.
- Branches: `main` <- PR <- `claude/main` <- `claude/feature-*`. Release tags are the maintainer's decision.

The `rules` field:
- `proposal`: name the affected boards and add-ons, and the pin source for new hardware.
- `tasks`: a new or changed package includes its tests (defaults, toggles off, variants, expected failures), matrix rule, example in the compile CI, README row and `ID-REGISTER.md` entries in the same task group.
- `tasks`: list hardware checks under `## Workflow follow-up`, so that they do not block the archive, and add them to `docs/BACKLOG.md`.

## Risks / Trade-offs

- [A baseline requirement describes intent instead of behavior] → Task 1.1 checks each scenario against a test config, a file or a CI step before the archive.
- [Specs and README drift apart] → Specs contain rules only. Product status stays in the README, ids stay in the register.
- [This branch builds on unmerged Wio-SX1262 work] → Merge that branch into `claude/main` first. If it changes in review, update the B2B and radio requirements.
