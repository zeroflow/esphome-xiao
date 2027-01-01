# Review notes: evidence for the baseline specs

Checked on 2027-01-01 at `ac6299a` with ESPHome 2026.11.1. `V/` = `tests/valid/`, `I/` = `tests/invalid/`, `R/` = `tests/remote/` (run in CI only). "Matrix" = `scripts/validate.py --board-matrix`.

| Scenario | Evidence |
|---|---|
| **board-packages** | |
| Minimal device | `V/c3-pins`; no `logger`, `api`, `ota` or `wifi` key in `boards/` |
| ESPHome too old | `min_version: 2026.10.0` in every board file (S3 Sense through the S3); asserted in `V/c3-pins`. Not run with an old ESPHome |
| Same add-on on different boards | Matrix |
| Back pads on the S3 Plus | `boards/xiao-esp32s3-plus.yaml` (`xiao_d11: "38"`) |
| Pin not present on the board | `I/c6-ee0x`, `I/c6-wio-sx1262-b2b` |
| Default antenna | `V/c6-antenna-internal` |
| Switchable antenna | `V/c6-antenna-switchable` |
| Camera off | `V/s3sense-camera-off`; the control bus is declared in `camera.yaml` only |
| B2B add-on with the camera on | `I/s3sense-wio-sx1262-b2b` |
| **addon-packages** | |
| Board changed | Matrix; every pin in `addons/` is a `${xiao_…}` substitution |
| Unsupported board | Matrix, `I/c6-ee0x` |
| Display without content | no `lambda` or `pages` in `addons/` outside comments |
| Reading a package | all headers have Configures, Bus, Exported ids, Vars, Boards, Import; pins are under "Pin map" or in the text |
| Different frequency | `V/c6-wio-sx1262-freq` |
| **bus-ownership** | |
| Carrier without a bus import | `V/c6-expansion-base` |
| Bus declared twice | `I/expbase-plus-bus-i2c` |
| Grove port used for LEDs | `I/leddrv-neopixel-plus-bus-i2c` |
| Grove port unused | `V/c6-led-driver-none`, `V/c6-cob-none` |
| W5500 with the SPI bus package | `I/s3plus-w5500-plus-bus-spi` |
| Module with a bus package | `V/c6-can-bus` |
| Module without a bus | `I/can-bus-without-bus` |
| UART add-on | `V/c3-gps`, `V/c3-rs485`, `V/c3-mmwave` |
| Two parts on one pin | `I/c6-expbase-relay-button` |
| **package-configuration** | |
| Part switched off | `V/c6-expansion-base-rtc-off` |
| Value is not a boolean | `I/expbase-toggle-garbage` |
| Unknown variant | `I/leddrv-mode-typo` (also `I/c6-antenna-typo`, `I/cob-mode-typo`) |
| Several packages in one config | `V/c6-expbase-ioexp-relay`; names shared by two files belong to packages that exclude each other |
| Looking up an id | ids and vars in `boards/`, `buses/`, `addons/` compared with `ID-REGISTER.md` by script: none missing |
| Camera resolution | `V/s3sense-camera-override` |
| Remote import | `R/expansion-base-rtc-off`, `R/round-display-touch-off` |
| **package-validation** | |
| Invalid config passes | `evaluate()` in `scripts/validate.py` |
| Missing expectation | `parse_directives()` in `scripts/validate.py` |
| New add-on | `_run_matrix()` reads the directories |
| Package with a toggle | every `*_enabled` var is `"false"` in at least one file in `V/` |
| Relative include breaks remotely | `--remote-ref` step in `validate.yml` |
| Example does not use the commit under test | `grep -q "ref: ${SHA}"` in `validate.yml`; the compile list contains every example, and the examples import every package |
| **support-matrix** | |
| Product without a package | README tables: 23 boards, 22 add-ons, 18 gadgets, as in the catalog count |
| Package missing from the matrix | `matrix_gaps()` in `scripts/validate.py` |
| Compile-only package | README status column |
| Partly tested package | C6 and LED Driver rows; Expansion Base in `docs/BACKLOG.md` |
| Kit covered by Seeed | README rows with scope `seeed` |

Corrected during the review:
- `bus-ownership`: the W5500 declares no `xiao_spi`, and the LED Driver boards own I2C only in the mode `i2c`.
- `support-matrix`: untested parts are named in the README or in the backlog, not always in the README.
