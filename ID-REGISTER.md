# ID register

Every id and substitution an esphome-xiao package declares, and the file that
owns it. Ids and substitutions are global in an ESPHome config, so names must
be unique across packages (design §6).

## Pin substitutions (every board package)

| name | kind | owner | notes |
|---|---|---|---|
| `xiao_d0` … `xiao_d10` | substitution | `boards/*.yaml` | header pins; silkscreen name or raw GPIO (C5, S3 Plus) |
| `xiao_a0` … | substitution | `boards/*.yaml` | ADC pins the board's silkscreen labels (C3: a0–a3) |

## Ids and vars

| name | kind | owner | notes |
|---|---|---|---|
