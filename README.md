# PowerEdge Purist

> **Note:** This project is an AI-assisted effort, leveraging advanced automation to ensure technical accuracy and architectural consistency.

A professional-grade automation framework for the programmatic auditing, security hardening, and lifecycle management of Dell PowerEdge (14G-16G) server ecosystems.

---

### **⚠️ Disclaimer**
**This toolkit is provided for educational and administrative purposes only.** Automating security configurations or hardware management carries inherent risks. Always test scripts in a non-production environment before deployment. The authors are not responsible for any system downtime, data loss, or hardware issues resulting from the use of these tools.

---

## Technical Objective
This toolkit provides a standardized methodology for bridging the gap between physical hardware deployment and automated security engineering. It is engineered to operate in high-security, restricted, or air-gapped data centers where standard automation dependencies (e.g., external Python packages) are prohibited.

---

## Core Pillars (The Trilogy)

### 01. [Hardware Auditor](./01-auditor)
**Logic:** Redfish API (DMTF Standard)
- **Inventory Extraction:** Programmatic capture of system metadata, CPU topology, memory maps, and storage controller states.
- **BOM Drift Detection:** Automated comparison of physical inventory against the Bill of Materials (BOM) to identify unauthorized component changes or firmware deviations.

### 02. [Hardening Baseline](./02-hardening-decagon)
**Logic:** RACADM CLI & Redfish Attributes
- **10-Point Defense:** Automated enforcement of critical security controls including Silicon-based Root of Trust (RoT), UEFI Secure Boot, TPM 2.0, and System Lockdown Mode.
- **State Enforcement:** Dual-phase remediation covering real-time iDRAC configurations and staged BIOS modifications.

### 03. [Lifecycle Sync](./03-lifecycle-sync)
**Logic:** Dell TechDirect OAuth 2.0 API
- **Entitlement Synchronization:** Batch verification of Service Tag data from global support databases.
- **Maintenance Planning:** Automated tracking of warranty expiry, ship dates, and service-level tiers to ensure operational continuity.

---

## The "Read-and-Run" Methodology
To ensure technical integrity and ease of deployment, every module in this toolkit follows a structured, four-stage lifecycle:

1.  **/designs/**: Redfish resource mapping, schema definitions, and implementation pseudocode.
2.  **/tutorials/**: Step-by-step procedures for manual data verification using standard CLI tools (`curl`, `racadm`).
3.  **/exercises/**: Granular coding tasks designed to validate specific logic components (e.g., auth encoding, JSON parsing).
4.  **/root_folder/**: The final production-ready script, implemented using only the **Python Standard Library**.

---

## Foundational Resources
Access formal documentation for deep technical context:
- **[Fundamentals](./fundamentals.md)**: Objective knowledge on OOB management, CEM, and Hardware RoT.
- **[Architecture](./ARCHITECTURE.md)**: Technical design principles, security isolation, and data flow specifications.
- **[Operational Standards](./OPERATIONAL_STANDARDS.md)**: Standardized procedures for unboxing, maintenance, and decommissioning.
- **[Security Baseline](./SECURITY_BASELINE.md)**: Formal definition of the 10-point technical security standard.

---

## Environment Constraints
- **Zero-Dependency Mandate:** All Python tools are restricted to the Standard Library (`urllib`, `base64`, `json`, `csv`) to ensure air-gap compatibility.
- **Agentless First:** Direct interaction with iDRAC ensures management persistence independent of the host operating system state.
- **Win32 Optimized:** Automation scripts are optimized for execution from Windows-based management workstations or jump-boxes.
