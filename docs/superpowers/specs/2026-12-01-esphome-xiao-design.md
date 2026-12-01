# esphome-xiao — Design

Date: 2026-12-01 · Status: approved for v1 scope (pending doc review)

## 1. Intent

`zeroflow/esphome-xiao` is a library of importable ESPHome packages for the
Seeed Studio XIAO ecosystem: one package per MCU board and one per add-on, so
that a device config is "pick a board, pick a carrier/modules, set a few vars".
It generalises the hardware packages that already exist in
`zeroflow/wifi-airquality` (`packages/hardware/`), which proved the pattern for
the Expansion Base and the LED Driver Board.

Why: today every XIAO project re-types the same board/peripheral YAML. Seeed's
own `Seeed-Studio/xiao-esphome-projects` ships complete per-product configs, not
composable packages — this repo fills that gap.

## 2. Goals / non-goals / anti-goals

Goals
- Board packages for every ESP32-based XIAO (C3, C5, C6, S3, S3 Sense, S3 Plus).
- Add-on packages for the standard Seeed add-ons (see §8 v1 scope).
- Optional parts switchable via vars (e.g. `expbase_rtc_enabled: "false"`),
  variants selected via an enum var (e.g. `antenna`, `leddrv_grove_mode`).
- A support matrix in `README.md` that doubles as internal tracking.

Non-goals (v1)
- Finished kits (ePaper Panel, Smart IR Mate, relay/energy-meter boards,
  mmWave kits) → phase 2, under `kits/`. Some kits are combinations of existing
  packages; others are custom PCBs with a soldered XIAO and get their own package.
- Non-ESP32 XIAOs (nRF52/54, RP2040/2350, SAMD21, RA4M1, MG24): not in v1.
- Application logic (effects, AQI gauges, display layouts) — stays in consumer
  repos such as wifi-airquality.

Anti-goals (a failure even if it "works")
- A package that silently leaves hardware in an undefined state (e.g. C6 RF
  switch not driven).
- Packages that clash when combined in a physically valid build (duplicate ids,
  duplicate substitution names, two packages declaring the same bus).
- Imitating an official Seeed product/repo (name, branding).

## 3. Constraints

