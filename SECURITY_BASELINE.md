# Security Baseline: The 10-Point Technical Standard

This document formalizes the 10 critical security controls enforced by the toolkit to protect the foundational layer of Dell PowerEdge infrastructure.

## Control Point Definitions

| # | Control | Technical Objective | Enforcement Mechanism |
|---|---------|---------------------|----------------------|
| 1 | **Silicon-Based RoT** | Ensure immutable integrity of the boot sequence. | Redfish (Oem.Dell.Attributes) |
| 2 | **UEFI Secure Boot** | Execute only cryptographically signed OS loaders. | BIOS Attribute |
| 3 | **TPM 2.0 Activation** | Enable hardware-backed cryptographic operations. | BIOS Attribute |
| 4 | **System Lockdown** | Prevent all configuration changes and updates. | iDRAC Attribute |
| 5 | **Password Scoring** | Enforce high-entropy administrative credentials. | iDRAC Attribute |
| 6 | **USB Port Control** | Mitigate local OOT physical attack vectors. | BIOS Integrated Devices |
| 7 | **NIC Isolation** | Physically separate management and data planes. | iDRAC Network Selection |
| 8 | **SNMP Agent Lockdown** | Disable insecure legacy monitoring protocols. | iDRAC Attribute |
| 9 | **TLS Protocol Mandate** | Enforce TLS 1.2/1.3 for all management traffic. | iDRAC Web Server Settings |
| 10| **Cryptographic Erase** | Sanitize storage media at end-of-life. | PERC/Storage Action |

## Implementation Hierarchy

### Layer 1: Physical & Identity
Controls 1, 6, and 7 establish the identity of the physical asset and isolate its management interface. These are the prerequisites for higher-level security.

### Layer 2: Boot & Cryptography
Controls 2, 3, and 10 secure the state of the machine from power-on through data sanitization. These rely on hardware-backed trust modules (TPM, Silicon RoT).

### Layer 3: Configuration Integrity
Controls 4, 5, 8, and 9 protect the iDRAC management subsystem itself, ensuring that only authorized administrators can modify the system state.

## Compliance Metrics
- **Compliant:** All 10 points are set to the defined target state.
- **Partially Compliant:** Points 1-7 are met (High-priority baseline).
- **Non-Compliant:** Any of points 1-3 (Root of Trust) are failed.
