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

## Ids and vars

| name | kind | owner | notes |
|---|---|---|---|
| `antenna` | substitution (var) | `boards/xiao-esp32c6.yaml` | `internal` \| `external` \| `switchable`, default `internal` |
| `c6_rf_switch_power` | id (switch, internal) | `boards/xiao-esp32c6/rf-switch-power.yaml` | GPIO3 LOW = RF switch on |
| `c6_antenna_external` | id (switch) | `boards/xiao-esp32c6/antenna-*.yaml` | GPIO14; named "External Antenna" only in `switchable` |
| `s3sense_camera_enabled` | substitution (var) | `boards/xiao-esp32s3-sense.yaml` | default `"true"` |
| `s3sense_mic_enabled` | substitution (var) | `boards/xiao-esp32s3-sense.yaml` | default `"true"` |
| `s3sense_camera` | id (esp32_camera) | `boards/xiao-esp32s3-sense/camera.yaml` | "Camera" |
| `s3sense_i2s` | id (i2s_audio) | `boards/xiao-esp32s3-sense/mic.yaml` | PDM clock GPIO42 |
| `s3sense_mic` | id (microphone) | `boards/xiao-esp32s3-sense/mic.yaml` | PDM data GPIO41 |
