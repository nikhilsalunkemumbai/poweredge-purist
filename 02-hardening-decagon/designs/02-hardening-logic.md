# Design: Hardening Baseline Implementation

## 1. Technical Objective
Automated auditing and remediation guidance for 10 security control points on PowerEdge 14G-16G platforms using the Redfish API.

## 2. Control Specification Matrix

| # | Control Point | Implementation Attribute |
|---|---------------|-------------------------|
| 1 | Hardware RoT | Target: Verified |
| 2 | Secure Boot | Target: Enabled |
| 3 | TPM 2.0 | Target: On |
| 4 | Lockdown Mode | Target: Enabled |
| 5 | Password Policy | Target: 3 |
| 6 | USB Control | Target: OnlyBackPortsOn |
| 7 | NIC Selection | Target: Dedicated |
| 8 | SNMP Lockdown | Target: Disabled |
| 9 | TLS Protocol | Target: 2 |
| 10| Crypto Erase | Target: Implemented (Conceptual) |

## 3. Guidance Logic
```python
# [AUDIT]
# Query current state of each attribute in Matrix via Redfish.
# Generate compliance report (MATCH/MISMATCH).

# [VALIDATE & SUGGEST]
# If compliance check fails:
#    If SystemLockdownMode == Enabled: 
#        RAISE WARNING (Manual Remediation blocked by Lockdown)
#    Generate 'racadm set' command for non-compliant attribute.
#    Include necessary connection parameters (-r, -u, -p).
#    Identify if staged (BIOS.*) or real-time (iDRAC.*).

# [COMMIT GUIDANCE]
# If staged changes present in suggestions:
#    Generate Job Command: 'racadm jobqueue create BIOS.Setup.1-1 -r graceful'
```

## 4. Operational Requirements
- Remediation guidance MUST prioritize manual review and execution by an authorized administrator.
- Guidance should distinguish between Real-time (immediate) and Staged (requires reboot) modifications.
- Enabling System Lockdown should be suggested as the final operation in the remediation sequence.
