# Seeed XIAO inventory (research 2026-12-01, step 1)

Status legend: ✅ pins verified (wiki/official YAML) · ⚠️ partially/unverified · ❌ no ESPHome

## 1. MCU boards

| Board | ESPHome board id | D-aliases in ESPHome | Notes |
|---|---|---|---|
| ESP32-C3 | `seeed_xiao_esp32c3` | ✅ since 2026.7.0 (#17002) | no user LED |
| ESP32-C5 | `seeed_xiao_esp32c5` (since 2026.5.0) | ❌ missing → upstream PR | D0=1 D1=0 D2=25 D3=7 D4/SDA=23 D5/SCL=24 D6/TX=11 D7/RX=12 D8=8 D9=9 D10=10; LED=27, BOOT=28, BAT_ADC=6 (EN=26); 2.4/5 GHz WiFi 6 |
| ESP32-C6 | `seeed_xiao_esp32c6` | ✅ since 2026.7.0 | LED=15; RF switch GPIO3 (low=on), GPIO14 antenna select (low=ceramic, high=U.FL) → toggle candidate |
| ESP32-S3 | `seeed_xiao_esp32s3` | ✅ since 2026.7.0 | LED=21 (active-low), PSRAM |
| ESP32-S3 Sense | `seeed_xiao_esp32s3` | ✅ | camera (OV2640/3660), PDM mic CLK42/DATA41, microSD CS21 (shared with LED) → toggles camera/mic/sd |
| ESP32-S3 Plus | `seeed_xiao_esp32_s3_plus` | ❌ missing → upstream PR | D11–D19 = 38,39,40,41,42,10,13,12,11; 16 MB flash |
| nRF52840 / Sense | `xiao_ble` (nrf52, Zephyr) | ⚠️ | BLE only, partial support |
| nRF54L15 / nRF54LM20A | dev only (`xiao_nrf54lm20a`) | – | later |
| RP2040 / RP2040 Plus / RP2350 | `seeed_xiao_rp2040`, `_rp2040_plus`, `seeed_xiao_rp2350` | ⚠️ | no network → low value |
| SAMD21, RA4M1, MG24, STM32C5 | – | ❌ | out of scope |

## 2. Addon / expansion boards

| Board | Peripherals → pins | ESPHome components | Status |
|---|---|---|---|
| Expansion Base | SSD1306 OLED + PCF8563 RTC on I2C D4/D5, buzzer D3/A3, button D1, microSD CS D2 (SPI D8–D10), Grove I2C/UART | ssd1306_i2c, pcf8563, rtttl, gpio | ✅ (exists in wifi-airquality); servo pin, OLED addr ⚠️ |
| LED Driver Board | strip A0/D0, button D3, Grove I2C | esp32_rmt_led_strip | ✅ (exists in wifi-airquality, i2c + neopixel variants) |
| COB LED Driver | on/off D0, D1; PWM (active-low) D2, D3, D8, D9 | ledc, output | ✅ |
| RS485 Expansion | TX D4, RX D5, DE D2 | uart, modbus(_controller) | ✅ |
| CAN Bus Expansion | MCP2515 SPI, CS D7 | mcp2515 | ⚠️ INT pin |
| IO Expander | MCP23017 @0x21 (0x20 via J2), INTA D0/INTB D1/RST D6 jumpers | mcp23017 | ✅ |
| 6x10 RGB Matrix | 60× WS2812 on D0 | esp32_rmt_led_strip (+ addressable display) | ✅ |
| Relay Add-on | relay D1 | switch gpio | ✅ |
| Round Display | GC9A01 SPI, touch I2C (CHSC6X? FT6236?), PCF8563, microSD CS D2 | ili9xxx GC9A01A, pcf8563 | ⚠️ CS/DC/BL/touch unverified |
| ePaper Driver Board v2 | RST D0, CS D1, BUSY D2, DC D3, SCK D8, MOSI D10 | waveshare_epaper / epaper_spi | ✅ |
| ePaper Display Board EE02–EE05 | (S3 Plus) CS D7, DC D16, RST D11, BUSY D3 inv, CLK D8, MOSI D10 | waveshare_epaper / epaper_spi | ✅ (Seeed cookbook) |
| W5500 Ethernet (PoE) | SCK D8, MISO D9, MOSI D10, CS D1, INT GPIO10 (=D16 Plus) | ethernet W5500 | ✅ (Seeed YAML) |
| L76K GNSS | UART D6/D7, 9600 | gps | ✅ |
| Bus Servo Driver | UART D6/D7 | uart (no ST/SC component) | ✅ pins, ⚠️ no component |
| Grove Shield | Grove I2C ×2, UART | – | ⚠️ pin map image only |
| Logger HAT (3rd party) | SHT40, BH1750, PCF8563 I2C; RTC INT D0, bat D1, sensor power D10 | sht4x, bh1750, pcf8563, adc | ✅ (3rd party) |
| PowerBread | INA3221, ST7735 | ina3221, st7735 | ⚠️ |
| Wio-SX1262 (kit, B2B) | NSS 41, RST 42, DIO1 39, BUSY 40, RF-SW 38 | sx126x | ⚠️ 3rd-party sources |

## 3. XIAO-based kits / finished products (Seeed has official YAMLs)

| Product | Base | ESPHome |
|---|---|---|
| 7.5" ePaper Panel | C3 | waveshare_epaper 7.50inv2 (CLK 8, MOSI 10, CS 3, DC 5, BUSY 4 inv, RST 2) |
| TRMNL 7.5" DIY Kit | S3 Plus | like EE04; keys GPIO2/3/5, bat ADC GPIO1 (EN 6) |
| reTerminal E1001–E1004 | S3 | official cookbooks |
| IPS Display 1.47"/1.14"/0.96" | S3 Plus / nRF Plus | JD9853A no driver; pin table vs. sample code mismatch ⚠️ |
| Smart IR Mate | C3 | remote_transmitter D1, receiver D2 inv, touch D3, motor D4, WS2812 GPIO7 |
| 24 GHz mmWave for XIAO | C3/C6 | ld2410 — wiki D2/D3 vs YAML D6/D7 ⚠️ |
| MR24HPC1 kit | C3 | seeed_mr24hpc1, D2/D3 |
| MR60BHA2 / MR60FDA2 kits | C6 | seeed_mr60bha2/fda2, UART D6/D7, WS2812 D0, BH1750 I2C |
| 2-ch WiFi AC Relay | C3 | bl0942 UART (TX3/RX2), coils 4–7 |
| 6-ch WiFi Relay | C6 | relays D2,D3,D1,D0,D8,D10 |
| 2-ch AC Energy Meter | C6 | bl0939 UART D6/D7 |
| Soil Moisture Monitor, IoT Button | C6 | adc / led strip + deep sleep |

## Reference sources
- Seeed official ESPHome configs: https://github.com/Seeed-Studio/xiao-esphome-projects
- https://github.com/Seeed-Projects/ESPHome_XIAO-ESP32S3, https://seeed-projects.github.io/OSHW-reTerminal-Series-E-D/
- Seeed wiki (wiki.seeedstudio.com) per-product getting-started pages
- ESPHome `esphome/components/esp32/boards.py` (aliases from #17002, release 2026.7.0)
