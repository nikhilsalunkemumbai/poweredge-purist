"""
Project 2: Hardening Baseline - Working Script
Automated Audit and Guidance for the 10-Point PowerEdge Defense baseline.
Utilizes Redfish API for discovery and suggests RACADM commands for manual remediation.
"""

import json
import ssl
import urllib.request
import base64
import subprocess

class HardeningEnforcer:
    def __init__(self, idrac_ip, username, password):
        self.ip = idrac_ip
        self.user = username
        self.pwd = password
        self.base_url = f"https://{idrac_ip}/redfish/v1"
        self.auth_header = self._create_auth_header(username, password)
        self.context = ssl._create_unverified_context()

    def _create_auth_header(self, username, password):
        auth_str = f"{username}:{password}"
        encoded_auth = base64.b64encode(auth_str.encode('ascii')).decode('ascii')
        return {"Authorization": f"Basic {encoded_auth}", "Content-Type": "application/json"}

    def run_racadm(self, command):
        """Executes a racadm command via subprocess."""
        try:
            full_cmd = f"racadm -r {self.ip} -u {self.user} -p {self.pwd} {command}"
            result = subprocess.run(full_cmd, shell=True, capture_output=True, text=True)
            return result.stdout.strip()
        except Exception as e:
            return f"Error: {str(e)}"

    def get_redfish_attr(self, endpoint):
        """Retrieves a Redfish resource and returns it as a dictionary."""
        req = urllib.request.Request(f"{self.base_url}/{endpoint}", headers=self.auth_header)
        try:
            with urllib.request.urlopen(req, context=self.context) as res:
                return json.loads(res.read())
        except:
            return {}

    def audit_baseline(self):
        """Audits the current state against the 10-point security baseline."""
        print(f"[*] Auditing Hardening Baseline on {self.ip}...")
        
        bios = self.get_redfish_attr("Systems/System.Embedded.1/Bios")
        idrac_attrs = self.get_redfish_attr("Managers/iDRAC.Embedded.1/Attributes")
        
        results = {
            "01. Root of Trust": "Verified" if "HardwareRootOfTrust" in str(bios) else "Not Verified",
            "02. UEFI Secure Boot": bios.get("Attributes", {}).get("SecureBoot"),
            "03. TPM 2.0": bios.get("Attributes", {}).get("TpmSecurity"),
            "04. System Lockdown": idrac_attrs.get("SystemLockdownMode"),
            "05. Password Score": idrac_attrs.get("PasswordScore.1.MinimumScore"),
            "06. USB Control": bios.get("Attributes", {}).get("UserAccessibleUsbPorts"),
            "07. NIC Selection": idrac_attrs.get("NIC.1.Selection"),
            "08. SNMP Agent": idrac_attrs.get("SNMP.1.AgentEnable"),
            "09. TLS Protocol": idrac_attrs.get("Webserver.1.TLSProtocol"),
        }
        
        for control, state in results.items():
            print(f"  {control}: {state}")
        
        return results

    def validate_and_suggest(self, targets):
        """Validates current state against targets and suggests remediation commands."""
        print(f"[!] Generating remediation guidance for {self.ip}...")
        staged_changes = False
        suggested_commands = []

        # Fetch current system state for comparison
        bios_current_state = self.get_redfish_attr("Systems/System.Embedded.1/Bios")
        idrac_current_state = self.get_redfish_attr("Managers/iDRAC.Embedded.1/Attributes")

        current_settings = {}
        if bios_current_state and "Attributes" in bios_current_state:
            current_settings.update(bios_current_state["Attributes"])
        if idrac_current_state:
            current_settings.update(idrac_current_state)

        for attr, target_value in targets.items():
            current_value = current_settings.get(attr)

            if current_value is None:
                print(f"  [!] Warning: Attribute '{attr}' not found in current system state. Cannot validate or suggest changes.")
                continue

            # Compare current and target values. Convert to string for consistent comparison.
            if str(current_value).lower() != str(target_value).lower(): # Case-insensitive comparison for common values like "Enabled", "Disabled"
                print(f"  [>] Discrepancy detected for '{attr}': Current='{current_value}', Target='{target_value}'. Suggesting change.")
                suggested_commands.append(f"racadm -r {self.ip} -u {self.user} -p {self.pwd} set {attr} {target_value}")
                if attr.startswith("BIOS."):
                    staged_changes = True
            else:
                print(f"  [+] Attribute '{attr}' is already compliant: Current='{current_value}', Target='{target_value}'. No change needed.")
        
        if suggested_commands:
            if staged_changes:
                # This command should only be added if there are actual BIOS changes suggested
                suggested_commands.append(f"racadm -r {self.ip} -u {self.user} -p {self.pwd} jobqueue create BIOS.Setup.1-1 -r graceful")

            print("\n--- SUGGESTED REMEDIATION COMMANDS ---")
            for cmd in suggested_commands:
                print(cmd)
            print("--------------------------------------")
            print("[+] Please review and execute the above commands manually if they align with your operational policies.")
        else:
            print("\n[+] All targeted attributes are already compliant. No remediation commands suggested.")

if __name__ == "__main__":
    print("Hardening Baseline Advisor v1.2 initialized.")

    # IMPORTANT: Replace with your actual iDRAC IP, username, and password
    # For demonstration purposes, these are placeholders.
    # In a real scenario, you would fetch these securely (e.g., from environment variables or a config file).
    idrac_ip = "192.168.0.120"
    idrac_user = "admin"
    idrac_pass = "password"

    advisor = HardeningEnforcer(idrac_ip, idrac_user, idrac_pass)

    print("\n--- Running Audit Baseline ---")
    # This will print the current state of the 9 points, but doesn't directly feed into validate_and_suggest
    advisor.audit_baseline()

    # Define example targets for conditional validation
    # These values are illustrative and should be set based on your desired baseline.
    example_targets = {
        "BIOS.SystemSecurity.SecureBoot": "Enabled",         # Example BIOS setting
        "iDRAC.SNMP.AgentEnable": "Disabled",               # Example iDRAC setting
        "BIOS.Setup.1-1.ProcSettings.ProcVirtualization": "Enabled", # Another BIOS setting
        "iDRAC.NIC.1.Selection": "Dedicated",              # Another iDRAC setting
        "NonExistent.Attribute": "ValueForNonExistent"      # An attribute that likely won't exist, for testing the warning
    }

    print("\n--- Running Conditional Validation and Suggestion ---")
    # This will now only suggest changes for attributes that are not compliant with the targets.
    advisor.validate_and_suggest(example_targets)

    print("\n--- End of Demonstration ---")
