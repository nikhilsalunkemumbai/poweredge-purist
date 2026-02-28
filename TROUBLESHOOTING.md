# Troubleshooting Guide: PowerEdge Purist

This guide covers common issues encountered while running the Trilogy tools in enterprise data centers.

## 1. Network & Connectivity Issues
### `URLError: <urlopen error [WinError 10061] No connection could be made...>`
- **Symptom:** The Redfish Auditor fails to connect to the iDRAC IP.
- **Root Cause:** The iDRAC Web Server is likely disabled or the firewall is blocking Port 443.
- **Resolution:**
  - Verify reachability: `ping <iDRAC_IP>`.
  - Check Port 443 via Telnet/PowerShell: `Test-NetConnection <iDRAC_IP> -Port 443`.
  - Enable Web Server via SSH: `racadm set iDRAC.Webserver.Enable 1`.

## 2. Authentication & Authorization
### `HTTP Error 401: Unauthorized`
- **Symptom:** Scripts fail despite "correct" credentials.
- **Root Cause:**
  - **Force Change Password (FCP):** New 14G-16G servers require a password change on first login.
  - **Account Lockout:** Multiple failed attempts locked the account.
- **Resolution:**
  - Log in to the iDRAC GUI once to clear the FCP prompt.
  - Reset iDRAC (Soft): `racadm racreset`.
  - Use the physical Service Tag password if `calvin` fails.

## 3. Configuration & Enforcement (Hardening Decagon)
### `RAC947: Invalid object value specified`
- **Symptom:** `racadm set` command fails.
- **Root Cause:** The value provided is not supported by the current firmware version or platform SKU.
- **Resolution:**
  - Check supported values: `racadm help <Attribute_Name>`.
  - Update iDRAC firmware to the latest version.

### BIOS Settings show "Pending" but don't apply.
- **Root Cause:** Staged changes require a Configuration Job and a Reboot.
- **Resolution:**
  - Create Job: `racadm jobqueue create BIOS.Setup.1-1 -r graceful`.
  - Monitor Job: `racadm jobqueue view`.

## 4. Redfish API Specifics
### `ResourceNotFound` / `HTTP 404`
- **Symptom:** `get_resource("Systems/System.Embedded.1")` returns 404.
- **Root Cause:** The Redfish service may be out of sync with the underlying CEM framework.
- **Resolution:**
  - Restart the iDRAC (Soft): `racadm racreset`.
  - Wait 5 minutes for the hardware inventory to stabilize.

## 5. Regional Data Center Field Nuances
### Ambient Temperature Warnings
- **Symptom:** "The Auditor" reports critical thermal alerts.
- **Resolution:** Verify if drive blanks are missing in the front bays. In high-density regional data center facilities, missing blanks disrupt the specialized airflow needed for PowerEdge servers.
