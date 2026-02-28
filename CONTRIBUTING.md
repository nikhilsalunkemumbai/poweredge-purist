# Contributing to PowerEdge Purist

We welcome technical contributions that align with our "Restricted Environment" mandate.

## Contribution Principles
1.  **Standard Library Only:** All Python code MUST run using only the Python standard library. No `pip install` dependencies.
2.  **Clinical Tone:** Documentation must be formal, technical, and objective.
3.  **Four-Stage Lifecycle:** New modules must include `designs`, `tutorials`, `exercises`, and a `working_script`.

## Process
1.  **Fork** the repository.
2.  **Create a branch** for your feature (`feat/new-sensor-audit`).
3.  **Validate** your script against the `templates/audit-report-template.csv`.
4.  **Submit a Pull Request** with a detailed technical summary.

## Reporting Issues
Please use the GitHub Issue tracker to report bugs. Include:
- iDRAC Firmware Version.
- Specific Redfish URI or RACADM attribute causing the failure.
- Observed vs. Expected output.
