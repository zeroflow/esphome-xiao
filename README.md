# esphome-xiao

Composable [ESPHome](https://esphome.io) packages for Seeed Studio XIAO boards
and add-ons: pick a board, pick a carrier or modules, set a few vars.

> Community project, not affiliated with Seeed Studio.
> Status: **v1.1.0** — the matrix below is also the progress tracker.
> Current rules: [`openspec/specs/`](openspec/specs/). Design history: [`docs/superpowers/specs/`](docs/superpowers/specs/).

## Usage

Requires ESPHome ≥ 2026.10.0. Your config keeps its own `esphome: name`, `logger`,
`api`, `ota` and `wifi`; the packages add the hardware.

```yaml
esphome:
  name: my-xiao

packages:
  xiao:
    url: https://github.com/zeroflow/esphome-xiao
    ref: v1.1.0
    files:
      - path: boards/xiao-esp32c6.yaml
        vars: { antenna: external }
      - path: addons/expansion-base.yaml
        vars: { expbase_rtc_enabled: "false" }
```

Complete device configs: [`examples/`](examples/). Open work: [`docs/BACKLOG.md`](docs/BACKLOG.md).

### How the packages fit together

- **Exactly one board package** (`boards/`): the MCU plus pin substitutions `xiao_d0` …
  `xiao_d10` (S3 Plus: up to `xiao_d19`). Add-ons only use these, so they work on
  every v1 board — except the ePaper EE0x board and the W5500 adapter, which need the
  S3 Plus back pads, and the Wio-SX1262 B2B kit, which needs the B2B connector of the S3 family. ESPHome does not notice a second board package: the later one
  silently wins, so import only one.
- **At most one carrier** (the board the XIAO plugs into: Expansion Base, LED Driver,
  COB LED Driver, RS485, Round Display, ePaper boards). A carrier owns the I2C/SPI bus that is wired
  on it (`xiao_i2c`, `xiao_spi`).
- **Any number of stackable modules** (IO Expander, Relay, RGB Matrix, GPS, CAN Bus, mmWave, Wio-SX1262). They use
  the bus but never declare it. Without a bus-owning carrier, add `buses/i2c.yaml` or
  `buses/spi.yaml` once.
- **Toggles and modes** are vars: `<prefix>_<part>_enabled: "false"` switches a part
  off; enum vars (`antenna`, `leddrv_grove_mode`, `cobdrv_grove_mode`) pick a variant
  and reject unknown values. A value passed with `vars:` applies inside that package
  only; if your own config also reads it (`${expbase_rtc_enabled}`), set it under
  top-level `substitutions:` instead — that works for the package too.
- **Customise** with `!extend <id>` — e.g. OLED content, LED effects, bus frequency.
  Every id and var is listed in [`ID-REGISTER.md`](ID-REGISTER.md).
- Pin conflicts (e.g. Relay and the Expansion Base button both on D1) are reported by
  ESPHome itself.

## Support matrix

Structure follows the [Seeed XIAO product catalog](https://www.seeedstudio.com/xiao-series-page/products/)
(23 dev boards · 22 add-ons · 18 gadgets, as of 2026-12-01), plus related products
that are not listed there.

**Scope:** `v1` first release · `v1.1` second release · `later` planned, blocked on something (see notes) ·
`phase 2` gadgets/kits · `seeed` finished product covered by Seeed's own config in
[Seeed-Studio/xiao-esphome-projects](https://github.com/Seeed-Studio/xiao-esphome-projects), no package planned ·
`n/a` passive accessory, nothing to configure ·
`never` not possible with ESPHome (no platform, no radio, no component) — not planned.

**Status:** ⚪ planned for v1 · 🟡 compiles · 🟢 hw-tested (board) ·
⏳ later · 📅 phase 2 · 🔗 Seeed config (linked) · ⚫ never · ➖ nothing to configure

### Dev boards (23)

| Product | Scope | Package | Status | Notes |
|---|---|---|---|---|
| XIAO ESP32-C3 | v1 | `boards/xiao-esp32c3.yaml` | 🟢 hw-tested (C3) | hw on hand |
| XIAO ESP32-S3 | v1 | `boards/xiao-esp32s3.yaml` | 🟢 hw-tested (via S3 Sense) | |
| XIAO ESP32-S3 Plus | v1 | `boards/xiao-esp32s3-plus.yaml` | 🟡 | D11–D19; raw GPIO until upstream pin names ship |
| XIAO ESP32-S3 Sense | v1 | `boards/xiao-esp32s3-sense.yaml` | 🟢 hw-tested (S3 Sense, camera) | vars camera / mic; microSD not in v1 |
| XIAO ESP32-C6 | v1 | `boards/xiao-esp32c6.yaml` | 🟢 hw-tested (C6) | var `antenna`; hw-tested with `internal` only — `external` / `switchable` untested |
| XIAO ESP32-C5 | v1 | `boards/xiao-esp32c5.yaml` | 🟡 | raw GPIO until upstream pin names ship |
| XIAO nRF52840 | later | – | ⏳ | ESPHome `nrf52` (Zephyr), BLE only, partial support |
| XIAO nRF52840 Plus | later | – | ⏳ | as nRF52840; board id unverified |
| XIAO nRF52840 Sense | later | – | ⏳ | as nRF52840, + IMU + mic |
| XIAO nRF52840 Sense Plus | later | – | ⏳ | as nRF52840 Plus |
| XIAO nRF54L15 | later | – | ⏳ | ESPHome `dev` only |
| XIAO nRF54L15 Sense | later | – | ⏳ | ESPHome `dev` only |
| XIAO nRF54LM20A | later | – | ⏳ | ESPHome `dev` only |
| XIAO nRF54LM20A Sense | later | – | ⏳ | ESPHome `dev` only |
| XIAO RP2040 | never | – | ⚫ | ESPHome `rp2040` works, but no radio → no API/Wi-Fi |
| XIAO RP2040 Plus | never | – | ⚫ | as RP2040 |
| XIAO RP2350 | never | – | ⚫ | as RP2040 |
| XIAO MG24 | never | – | ⚫ | no ESPHome platform (EFR32) |
| XIAO MG24 Sense | never | – | ⚫ | no ESPHome platform |
| XIAO SAMD21 | never | – | ⚫ | no ESPHome platform |
| XIAO SAMD21 Plus | never | – | ⚫ | no ESPHome platform |
| XIAO RA4M1 | never | – | ⚫ | no ESPHome platform |
| XIAO STM32C5 | never | – | ⚫ | no ESPHome platform |

### Add-ons (22)

Add-ons work on every v1 board unless the notes say otherwise.

| Product | Scope | Package | Type | Status | Notes |
|---|---|---|---|---|---|
| L76K GNSS Module | v1 | `addons/l76k-gps.yaml` | stackable | 🟡 | own UART D6/D7, `gps` |
| LED Driver Board | v1 | `addons/led-driver.yaml` | carrier | 🟢 hw-tested (C3, neopixel) | hw on hand; `leddrv_grove_mode` i2c / neopixel / none |
| 24GHz mmWave Human Static Presence Module | v1.1 | `addons/mmwave-24ghz.yaml` | stackable | 🟡 | own UART D2/D3 @256000, `ld2410`; var `mmwave_presence_enabled`; Seeed's D6/D7 YAML is a separate C6 kit |
| Expansion Base | v1 | `addons/expansion-base.yaml` | carrier | 🟢 hw-tested (C6) | hw on hand; OLED, RTC, buzzer, button; SD not in v1 |
| CAN Bus Breakout Board | v1.1 | `addons/can-bus.yaml` | stackable | 🟡 | uses `xiao_spi`; CS D7, 16 MHz crystal; INT D6 driven by the chip but not read (polled) — keep D6 free |
| Grove Base | n/a | – | carrier | ➖ | passive (pins only): use `buses/i2c.yaml` / `buses/uart.yaml`; port map in `docs/research/2026-12-01-later-addons-pins.md` |
| Round Display | v1.1 | `addons/round-display.yaml` | carrier | 🟡 | owns `xiao_i2c` + `xiao_spi`; touch / RTC / battery vars; D6/D7 used → no UART/GPS; SD not in v1.1 |
| OV5640 Camera for S3 Sense | v1 | part of `xiao-esp32s3-sense` | – | 🟡 | covered by the camera var |
| 2.4GHz Rod Antenna | n/a | – | – | ➖ | use with C6 `antenna: external` |
| COB LED Driver Board | v1 | `addons/cob-led-driver.yaml` | carrier | 🟡 | PWM active-low D2/D3/D8/D9; `cobdrv_grove_mode` |
| 6x10 RGB WS2812 Matrix | v1 | `addons/rgb-matrix.yaml` | stackable | 🟡 | data D0 |
| XIAO Starter Kit | n/a | – | – | ➖ | Grove sensor bundle; candidate for a later `sensors/` |
| ePaper Driver Board | v1 | `addons/epaper-driver-v2.yaml` | carrier | 🟡 | owns `xiao_spi` |
| 1-Channel Relay | v1 | `addons/relay.yaml` | stackable | 🟡 | D1 |
| Bus Servo Driver Board | never | – | – | ⚫ | no ESPHome component for ST/SC servos |
| RS485 Breakout Board | v1 | `addons/rs485.yaml` | carrier | 🟡 | UART on D4/D5, DE D2 → no I2C |
| 7-Pin Male Header | n/a | – | – | ➖ |  |
| 2.4GHz FPC Antenna (nRF54L15) | n/a | – | – | ➖ |  |
| Aluminum Heat Sink | n/a | – | – | ➖ |  |
| Acrylic Case for Expansion Base | n/a | – | – | ➖ |  |
| Machine Learning Practical Class Kit | n/a | – | – | ➖ | course kit |
| XIAO IMU (LSM6DS3) Kit | later | – | – | ⏳ | LSM6DS3TR-C 0x6A + SSD1306 72×40; I2C pins still unconfirmed (no schematic) |

### Gadgets (18) — phase 2

| Product | Scope | Status | Notes |
|---|---|---|---|
| 1.47" IPS Touch Display (ESP32-S3) | phase 2 | 📅 | JD9853A has no ESPHome driver; pin table vs. sample code mismatch |
| 1.47" IPS Touch Display (nRF52840) | later | ⏳ | after the nRF52840 boards; JD9853A has no ESPHome driver |
| 60GHz mmWave Breathing/Heartbeat MR60BHA2 | seeed | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/seeedstudio-mr60bha2-kit) — `seeed_mr60bha2`, C6 |
| Smart IR Mate | seeed | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/xiao_smart_ir_mate) — C3, remote_transmitter/receiver |
| 1.14" IPS Display (ESP32-S3) | phase 2 | 📅 | S3 Plus; driver to identify |
| Vision AI Camera | phase 2 | 📅 | RS485 chaining; to investigate |
| 6-Channel Wi-Fi 5V DC Relay | seeed | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/seeedstudio-6-channel-relay) — C6 |
| W5500 Ethernet Adapter (PoE) | v1 | 🟡 | pulled into v1 as `addons/w5500.yaml`; S3 Plus |
| Soil Sensor | seeed | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/xiao-soil-moisture-monitor) — C6, ADC + deep sleep |
| 60GHz mmWave Fall Detection MR60FDA2 | seeed | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/seeedstudio-mr60fda2-kit) — `seeed_mr60fda2`, C6 |
| 0.96" IPS Display (ESP32-S3) | phase 2 | 📅 | S3 Plus; driver to identify |
| XIAO Debug Mate | never | ⚫ | debug probe, not an ESPHome target |
| 1.14" IPS Display (nRF52840) | later | ⏳ | after the nRF52840 boards |
| MIDI Synthesizer | never | ⚫ | no ESPHome component |
| 2-Channel Wi-Fi AC Relay | seeed | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/seeedstudio-2-channel-relay) — C3, `bl0942` |
| 0.96" IPS Display (nRF52840) | later | ⏳ | after the nRF52840 boards |
| Bus Servo Adapter | never | ⚫ | no ESPHome component |
| 2-Channel AC Wi-Fi Energy Meter | seeed | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/xiao_2_channel_wifi_ac_energy_meter) — C6, `bl0939` |

