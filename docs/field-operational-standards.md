# Reference: Regional Data Center Operational Standards

This document outlines the field operational standards for infrastructure management in Regional data centers, drawing upon established industry best practices.

## 1. Unboxing & Supply Chain Integrity
- **BOM Verification:** Every physical shipment MUST be matched against the Bill of Materials (BOM) before rack-mounting.
- **Physical Inspection:** Check for tamper-evident seals on the chassis and internal components.
- **Hardware Root of Trust:** Establish the identity of the system via the unique Service Tag and iDRAC MAC address at the initial power-on stage.

## 2. Racking & Deployment
- **Cabling Standards:** Use labeled, high-quality twinax or fiber cables. Avoid excessive slack to maintain airflow.
- **Airflow Management:** Ensure all unused bays are populated with drive blanks to maintain proper system cooling (critical in high-density regional data center facilities).
- **Diagnostics:** Run Embedded System Diagnostics (ePSA) immediately after installation to verify component integrity after shipping.

## 3. Configuration Baselines
- **BIOS/Firmware Alignment:** All nodes in a cluster (e.g., PowerEdge MX7000) MUST run the same BIOS and firmware versions to prevent operational drift.
- **Dedicated Management:** Management traffic MUST be isolated on the iDRAC dedicated NIC. Production LOMs should never carry management traffic.
- **NTP Sync:** Synchronize all iDRACs to a central internal time source to ensure Lifecycle Log accuracy.

## 4. Lifecycle & Warranty
- **Asset Entitlement:** Batch verify Service Tags against the TechDirect API to ensure active ProSupport Plus coverage.
- **Secure Decommissioning:** Perform a `Cryptographic Erase` or `System Erase` on all retired assets to ensure data is irretrievable before hardware leaves the secure cage.
