# ID register

Every id and substitution an esphome-xiao package declares, and the file that
owns it. Ids and substitutions are global in an ESPHome config, so names must
be unique across packages (design §6).

## Pin substitutions (every board package)

| name | kind | owner | notes |
|---|---|---|---|
| `xiao_d0` … `xiao_d10` | substitution | `boards/*.yaml` | header pins; silkscreen name or raw GPIO (C5, S3 Plus) |
| `xiao_a0` … | substitution | `boards/*.yaml` | ADC pins the board's silkscreen labels (C3: a0–a3, C6: a0–a2, S3 / S3 Plus: a0–a5, a8–a10, C5: a0) |
| `xiao_d11` … `xiao_d19` | substitution | `boards/xiao-esp32s3-plus.yaml` | S3 Plus back pads only |
| `xiao_b2b_38` … `xiao_b2b_42` | substitution | `boards/xiao-esp32s3.yaml`, `boards/xiao-esp32s3-plus.yaml` (S3 Sense inherits) | GPIO38–42 on the B2B connector |

## Ids and vars

| name | kind | owner | notes |
|---|---|---|---|
| `antenna` | substitution (var) | `boards/xiao-esp32c6.yaml` | `internal` \| `external` \| `switchable`, default `internal` |
| `c6_rf_switch_power` | id (switch, internal) | `boards/xiao-esp32c6/rf-switch-power.yaml` | GPIO3 LOW = RF switch on |
| `c6_antenna_external` | id (switch) | `boards/xiao-esp32c6/antenna-*.yaml` | GPIO14; named "External Antenna" only in `switchable` |
| `s3sense_camera_enabled` | substitution (var) | `boards/xiao-esp32s3-sense.yaml` | default `"true"` |
| `s3sense_mic_enabled` | substitution (var) | `boards/xiao-esp32s3-sense.yaml` | default `"true"` |
| `s3sense_camera` | id (esp32_camera) | `boards/xiao-esp32s3-sense/camera.yaml` | "Camera" |
| `s3sense_sccb` | id (i2c) | `boards/xiao-esp32s3-sense/camera.yaml` | camera control bus GPIO40/39; own I2C devices need `i2c_id: xiao_i2c` |
| `s3sense_i2s` | id (i2s_audio) | `boards/xiao-esp32s3-sense/mic.yaml` | PDM clock GPIO42 |
| `s3sense_mic` | id (microphone) | `boards/xiao-esp32s3-sense/mic.yaml` | PDM data GPIO41 |
| `xiao_i2c` | id (i2c) | `buses/i2c.yaml` | D4/D5; included by bus-owning carriers (Expansion Base, LED Driver, COB LED Driver, Round Display) |
| `xiao_spi` | id (spi) | `buses/spi.yaml` | D8/D9/D10; included by the Round Display |
| `xiao_uart` | id (uart) | `buses/uart.yaml` | D6/D7 |
| `xiao_uart_baud_rate` | substitution (var) | `buses/uart.yaml` | default `"115200"` |
| `expbase_oled_enabled` / `_rtc_` / `_buzzer_` / `_button_` | substitution (var) | `addons/expansion-base.yaml` | default `"true"` |
| `expbase_font` | id (font) | `addons/expansion-base/oled.yaml` | Roboto 14 |
| `expbase_oled` | id (display) | `addons/expansion-base/oled.yaml` | ssd1306_i2c 0x3C, no default content |
| `expbase_rtc` | id (time) | `addons/expansion-base/rtc.yaml` | pcf8563 0x51, polled every 15min |
| `expbase_sntp` | id (time) | `addons/expansion-base/rtc.yaml` | needs wifi/ethernet |
| `expbase_buzzer_out` | id (output) | `addons/expansion-base/buzzer.yaml` | ledc D3 |
| `expbase_buzzer` | id (rtttl) | `addons/expansion-base/buzzer.yaml` | |
| `expbase_button` | id (binary_sensor) | `addons/expansion-base/button.yaml` | "User Button", D1 |
| `leddrv_led_count` | substitution (var) | `addons/led-driver.yaml` | default `"10"` |
| `leddrv_grove_mode` | substitution (var) | `addons/led-driver.yaml` | `i2c` \| `neopixel` \| `none`, default `i2c` |
| `leddrv_grove_led_count` | substitution (var) | `addons/led-driver.yaml` | default `"10"` |
| `leddrv_strip` | id (light) | `addons/led-driver.yaml` | "LED Strip", D0 |
| `leddrv_button` | id (binary_sensor) | `addons/led-driver.yaml` | "Driver Button", D3 |
| `leddrv_grove_strip` | id (light) | `addons/led-driver/grove-neopixel.yaml` | "Grove LED Strip", D5 |
| `cobdrv_grove_mode` | substitution (var) | `addons/cob-led-driver.yaml` | `i2c` \| `none`, default `i2c` |
| `cobdrv_out1`, `cobdrv_out2` | id (output gpio) | `addons/cob-led-driver.yaml` | D0, D1 |
| `cobdrv_switch1`, `cobdrv_switch2` | id (switch) | `addons/cob-led-driver.yaml` | "COB Power 1/2" |
| `cobdrv_pwm1` … `cobdrv_pwm4` | id (output ledc) | `addons/cob-led-driver.yaml` | D2, D3, D8, D9, inverted |
| `cobdrv_light1` … `cobdrv_light4` | id (light) | `addons/cob-led-driver.yaml` | "COB 1" … "COB 4" |
| `rs485_baud_rate` | substitution (var) | `addons/rs485.yaml` | default `"9600"` |
| `rs485_uart` | id (uart) | `addons/rs485.yaml` | D4 TX / D5 RX |
| `ioexp_address` | substitution (var) | `addons/io-expander.yaml` | default `"0x21"` |
| `ioexp` | id (mcp23017) | `addons/io-expander.yaml` | uses `xiao_i2c` |
| `relay_switch` | id (switch) | `addons/relay.yaml` | "Relay", D1 |
| `rgbmtx_strip` | id (light) | `addons/rgb-matrix.yaml` | "RGB Matrix", D0, 60 LEDs |
| `gps_uart` | id (uart) | `addons/l76k-gps.yaml` | D6 TX / D7 RX, 9600 |
| `gps_gnss` | id (gps) | `addons/l76k-gps.yaml` | |
| `epd_model` | substitution (var) | `addons/epaper-driver-v2.yaml`, `addons/epaper-ee0x.yaml` | default `7.50inv2`; the two packages are mutually exclusive carriers |
| `epd_busy_inverted` | substitution (var) | same | default `"true"` |
| `epd_display` | id (display) | same | waveshare_epaper, `update_interval: never` |
| `xiao_spi` (ePaper) | id (spi) | same | declared by the ePaper carriers without MISO |
| `w5500_eth` | id (ethernet) | `addons/w5500.yaml` | S3 Plus only |
| `rounddisp_touch_enabled` / `_rtc_` / `_battery_` | substitution (var) | `addons/round-display.yaml` | default `"true"` |
| `rounddisp_display` | id (display) | `addons/round-display.yaml` | mipi_spi GC9A01A, CS D1, DC D3, no default content |
| `rounddisp_backlight_out` | id (output ledc) | `addons/round-display.yaml` | D6 |
| `rounddisp_backlight` | id (light) | `addons/round-display.yaml` | "Display Backlight", RESTORE_DEFAULT_ON |
| `rounddisp_touch` | id (touchscreen) | `addons/round-display/touch.yaml` | chsc6x 0x2E, INT D7 |
| `rounddisp_rtc` | id (time) | `addons/round-display/rtc.yaml` | bm8563 0x51, polled every 15min |
| `rounddisp_sntp` | id (time) | `addons/round-display/rtc.yaml` | needs wifi/ethernet |
| `rounddisp_battery` | id (sensor) | `addons/round-display/battery.yaml` | "Battery Voltage", A0 ×2 |
| `canbus_bit_rate` | substitution (var) | `addons/can-bus.yaml` | default `500KBPS` |
| `canbus_can_id` | substitution (var) | `addons/can-bus.yaml` | default `"0x100"` |
| `canbus_mcp` | id (canbus) | `addons/can-bus.yaml` | mcp2515, CS D7, 16 MHz, uses `xiao_spi` |
| `mmwave_presence_enabled` | substitution (var) | `addons/mmwave-24ghz.yaml` | default `"true"` |
| `mmwave_uart` | id (uart) | `addons/mmwave-24ghz.yaml` | D3 TX / D2 RX, 256000 |
| `mmwave_radar` | id (ld2410) | `addons/mmwave-24ghz.yaml` | |
| `mmwave_presence`, `mmwave_moving`, `mmwave_still` | id (binary_sensor) | `addons/mmwave-24ghz/presence.yaml` | "Presence", "Moving Target", "Still Target" |
| `sx1262_frequency` | substitution (var) | `addons/wio-sx1262.yaml`, `addons/wio-sx1262-b2b.yaml` | default `868.1MHz`; the two packages are mutually exclusive |
| `sx1262_radio` | id (sx126x) | same | LoRa, TCXO 1.8 V, DIO2 RF switch, uses `xiao_spi` |
| `sx1262_rf_sw1` | id (switch, internal) | same | RF_SW1 held high = RX (edge D5, B2B GPIO38); switch low around TX |
| `sx1262_button` | id (binary_sensor) | `addons/wio-sx1262.yaml` | "LoRa Button", D0 (edge module only) |
