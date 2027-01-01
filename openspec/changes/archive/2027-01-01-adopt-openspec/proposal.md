# Proposal

## Why

The rules esphome-xiao follows are spread over three dated design documents, file headers and the backlog, and the later designs amend the first one. Continuing with OpenSpec needs one current statement of what the library guarantees, so that each future change can be written as a delta against it.

## What Changes

- Add baseline specs that describe the behavior the packages have today (v1.0.0 plus the v1.1 add-ons and Wio-SX1262). No package behavior changes.
- Fill `openspec/config.yaml` with the project constraints and artifact rules that cannot be read from the code.
- Track `openspec/` in git, as part of the public repo.
- Map the open items in `docs/BACKLOG.md` to named follow-up changes, and separate them from maintainer hardware checks and release decisions.
- Point the README to the specs as the current reference. The documents in `docs/superpowers/specs/` stay as design history.

Out of scope: new packages, hardware tests, the v1.1.0 release, and the wifi-airquality migration (it belongs to that repo).

## Capabilities

### New Capabilities

- `board-packages`: what a board package provides and leaves to the consumer, including pin substitutions, C6 antenna control and S3 Sense parts.
- `addon-packages`: how add-ons use pins, which boards they support, and what they leave to the consumer.
- `bus-ownership`: which package declares the I2C, SPI and UART buses, and what happens when a bus is missing or declared twice.
- `package-configuration`: toggles, variants, naming, overrides and version pinning.
- `package-validation`: the checks every package passes locally and in CI.
- `support-matrix`: how product scope and test status are reported to users.

### Modified Capabilities

None. There are no existing specs.

## Impact

- Files: `openspec/`, `README.md` (design link), `docs/BACKLOG.md`.
- No changes to `boards/`, `buses/`, `addons/`, `examples/`, `tests/`, `scripts/` or CI.
- Depends on `claude/feature-wio-sx1262`: the baseline includes its B2B pins and add-ons, which are not on `claude/main` yet.
