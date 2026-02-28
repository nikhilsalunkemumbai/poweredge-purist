# 02-Hardening: PowerEdge Purist 10-Point Baseline

Automated auditing and remediation guidance for critical hardware security controls for PowerEdge 14G-16G systems using the Redfish API.

## Control Matrix

| # | Control Point | Technical Objective | Implementation Attribute |
|---|---------------|---------------------|--------------------------|
| 1 | Hardware RoT | Verify silicon-based platform integrity. | `system.bios.HardwareRootOfTrust` |
| 2 | UEFI Secure Boot | Enforce signature verification for boot loaders. | `BIOS.SystemSecurity.SecureBoot` |
| 3 | TPM 2.0 | Activate hardware-backed trust modules. | `BIOS.SystemSecurity.TpmSecurity` |
| 4 | System Lockdown | Prevent configuration drift and updates. | `iDRAC.Attributes.SystemLockdownMode` |
| 5 | Password Policy | Enforce complexity for administrative accounts. | `iDRAC.PasswordScore.MinimumScore` |
| 6 | USB Port Control | Mitigate physical out-of-band attack vectors. | `BIOS.IntegratedDevices.UserAccessibleUsbPorts` |
| 7 | Dedicated NIC | Ensure management plane isolation. | `iDRAC.Nic.Selection` |
| 8 | SNMP Lockdown | Disable insecure legacy protocols (v1/v2). | `iDRAC.SNMP.AgentEnable` |
| 9 | TLS Enforcement | Enforce TLS 1.2+ for management interfaces. | `iDRAC.Webserver.TLSProtocol` |
| 10| Cryptographic Erase | Sanitize storage media via secure erase. | `storage cryptographicerase` |

## Technical Workflow

### 1. Audit Phase
Verify the current state of system attributes to identify non-compliance.
```bash
racadm get BIOS.SystemSecurity.SecureBoot
```

### 2. Guidance Phase
The toolkit identifies non-compliant settings and generates the exact `racadm` commands required for remediation. These commands must be reviewed by an administrator prior to execution.

### 3. Manual Remediation
Review and manually execute the suggested commands. Real-time attributes take effect immediately; staged attributes (BIOS.*) require a configuration job and a system reboot.
```bash
racadm set BIOS.SystemSecurity.SecureBoot Enabled
```

### 4. Commitment Phase (For Staged Changes)
If BIOS settings were modified, a configuration job must be created to apply the settings upon the next reboot.
```bash
racadm jobqueue create BIOS.Setup.1-1 -r graceful
```
