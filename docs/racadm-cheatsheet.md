# Reference: RACADM CLI Cheatsheet

A collection of high-frequency `racadm` commands for hardware auditing and security enforcement.

## 1. System Information & Logs
- **Get System Summary:** `racadm getsysinfo`
- **View Lifecycle Log:** `racadm lclog view`
- **View System Event Log (SEL):** `racadm getsel`
- **Export Inventory to XML:** `racadm get -f inventory.xml -t xml`

## 2. Power Management
- **Power On:** `racadm serveraction powerup`
- **Graceful Shutdown:** `racadm serveraction graceshutdown`
- **Hard Reset:** `racadm serveraction hardreset`
- **iDRAC Reset (Soft):** `racadm racreset`

## 3. Security & Hardening
- **Enable System Lockdown:** `racadm set iDRAC.Attributes.SystemLockdownMode Enabled`
- **Disable System Lockdown:** `racadm set iDRAC.Attributes.SystemLockdownMode Disabled`
- **Set Local User Password:** `racadm set iDRAC.Users.2.Password <new_password>`
- **Enable Secure Boot:** `racadm set BIOS.SystemSecurity.SecureBoot Enabled`
- **Verify TPM Status:** `racadm get BIOS.SystemSecurity.TpmStatus`

## 4. Network Configuration
- **Set Static IP:** `racadm setniccfg -s <ip> <subnet> <gateway>`
- **Select Dedicated NIC:** `racadm set iDRAC.Nic.Selection Dedicated`
- **View Network Stats:** `racadm nicstatistics`

## 5. Storage / RAID
- **List Controllers:** `racadm storage get controllers`
- **View Virtual Disks:** `racadm storage get vdisks`
- **Secure Erase Drive:** `racadm storage cryptographicerase:<PD_FQDD>`

## 6. Job Management
- **View Job Queue:** `racadm jobqueue view`
- **Clear Job Queue:** `racadm jobqueue delete -i JID_CLEARALL`
- **Create BIOS Config Job:** `racadm jobqueue create BIOS.Setup.1-1 -r graceful`
