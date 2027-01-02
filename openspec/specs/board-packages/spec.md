# board-packages Specification

## Purpose

Board packages describe one Seeed Studio XIAO board each, so that a device config picks its board with a single import and every add-on finds its pins under the same names.

## Requirements

### Requirement: Board package scope
A board package SHALL configure the MCU and the hardware on that board only. It MUST NOT set the device name, `logger`, `api`, `ota` or `wifi`, which belong to the consumer.

#### Scenario: Minimal device
- **WHEN** a consumer config sets a device name and imports one board package
- **THEN** the config validates with the matching board and the esp-idf framework
- **AND** the package adds no logger, API, OTA or Wi-Fi configuration

### Requirement: Minimum ESPHome version
Every board package SHALL require ESPHome 2026.10.0 or newer.

#### Scenario: ESPHome too old
- **WHEN** a config with a board package is validated with an ESPHome version older than 2026.10.0
- **THEN** ESPHome rejects the config

### Requirement: Header pin substitutions
Every board package SHALL export `xiao_d0` to `xiao_d10` for its header pins, and one `xiao_aN` for each ADC pin labeled on the board. The values SHALL be names or GPIO numbers that the supported ESPHome versions accept.

#### Scenario: Same add-on on different boards
- **WHEN** an add-on that uses only `xiao_d0` to `xiao_d10` is combined with any board package
- **THEN** its pins resolve to the GPIOs wired to those header pins on that board

### Requirement: Additional S3 pins
The S3 Plus package SHALL also export its back pads as `xiao_d11` to `xiao_d19`. The S3, S3 Plus and S3 Sense packages SHALL export the B2B connector pins as `xiao_b2b_38` to `xiao_b2b_42`.

#### Scenario: Back pads on the S3 Plus
- **WHEN** a config on the S3 Plus uses `${xiao_d11}`
- **THEN** it resolves to GPIO38

#### Scenario: Pin not present on the board
- **WHEN** a config on the C6 uses `${xiao_d11}` or `${xiao_b2b_38}`
- **THEN** validation fails with an error that names the unresolved substitution

### Requirement: Defined C6 antenna state
The C6 package SHALL always power the RF switch and drive the antenna selection according to the var `antenna`: `internal` (default), `external` or `switchable`. Only `switchable` SHALL expose an entity.

#### Scenario: Default antenna
- **WHEN** the C6 package is imported without vars
- **THEN** the RF switch is powered and the ceramic antenna is selected at boot
- **AND** no antenna entity is exposed

#### Scenario: Switchable antenna
- **WHEN** `antenna` is `switchable`
- **THEN** a switch "External Antenna" is exposed that restores its last state and defaults to off

### Requirement: S3 Sense parts
The S3 Sense package SHALL provide everything the S3 package provides, plus the camera and the microphone. Each SHALL be on by default and removable with `s3sense_camera_enabled` and `s3sense_mic_enabled`.

#### Scenario: Camera off
- **WHEN** `s3sense_camera_enabled` is `"false"`
- **THEN** the validated config contains no camera and no camera control bus
- **AND** the microphone is still configured

#### Scenario: B2B add-on with the camera on
- **WHEN** an add-on on the B2B connector is combined with the S3 Sense defaults
- **THEN** validation fails because a pin is used in multiple places
