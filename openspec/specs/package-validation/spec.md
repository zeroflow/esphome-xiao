# package-validation Specification

## Purpose

Package validation defines the automated checks that show a package works in the combinations the library promises, before a change is merged.

## Requirements

### Requirement: Test configs
The validation SHALL run ESPHome's config check on every test config, and SHALL compare the result with the expectation declared in that file: valid or invalid, expected errors, and text that must be present or absent.

#### Scenario: Invalid config passes
- **WHEN** a test config is declared invalid and ESPHome accepts it
- **THEN** the validation reports a failure and exits with a non-zero status

#### Scenario: Missing expectation
- **WHEN** a test config declares no expectation
- **THEN** the validation reports that file as failed

### Requirement: Board and add-on matrix
The validation SHALL be able to check every pair of board and add-on. Supported pairs MUST validate, and unsupported pairs MUST fail with their expected error.

#### Scenario: New add-on
- **WHEN** an add-on package is added and the matrix is run
- **THEN** it is checked on every board without listing the pairs by hand

### Requirement: Variant coverage
Every package SHALL have a test config with its defaults. Every toggle switched off and every variant value SHALL be covered by a test config.

#### Scenario: Package with a toggle
- **WHEN** a package offers a toggle
- **THEN** at least one test config sets it to `"false"` and checks that the part is absent

### Requirement: Remote import check
CI SHALL validate packages imported from the repository at the commit under test.

#### Scenario: Relative include breaks remotely
- **WHEN** a part file cannot be found in a remote import
- **THEN** CI fails, even if the local test configs pass

### Requirement: Compile check
CI SHALL compile example device configs against the commit under test, so that every package is compiled in at least one example.

#### Scenario: Example does not use the commit under test
- **WHEN** an example's import cannot be set to the commit under test
- **THEN** the compile job fails instead of testing a released version
