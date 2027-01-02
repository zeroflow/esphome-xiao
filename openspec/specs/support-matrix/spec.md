# support-matrix Specification

## Purpose

The support matrix in the README tells users which XIAO products are covered and how well each package has been tested.

## Requirements

### Requirement: Product coverage
The README SHALL list every product of the Seeed XIAO catalog with its scope, including products that are planned, covered elsewhere or not possible, and the reason where it is not obvious.

#### Scenario: Product without a package
- **WHEN** a user looks up a product that has no package
- **THEN** the matrix shows whether it is planned, covered by Seeed's own config, passive or not possible

### Requirement: Every package is listed
Every board, bus and add-on package SHALL appear in the README matrix. The validation MUST fail if one is missing.

#### Scenario: Package missing from the matrix
- **WHEN** a package file exists and the README does not mention its path
- **THEN** the validation fails and names the package

### Requirement: Honest test status
A package SHALL be marked as hardware-tested only after a test on real hardware, together with the board used. Parts and modes that were not tested MUST be named in the matrix or in the backlog that the README links to. All other packages are marked as compiling.

#### Scenario: Compile-only package
- **WHEN** a new package compiles in CI and has not run on hardware
- **THEN** its status is "compiles"

#### Scenario: Partly tested package
- **WHEN** only one mode of a package was tested on hardware
- **THEN** the matrix or the linked backlog shows which modes are still untested

### Requirement: Kits with a Seeed config
Finished products that have a config in Seeed's `xiao-esphome-projects` SHALL be linked from the matrix and SHALL NOT get a package here.

#### Scenario: Kit covered by Seeed
- **WHEN** a user looks up such a kit
- **THEN** the matrix links to Seeed's config