- ESPHome `min_version: 2026.10.0` (needed for `!include` with `condition:`,
  ESPHome PR #19455). Silkscreen pin names for C3/C6/S3 exist since 2026.7.0
  (PR #17002).
- C5 and S3 Plus have no pin names in any ESPHome release yet; an upstream PR is
  prepared (`[esp32] Pin names for Seeed XIAO ESP32-C5 and ESP32-S3 Plus`). Until it ships, those
  two board packages export raw GPIO numbers through the pin substitutions
  (§6.3), so add-ons work on them unchanged.
- Framework: `esp-idf` everywhere (matches wifi-airquality).
- YAML language is frozen upstream: only existing tags (`!include`, `!extend`,
  `!remove`, …) and existing `packages:`/`substitutions:` behaviour.
- Substitutions are global across all packages of a config → names must be
  unique per package (prefix).
- ESPHome does **not** de-duplicate the same bus package included twice
  (`ID xiao_i2c redefined!`, verified) → exactly one owner per bus.
- ESPHome already rejects double pin use (`Pin 23 is used in multiple places`,
  verified) → no custom conflict checking needed.

## 4. Approaches considered (toggle mechanism)

| Approach | Trade-off | Decision |
|---|---|---|
| **A. Conditional sub-includes** — top-level package includes its parts via `!include {file, condition: ${…}}`, defaults in its `substitutions:`, user overrides via `vars:` | Needs ESPHome ≥ 2026.10; one import with a few vars; parts stay importable individually | **Chosen** (spiked and verified locally: toggles, Jinja enum conditions, vars override defaults) |
| B. One file per feature, no toggles | Works on any version; user must import 5 files for an Expansion Base | Rejected as primary UX (still available, since parts are importable) |
| C. Aggregate package + user `!remove` | User must know internal ids; breaks on renames | Rejected |

Bus ownership approaches

| Approach | Decision |
|---|---|
| **Carrier board owns the bus** where the bus is hard-wired (chip or dedicated connector on that board); stackable modules only reference it | **Chosen** |
| User always imports bus packages | Rejected — Expansion Base wouldn't work without an extra import although its bus is fixed |
| Board package declares bus | Rejected — on a bare XIAO the bus can be anywhere |

## 5. Repository layout

```
esphome-xiao/
├── boards/
│   ├── xiao-esp32c3.yaml
│   ├── xiao-esp32c5.yaml
│   ├── xiao-esp32c6.yaml              # var antenna
│   ├── xiao-esp32c6/                  # parts, included by condition
│   ├── xiao-esp32s3.yaml
│   ├── xiao-esp32s3-sense.yaml        # vars s3sense_{camera,mic}_enabled
│   ├── xiao-esp32s3-sense/
│   └── xiao-esp32s3-plus.yaml
├── buses/                             # for builds WITHOUT a bus-owning carrier
│   ├── i2c.yaml                       # id xiao_i2c  (D4 SDA / D5 SCL)
│   ├── spi.yaml                       # id xiao_spi  (D8 SCK / D9 MISO / D10 MOSI)
│   └── uart.yaml                      # id xiao_uart (D6 TX / D7 RX)
├── addons/
│   ├── <addon>.yaml
│   └── <addon>/                       # parts, included by condition
├── kits/                              # phase 2
├── examples/                          # one config per supported combination; CI targets
├── scripts/validate.sh                # esphome config over examples + toggle matrix
├── docs/research/                     # catalog research, pin sources
├── ID-REGISTER.md                     # every id + substitution, owning package
└── README.md                          # support matrix + import snippets
```

## 6. Package schema (rules for every file)

1. **Board package**: `esphome: min_version`, `esp32:` (board + esp-idf) and
   board-level hardware only (user LED, antenna, battery ADC). No name, logger,
   api, ota, wifi — the consumer owns identity and networking.
2. **Add-on package**: only the peripherals physically on that add-on. Header
   comment states: what it configures, required bus ids, exported ids, vars,
   compatible boards, pin map, import snippet.
3. **Pins** (decided): every board package exports one substitution per header
   pin — `xiao_d0` … `xiao_d10`, `xiao_a0` …, plus `xiao_d11` … `xiao_d19` on
   S3 Plus. C3/C6/S3 set them to the silkscreen name (`xiao_d3: D3`); C5 and
   S3 Plus set raw GPIO (`xiao_d3: "7"`) until the upstream pin names ship, then
   switch to names. Add-ons only ever use `${xiao_dN}`, never `Dn` or GPIO
   numbers. Board-internal pins (LED, antenna, battery ADC) use names where
   ESPHome has them, otherwise GPIO. These substitutions are listed in
   ID-REGISTER.md.
4. **Toggles**: `<prefix>_<feature>_enabled: "true"` default in the package's
   `substitutions:`; part file included with `condition: ${<prefix>_<feature>_enabled}`.
5. **Variants**: one enum var, conditions via Jinja
   (`condition: ${ leddrv_grove_mode == 'i2c' }`). Replaces wifi-airquality's
   two LED-driver files with one.
6. **IDs**: short package prefix + thing: `xiao_i2c`, `expbase_oled`,
   `expbase_rtc`, `leddrv_strip`. Buses use `xiao_` prefix.
7. **Substitution names**: same prefix (`expbase_rtc_enabled`, `leddrv_led_count`).
   Board vars may stay unprefixed only if unique to boards (`antenna`).
8. **Entities**: `name:` only on user-relevant entities (buttons, LEDs, antenna
   switch). Outputs, buses, fonts have no name.
9. **Overrides**: consumers customise via `!extend <id>` (e.g. bus frequency,
   OLED lambda); every exported id is listed in ID-REGISTER.md.
10. **Versioning**: semver tags `vX.Y.Z`; consumers pin `@vX.Y.Z` / `ref:`.

Consumer example:

```yaml
packages:
  xiao:
    url: https://github.com/zeroflow/esphome-xiao
    ref: v1.0.0
    files:
      - path: boards/xiao-esp32c6.yaml
        vars: { antenna: external }
      - path: addons/expansion-base.yaml
        vars: { expbase_rtc_enabled: "false" }
```

## 7. Bus ownership rules

- **UART** is point-to-point → always owned by the device package
  (`rs485_uart`, `gps_uart`). `buses/uart.yaml` only for a free Grove UART port.
- **I2C / SPI** (multi-drop) → owned by the **carrier board** (the board the
  XIAO plugs into; at most one per device) when the bus is hard-wired there.
  Stackable modules (XIAO-footprint boards on the pins) and Grove sensors only
  reference `xiao_i2c` / `xiao_spi`.
- **No owning carrier** (bare XIAO + modules): user imports `buses/*.yaml` once.
- Missing bus → ESPHome "Component <x> requires component i2c" (or "Couldn't find ID xiao_i2c" if another, differently named bus exists); each module header names
  its required bus.

| Carrier | I2C D4/D5 | SPI D8–D10 | Var |
|---|---|---|---|
| Expansion Base | always owns (OLED, RTC, Grove I2C hard-wired) | – (SD not in v1) | – |
| LED Driver | `leddrv_grove_mode`: `i2c` → owns · `neopixel` → D5 = 2nd strip · `none` → free | – | default `i2c` |
| COB LED Driver | `cobdrv_grove_mode` as above | – (D8/D9 are PWM) | default `i2c` |
| Grove Shield | `groveshield_grove_mode` as above (pin map unverified) | – | default `i2c` |
| RS485 | none — D4/D5 are the RS485 UART | – | – |
| Round Display | owns (touch, RTC) | owns (GC9A01) | – (phase: when pins verified) |
| ePaper Driver v2 | – | owns | – |
| W5500 | – | none — `ethernet:` takes pins directly | – |

| Stackable | Uses |
|---|---|
| IO Expander, Logger HAT | `xiao_i2c` |
| CAN (MCP2515) | `xiao_spi`, CS D7 |
| L76K GPS | own UART D6/D7 |
| Relay, RGB Matrix | GPIO D1 / D0 |

## 8. Board specifics

- **C6 antenna** — var `antenna: internal | external | switchable`, default
  `internal`. Always explicit: GPIO3 driven LOW (RF switch powered), GPIO14
  LOW = ceramic / HIGH = U.FL, set at early boot before Wi-Fi. `switchable`
  additionally exposes a restore-mode switch "External Antenna". Rationale: it is
  undocumented whether an unpowered RF switch passes the internal antenna; a
  default entity could let HA cut Wi-Fi remotely.
- **S3 Sense** — camera and PDM mic toggles. *Builder's call:* microSD is **not**
  in v1 for any package (S3 Sense, Expansion Base): ESPHome core has no SD-card
  component, and both slots sit on D8–D10, which would make two packages own
  `xiao_spi`. Pins are documented only; LED GPIO21 shares the Sense SD CS.
- **C5 / S3 Plus** — raw GPIO in their `xiao_dN` substitutions until upstream pin names ship.

## 9. v1 scope

Boards: C3, C5, C6, S3, S3 Sense, S3 Plus.
Add-ons (pins verified): Expansion Base, LED Driver, COB LED Driver, RS485,
IO Expander, Relay, RGB Matrix 6x10, ePaper Driver v2, ePaper EE02–05 (S3 Plus),
W5500, L76K GPS.
Later (pins unverified): Round Display, CAN (INT pin), Grove Shield, PowerBread,
Wio-SX1262, nRF52840.
Pin sources: `docs/research/2026-12-01-xiao-catalog.md`.

## 10. Support matrix (README.md, also internal tracking)

Tables follow the Seeed catalog (dev boards / add-ons / gadgets / not listed /
buses), one row per product: Product, Scope, Package, (Type), Status, Notes.

Status levels (ascending): ⚪ planned · 🟡 compiles (config-valid is checked in CI
but not shown) · 🟢 hw-tested on <board>; ⏳ later · 📅 phase 2 · ⚫ never · ➖ n/a. Add-ons are tested on every v1 board, so
there is no per-board column; board restrictions (EE0x, W5500: S3 Plus only) are
in Notes. Kept by hand; `scripts/validate.py` fails if a package under `boards/`,
`addons/` or `buses/` is missing from the README.

## 11. Release criteria and hardware

Hardware on hand (from wifi-airquality): XIAO ESP32-C3, XIAO ESP32-C6,
Expansion Base, LED Driver Board. *Builder's call:* v1.0.0 requires every v1
package at 🟠 compiles (at least one board each), and the four packages above
at 🟢 hw-tested on the hardware on hand, including the C6 antenna modes. Other
packages ship at 🟠 and are marked as such in the matrix. Hardware checks are
maintainer checkpoints in the plan.

## 12. Repository and publishing

Public GitHub repo `zeroflow/esphome-xiao`; Claude creates it, pushes and tags
freely (maintainer decision). Branch model per home CLAUDE.md:
`main` ← PR ← `claude/main` ← `claude/feature-*`.

## 13. Testing

- `scripts/validate.sh`: `esphome config` for every example; for packages with
  vars, one example per toggle-off and per enum value.
- Compile a representative subset (one per board) in CI.
- Hardware tests are manual and recorded in the matrix.
- Must verify early: relative `!include` inside a **remote** (`github://` / `url:`)
  package resolves inside the cloned repo. Code reading supports it (remote files
  are loaded from the clone via `yaml_util`, so includes resolve relative to the
  cloned file); confirm end-to-end on the first push. *Builder's call:* if it
  fails, fall back to approach B (parts are already individually importable) and
  file an upstream issue.

## 14. Migration of wifi-airquality

Not part of the v1 plan; it gets its own plan after the v1.0.0 tag. After esphome-xiao v1.0.0, wifi-airquality drops `packages/hardware/` and imports
esphome-xiao; it keeps `sensors/`, `aqi/`, `display/`. Id renames
(`bus_a` → `xiao_i2c`, `oled` → `expbase_oled`, `aqi_strip` → `leddrv_strip`, …)
are handled in that migration. Its README hint "pair LED driver with Expansion
Base" is physically impossible (both carriers) and disappears with the migration.

## 15. Left to the builder

- Exact part-file split inside each add-on directory.
- Example file naming and CI provider (GitHub Actions on the public repo).
- Default `name:` strings of entities.
- Whether buzzer uses `rtttl` only or also exposes an output id (keep
  wifi-airquality's `buzzer_out` + `buzzer` pattern unless there's a reason).
