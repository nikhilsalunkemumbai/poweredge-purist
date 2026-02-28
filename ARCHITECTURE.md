# Toolkit Architecture

## 1. Technical Design Principles

### Portability and Self-Sufficiency
The toolkit is designed for execution in restricted environments (e.g., high-security cages or air-gapped labs). 
- **Standard Library Mandate:** All automated procedures are implemented using core Python/PowerShell modules. This eliminates the need for external package managers (Pip, NuGet) which are typically prohibited in secure zones.
- **Zero-Dependency Footprint:** Minimizes the attack surface and deployment complexity by ensuring scripts run on "vanilla" management workstations.

### Security Isolation
The architecture strictly follows the OOB (Out-of-Band) paradigm to ensure management traffic does not overlap with production data.
- **Dedicated NIC Selection:** Scripts explicitly enforce the use of the dedicated iDRAC network interface.
- **Encrypted Channels:** All API interactions (Redfish) and CLI operations (RACADM) are conducted over HTTPS (TLS 1.2+) or SSH (v2).

## 2. Management Interfaces

### Primary: Redfish API
Utilized for high-volume data extraction and real-time monitoring. Redfish is the preferred interface for:
- Full system inventory snapshots.
- Telemetry streaming.
- Health status roll-ups.

### Secondary: RACADM CLI
Utilized for specialized configuration tasks and legacy environment compatibility. RACADM is the preferred interface for:
- Staged BIOS attribute enforcement.
- Local configuration management (from the host OS).
- Managing specialized components like the BIOS Setup Jumper or System Erase.

## 3. Data Flow and Reporting
1. **Extraction:** Scripts query specific Redfish endpoints or execute RACADM subcommands.
2. **Flattening:** Multi-level JSON responses are parsed and flattened into consistent internal data structures.
3. **Validation:** Extracted data is compared against a defined `compliance_baseline`.
4. **Output:** Results are generated in structured formats (CSV, XML) optimized for import into enterprise asset management systems or Excel for field verification.
