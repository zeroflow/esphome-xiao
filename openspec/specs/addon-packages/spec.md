# addon-packages Specification

## Purpose

Add-on packages describe one carrier or module each, so that a consumer can combine it with any board it physically fits without knowing GPIO numbers.

## Requirements

### Requirement: Board-independent pins
An add-on package SHALL refer to XIAO pins only through the substitutions that board packages export.

#### Scenario: Board changed
- **WHEN** a consumer replaces the board package and keeps an add-on that supports both boards
- **THEN** the config validates without changes to the add-on's import or vars

### Requirement: Board support
An add-on SHALL work on every supported board unless its header and the README name a restriction. On a board without the required pins, validation MUST fail.

#### Scenario: Unsupported board
- **WHEN** the ePaper EE0x or W5500 package is combined with a board other than the S3 Plus
- **THEN** validation fails with an unresolved pin substitution

### Requirement: Add-on scope
An add-on package SHALL configure only hardware that is physically on that add-on. Display content, light effects, message handling and other application logic belong to the consumer.

#### Scenario: Display without content
- **WHEN** the Expansion Base or Round Display package is imported
- **THEN** the display is configured and the package draws nothing on it

### Requirement: Documented header
Every add-on package SHALL start with a comment that states what it configures, the bus it needs or owns, its exported ids, vars, supported boards, the pins it uses and an import example.

#### Scenario: Reading a package
- **WHEN** a user opens an add-on file
- **THEN** the header gives all the information needed to import it, without reading the YAML below

### Requirement: Regional radio defaults
The Wio-SX1262 packages SHALL default to 868.1 MHz and 14 dBm, and SHALL let the consumer change the frequency with the var `sx1262_frequency`.

#### Scenario: Different frequency
- **WHEN** a consumer sets `sx1262_frequency`
- **THEN** the validated radio configuration uses that frequency
