# bus-ownership Specification

## Purpose

Bus ownership defines which package declares each I2C, SPI or UART bus, so that physically valid combinations never declare a bus twice or leave it out unnoticed.

## Requirements

### Requirement: Carriers own hard-wired buses
A carrier package SHALL declare the I2C or SPI bus that is hard-wired on its board and that other devices can share, under the id `xiao_i2c` or `xiao_spi`.

#### Scenario: Carrier without a bus import
- **WHEN** a config imports a board and the Expansion Base, and no bus package
- **THEN** the config validates and contains `xiao_i2c` on D4 and D5

#### Scenario: Bus declared twice
- **WHEN** a config imports the Expansion Base and `buses/i2c.yaml`
- **THEN** validation fails because the id is redefined

### Requirement: Selectable Grove port
A carrier whose Grove port can be used in different ways SHALL own `xiao_i2c` only in the mode `i2c`. In the mode `none` the port's pins SHALL stay free.

#### Scenario: Grove port used for LEDs
- **WHEN** `leddrv_grove_mode` is `neopixel` and the config also imports `buses/i2c.yaml`
- **THEN** validation fails because a pin is used in multiple places

#### Scenario: Grove port unused
- **WHEN** `leddrv_grove_mode` or `cobdrv_grove_mode` is `none`
- **THEN** the package declares no I2C bus

### Requirement: Ethernet adapter without a shared bus
The W5500 package SHALL connect its chip without declaring `xiao_spi`, and MUST NOT be combined with `buses/spi.yaml`.

#### Scenario: W5500 with the SPI bus package
- **WHEN** a config imports the W5500 package and `buses/spi.yaml`
- **THEN** validation fails because both use the same SPI interface

### Requirement: Modules use buses
A stackable module SHALL refer to `xiao_i2c` or `xiao_spi` and MUST NOT declare them. Without a carrier that owns the bus, the consumer imports the bus package once.

#### Scenario: Module with a bus package
- **WHEN** a config imports a board, `buses/spi.yaml` and the CAN Bus package
- **THEN** the config validates

#### Scenario: Module without a bus
- **WHEN** a config imports a board and the CAN Bus package, and no bus
- **THEN** validation fails with an error that names the missing bus component

### Requirement: Devices own their UART
An add-on with a UART device SHALL declare its own UART under its own prefix. `buses/uart.yaml` SHALL serve only a free UART port on D6 and D7.

#### Scenario: UART add-on
- **WHEN** a config imports the GPS, RS485 or mmWave package
- **THEN** the config validates without `buses/uart.yaml`

### Requirement: Pin conflicts rely on ESPHome
Packages SHALL leave the detection of pin conflicts to ESPHome. A package guard SHALL be added only for a combination that can be built physically and is still wrong.

#### Scenario: Two parts on one pin
- **WHEN** a config combines the Relay with the Expansion Base while its button is on
- **THEN** ESPHome rejects the config because the pin is used in multiple places
