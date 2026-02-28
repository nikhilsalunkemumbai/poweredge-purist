# Setup Guide: PowerEdge Purist

## 1. Management Station (The Control Node)
Our tools are designed to run from a Windows (win32) or Linux jump-box with direct network access to the iDRAC management subnet.

### Requirements:
- **Python:** 3.9 or higher. (Minimal installation required).
- **Dell iDRACTools:**
  - Mandatory for "Hardening Decagon".
  - Download "iDRAC Tools for Windows" from Dell Support.
  - Add `C:\Program Files\Dell\SysMgt\idrac` to your system PATH.
- **Connectivity:**
  - 1GbE/10GbE network interface.
  - HTTPS (Port 443) and SSH (Port 22) must be open to the target iDRAC IPs.

## 2. iDRAC Configuration
Before running automation, ensure the iDRAC is reachable and configured for API access.

### Manual Bootstrap:
1. **IP Assignment:** Set a static IP via the front LCD panel if DHCP is unavailable.
2. **Web Server:** Ensure the web server is enabled (`racadm get iDRAC.Webserver.Enable`).
3. **Redfish:** Ensure Redfish is enabled (`racadm get iDRAC.Redfish.Enable`).
4. **Login:** Use the unique default password (found on the physical Service Tag) or `calvin` (if legacy mode is active).

## 3. Toolchain Verification
Verify your environment by running these test commands:

```bash
# Verify RACADM
racadm getsysinfo

# Verify Redfish Connectivity (Python)
python -c "import urllib.request; print('Python Standard Lib Ready')"

# Verify SSL Context (For self-signed certs)
python -c "import ssl; print(ssl._create_unverified_context())"
```

## 4. API Credentials (Lifecycle Sync)
To use Project 3, you must have an active **TechDirect** account.
1. Log in to [Dell TechDirect](https://techdirect.dell.com).
2. Register an application under the "APIs" section.
3. Secure your **Client ID** and **Client Secret**.
