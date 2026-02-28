# Tutorial: Manual Baseline Enforcement via RACADM

## 1. Compliance Audit
Check current attribute states before applying the baseline.

```bash
# Verify Secure Boot
racadm get BIOS.SystemSecurity.SecureBoot

# Verify Lockdown Mode
racadm get iDRAC.Attributes.SystemLockdownMode
```

## 2. Enforcement Sequence

### Step 1: Real-Time Network Settings
Apply management isolation controls (no reboot required).
```bash
racadm set iDRAC.Nic.Selection Dedicated
racadm set iDRAC.SNMP.AgentEnable Disabled
```

### Step 2: Staged BIOS Changes
Queue security configurations.
```bash
racadm set BIOS.SystemSecurity.SecureBoot Enabled
racadm set BIOS.SystemSecurity.TpmSecurity On
```

### Step 3: Commitment and Application
Create a configuration job to apply staged changes.
```bash
racadm jobqueue create BIOS.Setup.1-1 -r graceful
```

## 3. Verification
Monitor the job queue and Lifecycle Log for completion codes.
```bash
# Check Job Status
racadm jobqueue view

# Confirm Success in LC Log
racadm lclog view -c Config
```
Look for Message ID `SYS053`.
