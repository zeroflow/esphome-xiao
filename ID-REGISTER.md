# ID register

Every id and substitution an esphome-xiao package declares, and the file that
owns it. Ids and substitutions are global in an ESPHome config, so names must
be unique across packages (design §6).

## Pin substitutions (every board package)

| name | kind | owner | notes |
|---|---|---|---|
| `xiao_d0` … `xiao_d10` | substitution | `boards/*.yaml` | header pins; silkscreen name or raw GPIO (C5, S3 Plus) |
| `xiao_a0` … | substitution | `boards/*.yaml` | ADC pins the board's silkscreen labels (C3: a0–a3, C6: a0–a2) |

## Ids and vars

| name | kind | owner | notes |
|---|---|---|---|
| `antenna` | substitution (var) | `boards/xiao-esp32c6.yaml` | `internal` \| `external` \| `switchable`, default `internal` |
| `c6_rf_switch_power` | id (switch, internal) | `boards/xiao-esp32c6/rf-switch-power.yaml` | GPIO3 LOW = RF switch on |
| `c6_antenna_external` | id (switch) | `boards/xiao-esp32c6/antenna-*.yaml` | GPIO14; named "External Antenna" only in `switchable` |