### Not on the catalog page

| Product | Scope | Package | Status | Notes |
|---|---|---|---|---|
| IO Expander (MCP23017) | v1 | `addons/io-expander.yaml` | 🟡 | uses `xiao_i2c` |
| ePaper Display Board EE02–EE05 | v1 | `addons/epaper-ee0x.yaml` | 🟡 | S3 Plus only |
| 7.5" ePaper Panel | phase 2 | – | 📅 | C3 |
| TRMNL 7.5" DIY Kit | phase 2 | – | 📅 | S3 Plus |
| reTerminal E1001–E1004 | phase 2 | – | 📅 | Seeed has official cookbooks |
| 24GHz mmWave kit (battery, deep sleep) | seeed | – | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/xiao_24ghz_mmwave) — C6, UART D6/D7, radar power D8; not the same as `addons/mmwave-24ghz.yaml` |
| Seeed Studio IoT Button V1/V2 | seeed | – | 🔗 | [Seeed YAML](https://github.com/Seeed-Studio/xiao-esphome-projects/tree/main/projects/seeedstudio-iot-button) — C6 inside |
| Wio-SX1262 for XIAO (LoRa) | v1.1 | `addons/wio-sx1262.yaml` (edge-pin module) · `addons/wio-sx1262-b2b.yaml` (B2B kit: S3, S3 Plus, S3 Sense without camera/mic) | 🟡 | uses `xiao_spi`; `sx126x`, var `sx1262_frequency` (868.1MHz, 14 dBm); RF_SW1 high = RX, switch low around TX — unverified |
| Logger HAT (third party) | later | – | ⏳ | SHT40, BH1750, PCF8563 |

### Buses

| Package | Status | Notes |
|---|---|---|
| `buses/i2c.yaml` | 🟡 | `xiao_i2c`, only without a bus-owning carrier |
| `buses/spi.yaml` | 🟡 | `xiao_spi` |
| `buses/uart.yaml` | 🟡 | `xiao_uart` |

## License

[MIT](LICENSE)
