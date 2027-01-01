# Backlog

Open work, grouped by who or what it waits for. Status per product lives in the README matrix.
Code changes run through OpenSpec: each one below is proposed under its name when its work starts.

## Follow-up changes

| Change | Content | Waiting for |
|---|---|---|
| `grove-sensor-examples` | five to six themed example configs | nothing |
| `phase-2-kits` | kits without a Seeed config, split per kit when started | nothing |
| `silkscreen-pin-names` | C5 and S3 Plus use pin names instead of GPIO numbers | ESPHome release with the upstream PR |
| `s3-sense-back-pads` | `xiao_d11` … `xiao_d19` on the S3 Sense | proof that current base boards have the pads |
| `xiaoml-imu-kit` | package for the XIAOML/IMU kit | schematic or hardware |

### `grove-sensor-examples` (decided 2026-12-01)
- **No sensor packages.** Sensors go into a few themed `examples/` (about 5–6: air quality, climate/temperature,
  garden/soil analog, presence/motion, scale). Each example is a full device config, like the existing ones.
- An example earns its place through what it documents in comments: Grove addresses that differ from the
  ESPHome default (e.g. SHT35, BME280 — verify per module), compensation between sensors (SGP4x ← temp/hum,
  SCD4x ← pressure, SEN5x temperature offset), Grove port → pin and ADC setup for analog modules (watch for
  5 V modules on the 3.3 V ADC).
- Air-quality example built around SHT41 + SEN55 (from wifi-airquality). wifi-airquality keeps its own sensor
  packages; only its board/add-on parts migrate.
- README gets one row per covered sensor, pointing to its example.
- Catalog with ESPHome mapping (first pass): `docs/research/2026-12-01-grove-sensors.md`.

### `phase-2-kits`
- Gadgets / kits under `kits/` — only where Seeed has no config of its own. Kits with a Seeed config in
  `Seeed-Studio/xiao-esphome-projects` are linked from the README (scope `seeed`), no package (decided 2026-12-01).
- Seeed's repo is GPL-3.0: take facts (pins), never copy YAML into this MIT repo.

### `silkscreen-pin-names`
- ESPHome PR "[esp32] Pin names for Seeed XIAO ESP32-C5 and ESP32-S3 Plus" (maintainer opens it). Once
  released, switch `boards/xiao-esp32c5.yaml` and `boards/xiao-esp32s3-plus.yaml` to silkscreen names.
- Optional cleanup: share the S3 D0–D10 pin table between S3 and S3 Plus (identical GPIOs; only the
  substitution values differ while the Plus has no ESPHome pin names).

### `s3-sense-back-pads`
Seeed's line-up is a hierarchy: **S3** (castellations + B2B connector — Seeed ships the Wio-SX1262 B2B kit with a
plain S3; corrected 2026-12-01) → **S3 Plus** (adds the back pads D11–D19) → **S3 Sense** (camera/mic/SD board on
the B2B connector; product photos show a `D12` pad, so current Sense base boards look like Plus boards).
- Verify whether current S3 Sense base boards expose D11–D19. If yes, give `xiao-esp32s3-sense.yaml` the
  `xiao_d11` … `xiao_d19` substitutions.
- Do **not** let Sense inherit `xiao-esp32s3-plus.yaml`: Seeed lists 16 MB flash for the Plus and 8 MB for the
  Sense, and the board id sets the flash size — a Plus partition table on an 8 MB module breaks OTA.

### `xiaoml-imu-kit`
- I2C pins unconfirmed (no schematic) — needs hardware or a schematic.

## Hardware checks (maintainer)
- **C6 `antenna: external` / `switchable`** — needs a U.FL antenna on the test C6 (`internal` is hw-tested).
- **Expansion Base on hardware:** OLED content, buzzer and user button are configured and log no errors on
  the C6, but were not checked by eye yet; RTC holding time across a reboot without Wi-Fi not tested.
- **LED Driver `i2c` mode** and the terminal-block strip (`leddrv_strip`) — only the Grove stick in
  `neopixel` mode is hw-tested.
- **S3 Sense microphone** — the camera is hw-tested; the mic part (`s3sense_mic`) is not.
  Observation: free heap 203 KB vs. 222 KB on the previous hand-written firmware (same camera settings).
- **v1.1 add-ons (compile-only; no hardware on hand, v1.1.0 ships without these checks — decided 2027-01-01):** Round Display (touch INT polarity, colour inversion, battery divider gating, backlight via
  KE switch), CAN Bus (16 MHz bit timing on a real bus), mmWave (shipped baud rate 256000 vs. 9600),
  Wio-SX1262 (RF_SW1 static high vs. RX/TX toggling, edge-module button polarity).

## Release (maintainer)
- **v1.1.0** — prepared: every import uses `ref: v1.1.0`, notes in `docs/releases/v1.1.0.md`. Open: merge the PR to
  `main`, tag `v1.1.0`, publish the GitHub release. Imports fail for users until the tag exists.

## Other repos
- wifi-airquality migrates to esphome-xiao after v1.0.0 (id renames: `bus_a` → `xiao_i2c`, `oled` →
  `expbase_oled`, `aqi_strip` → `leddrv_strip`/`leddrv_grove_strip`, …).

## Decided, no work planned
- Grove Base: no package — passive board, `buses/i2c.yaml` / `buses/uart.yaml` cover it (decided 2026-12-01).
- Two board packages imported together are not detected — by design: two boards cannot be combined physically, so no guard (decided 2026-12-01; a guard via marker substitutions would work without a runtime component).
