"""
Project 1: The Auditor - Hardened Version
Full Hardware/Firmware Inventory via Redfish API with CSV Export.
Standard Library Only (Python 3.x)
Runtime-safe, defensive, and production-ready.
"""

import json
import ssl
import urllib.request
import urllib.error
import base64
import csv
import time
from datetime import datetime


class RedfishAuditor:
    def __init__(self, idrac_ip, username, password,
                 timeout=15,
                 retries=3,
                 verify_ssl=False):

        self.idrac_ip = idrac_ip
        self.base_url = f"https://{idrac_ip}/redfish/v1"
        self.timeout = timeout
        self.retries = retries
        self.auth_header = self._create_auth_header(username, password)

        if verify_ssl:
            self.context = ssl.create_default_context()
        else:
            self.context = ssl._create_unverified_context()

    def _create_auth_header(self, username, password):
        auth_str = f"{username}:{password}"
        encoded_auth = base64.b64encode(auth_str.encode("ascii")).decode("ascii")
        return {
            "Authorization": f"Basic {encoded_auth}",
            "Content-Type": "application/json"
        }

    def _build_url(self, endpoint):
        if endpoint.startswith("https"):
            return endpoint
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def get_resource(self, endpoint, critical=False):
        url = self._build_url(endpoint)
        req = urllib.request.Request(url, headers=self.auth_header)

        for attempt in range(self.retries):
            try:
                with urllib.request.urlopen(
                        req,
                        context=self.context,
                        timeout=self.timeout) as response:

                    if response.status != 200:
                        raise RuntimeError(
                            f"HTTP {response.status} returned for {endpoint}"
                        )

                    return json.loads(response.read())

            except (urllib.error.URLError,
                    urllib.error.HTTPError,
                    TimeoutError,
                    json.JSONDecodeError) as e:

                if attempt < self.retries - 1:
                    time.sleep(2)
                    continue

                if critical:
                    raise RuntimeError(
                        f"Critical failure retrieving {endpoint}: {e}"
                    )

                return {"error": str(e)}

    def fetch_collection(self, endpoint):
        collection = self.get_resource(endpoint)
        members = collection.get("Members", [])

        data = []
        for member in members:
            uri = member.get("@odata.id")
            if uri:
                resource = self.get_resource(uri)
                if "error" not in resource:
                    data.append(resource)

        return data

    def audit_inventory(self):
        print(f"[*] Auditing {self.idrac_ip}...")

        # Critical system object
        sys = self.get_resource(
            "Systems/System.Embedded.1",
            critical=True
        )

        # Processors
        cpus = self.fetch_collection(
            "Systems/System.Embedded.1/Processors"
        )

        cpu_summary = ", ".join(
            f"{c.get('Model', 'Unknown')} "
            f"({c.get('TotalCores', 0)} Cores)"
            for c in cpus if c.get("Model")
        )

        # Memory
        dimms = self.fetch_collection(
            "Systems/System.Embedded.1/Memory"
        )

        total_ram = sum(
            d.get("CapacityMiB", 0) or 0
            for d in dimms
        ) / 1024

        # Storage Controllers
        controllers = self.fetch_collection(
            "Systems/System.Embedded.1/Storage"
        )

        storage_summary = ", ".join(
            c.get("Name", "")
            for c in controllers
            if c.get("Name")
        )

        # Firmware Inventory
        fw_inventory = self.get_resource(
            "UpdateService/FirmwareInventory"
        )

        fw_count = fw_inventory.get(
            "Members@odata.count",
            len(fw_inventory.get("Members", []))
        )

        report = {
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "iDRAC_IP": self.idrac_ip,
            "Model": sys.get("Model", "Unknown"),
            "ServiceTag": sys.get("SKU", "Unknown"),
            "BIOS_Version": sys.get("BiosVersion", "Unknown"),
            "CPU_Count": len(cpus),
            "CPU_Details": cpu_summary or "None Found",
            "Total_RAM_GB": round(total_ram, 2),
            "Storage_Controllers": storage_summary or "None Found",
            "FW_Component_Count": fw_count
        }

        return report

    def export_to_csv(self, report, filename="Audit_Report.csv"):

        fieldnames = [
            "Timestamp",
            "iDRAC_IP",
            "Model",
            "ServiceTag",
            "BIOS_Version",
            "CPU_Count",
            "CPU_Details",
            "Total_RAM_GB",
            "Storage_Controllers",
            "FW_Component_Count"
        ]

        file_exists = False
        try:
            with open(filename, "r"):
                file_exists = True
        except FileNotFoundError:
            pass

        with open(filename, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)

            if not file_exists:
                writer.writeheader()

            writer.writerow(report)

        print(f"[+] Audit exported to {filename}")


if __name__ == "__main__":
    print("Redfish Auditor v2.0 ready. Runtime Safe Mode Enabled.")