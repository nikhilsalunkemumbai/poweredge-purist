# Exercises: Baseline Enforcement Logic

## Objective
Develop logic for auditing compliance and staging remediation commands.

## Task 1: Compliance Auditor
Write a function `audit_attributes(current_config, target_config)` that returns a dictionary of non-compliant items.
- **Example Input:**
  - `current`: `{"SecureBoot": "Disabled"}`
  - `target`: `{"SecureBoot": "Enabled"}`
- **Expected Output:** `{"SecureBoot": "Enabled"}`

## Task 2: Command Generator
Implement a function that generates a sequence of `racadm set` commands for every item found in Task 1.

## Task 3: Job Queue Logic
Write a conditional statement that determines if a `BIOS.Setup` job needs to be created based on the modified attributes list.

## Validation Criteria
- Auditor identifies "Disabled" as a failure for "SecureBoot".
- Command generator correctly prefixes `racadm set`.
- Job queue logic triggers only when `BIOS.*` attributes are changed.
