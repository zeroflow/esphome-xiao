# package-configuration Specification

## Purpose

Package configuration defines how consumers switch parts off, pick variants, override settings and pin versions, in the same way for every package.

## Requirements

### Requirement: Optional parts
A package with optional parts SHALL offer a var `<prefix>_<part>_enabled` for each, with the default `"true"`. Setting it to `"false"` SHALL remove that part from the config.

#### Scenario: Part switched off
- **WHEN** the Expansion Base is imported with `expbase_rtc_enabled: "false"`
- **THEN** the validated config contains no RTC
- **AND** the other parts are unchanged

#### Scenario: Value is not a boolean
- **WHEN** a toggle is set to `"maybe"`
- **THEN** validation fails

### Requirement: Variants
A package with mutually exclusive variants SHALL select them through one var. An unknown value MUST fail validation with an error that names the var and its allowed values.

#### Scenario: Unknown variant
- **WHEN** `leddrv_grove_mode` is set to `i2C`
- **THEN** validation fails with an error that contains `leddrv_grove_mode` and the values `i2c`, `neopixel` and `none`

### Requirement: Unique names
Ids and substitutions SHALL carry the prefix of their package, so that packages that fit together physically never clash. Buses and pins use `xiao_`. A board var may be unprefixed if no other package uses the name.

#### Scenario: Several packages in one config
- **WHEN** a carrier and modules that use different pins are combined
- **THEN** the config validates without duplicate ids or overwritten substitutions

### Requirement: Registered names
Every id and substitution that a package declares SHALL be listed in `ID-REGISTER.md` with the file that owns it.

#### Scenario: Looking up an id
- **WHEN** a consumer wants to extend a component of a package
- **THEN** its id, kind and owning file are in the register

### Requirement: Overrides
Consumers SHALL be able to change the settings of a component with an id through `!extend <id>`. Where a component is a single block instead of a list, consumers override its keys directly.

#### Scenario: Camera resolution
- **WHEN** a consumer sets `esp32_camera: resolution:` next to the S3 Sense package
- **THEN** the validated config uses the consumer's resolution and keeps the camera pins of the package

### Requirement: Version pinning
Releases SHALL be tagged `vX.Y.Z`, and a package imported from the repository at a tag or commit SHALL load its parts from that same version.

#### Scenario: Remote import
- **WHEN** a consumer imports a package with `url:` and `ref:`, including one that is made of several part files
- **THEN** the config validates without local copies of the package files
