# Operational Standards: PowerEdge Purist

This document defines the technical procedures for managing the lifecycle of PowerEdge systems, from initial unboxing to secure retirement.

## 1. Initial Deployment & Provisioning

### Hardware Verification
- **Inventory Audit:** A complete hardware inventory MUST be extracted via Redfish and matched against the procurement Bill of Materials (BOM) prior to OS installation.
- **Root of Trust Verification:** Authenticity of the system MUST be confirmed by verifying the iDRAC MAC address and Service Tag (SKU) identifiers.
- **Physical Diagnostics:** Running the Embedded System Diagnostics (ePSA) is mandatory to verify component integrity after physical transit.

### Configuration Baseline
- **Firmware Synchronization:** All servers within a cluster MUST be updated to identical firmware and BIOS versions to ensure consistent behavior.
- **NTP Synchronization:** All management controllers MUST be synchronized to a reliable internal time source to ensure the accuracy of the Lifecycle Log (LCL) and System Event Log (SEL).

## 2. Maintenance & Compliance

### Drift Detection
- Periodic audits MUST be conducted to identify hardware changes (e.g., unauthorized memory removal, disk replacement).
- Any detected mismatch between the current state and the "Golden Image" (BOM) must be investigated as a potential security or operational risk.

### Security Hardening
- Every system MUST undergo the 10-point "Hardening Baseline" before moving into production.
- System Lockdown Mode should be used as the final step to prevent unauthorized configuration drift during the active operational period.

## 3. Decommissioning & Retirement

### Data Sanitization
Prior to hardware removal from the secure facility, all persistent storage MUST be sanitized using industry-standard methods:
- **Cryptographic Erase:** Applied to Self-Encrypting Drives (SED) and NVMe storage.
- **System Erase:** Executed via the Lifecycle Controller to clear BIOS settings, iDRAC configurations, logs, and embedded applications.

### Asset Recovery
- Verification of "Retire" status in the asset management database.
- Export of the final Lifecycle Log for compliance records.
