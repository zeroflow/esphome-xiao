# Pin research for deferred ("later") add-ons — 2026-12-01

Primary sources first (Seeed schematics, Seeed GitHub, wiki); third-party marked.
All ESPHome components named exist in ESPHome 2026.11.1.

## Round Display for XIAO — confirmed (schematic v1.1, Seeed_Arduino_RoundDisplay)

| Signal | XIAO pin |
|---|---|
| LCD CS / DC | D1 / D3 |
| SPI SCK / MOSI | D8 / D10 (MISO D9 only for the SD card) |
| LCD + touch reset | none (RC power-on reset) |
| Backlight (MOSFET, active-high) | D6 via KE switch |
| Battery (470k/470k, ×2) | D0/A0 via KE switch |
| microSD CS | D2 |
| I2C SDA / SCL | D4 / D5 |
| Touch INT (active-low, pull-up) | D7 |

- Touch CHSC6X @0x2E (not FT6236) → `touchscreen: chsc6x`. RTC BM8563 @0x51 → `time: bm8563`.
- Display `mipi_spi` / `ili9xxx` model `GC9A01A`, no reset pin.
- KE switch exists on v1.1 boards (after 2023-04-07) only.
- Carrier: owns `xiao_i2c` and `xiao_spi`.
- Open: battery divider gated by PWR_EN?; touch INT polarity to verify on hardware.

## 24GHz mmWave for XIAO (LD2410B) — confirmed; two different products

- **Add-on module** (wiki `mmwave_for_xiao`): UART only — XIAO TX D3 → sensor RX, XIAO RX D2 ← sensor TX.
  Baud: wiki YAML says 9600, LD2410 factory default and wiki PC tool say 256000 → use 256000.
  ESPHome `ld2410`.
- **Seeed deep-sleep kit** (xiao-esphome-projects `xiao_24ghz_mmwave.yaml`, XIAO C6): UART D6/D7 @256000,
  radar power D8, battery ADC enable D9, battery ADC D1 (×2), wake D2; uses an external `ld2410` fork → phase 2 kit.

## CAN Bus Breakout Board (MCP2515) — confirmed (Eagle schematic)

CS D7 · INT D6 · SPI D8/D9/D10 · RESET pulled up. Crystal **16 MHz** (`clock: 16MHZ`; ESPHome default 8 MHz).
SN65HVD230, 120 Ω termination via pad P1. `canbus: mcp2515` has no interrupt option (polls).
Stackable, uses `xiao_spi`. D6 = default UART TX.

## Grove Base for XIAO — confirmed (KiCad v1.2)

| Port | pin 1 / pin 2 |
|---|---|
| J1 | D0 / D1 |
| J2 | D1 / D2 |
| J3 | D2 / D3 |
| J4, J5 (I2C) | D5 SCL / D4 SDA |
| J6 (UART) | D7 RX / D6 TX |
| J7 | D8 / D9 |
| J8 | D9 / D10 |

3V3 only; neighbouring ports share pins; no battery ADC. Carrier with dedicated I2C ports → owns `xiao_i2c`
(`grove_mode` as LED Driver). Open: silkscreen label ↔ J connector.

## XIAOML Kit (S3 Sense + expansion board) — partly verified (third-party course material)

LSM6DS3TR-C @0x6A (`lsm6ds`), SSD1306 72×40 @0x3C (`ssd1306_i2c`, rotation 180). I2C assumed D4/D5
(`Wire.begin()` defaults) — no schematic found. Open: real I2C pins, IMU INT, same product as "XIAO IMU (LSM6DS3) Kit"?

## Wio-SX1262 for XIAO — confirmed (Seeed schematics, Seeed code package, Meshtastic variants)

- **B2B kit (XIAO ESP32-S3):** NSS GPIO41 (D14), DIO1 GPIO39 (D12), RST GPIO42 (D15), BUSY GPIO40 (D13),
  RF_SW1 GPIO38 (D11), SPI D8/D9/D10; user button GPIO21 (= user LED), green LED GPIO48.
  Do not populate the 1×7 headers on an S3 (shorts GPIO1–5 to GPIO38–42; inferred from schematic).
- **Edge-pin module:** D0 button, D1 DIO1, D2 RST, D3 BUSY, D4 NSS, D5 RF_SW1, SPI D8/D9/D10.
- Both: TCXO 1.8 V on DIO3, DIO2 as RF switch → `sx126x: hw_version: sx1262, rf_switch: true, tcxo_voltage: 1_8V`.
  RF_SW1 needs a separate output. Open: RF_SW1 static high vs. RX/TX toggling — hardware test.

## Still unknown

1. XIAOML Kit I2C pins / schematic.
2. Wio-SX1262 RF_SW1 handling.
3. mmWave add-on shipped baud rate.
4. Grove Base silkscreen ↔ connector.
5. Round Display battery gating and touch INT polarity.
