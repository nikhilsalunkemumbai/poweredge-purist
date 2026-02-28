# Tutorial: Manual Redfish Data Verification

## 1. Authentication
Verify API accessibility using `curl` with Basic Auth. Use `-k` to ignore self-signed certificate warnings in initial deployment stages.

```bash
curl -k -u root:calvin https://<iDRAC_IP>/redfish/v1/
```

## 2. Resource Discovery

### System Metadata
Query the root system endpoint to confirm the Service Tag (SKU) and BIOS version.
```bash
curl -k -u root:calvin https://<iDRAC_IP>/redfish/v1/Systems/System.Embedded.1
```

### Firmware Inventory
Retrieve the list of manageable components. This is a collection; each item must be queried individually via the `@odata.id` link.
```bash
curl -k -u root:calvin https://<iDRAC_IP>/redfish/v1/UpdateService/FirmwareInventory
```

### Storage Controllers
Audit RAID controller health and model information.
```bash
curl -k -u root:calvin https://<iDRAC_IP>/redfish/v1/Systems/System.Embedded.1/Storage
```

## 3. Data Extraction Strategy
When manually auditing, redirect output to a file for structured parsing:
```bash
curl -k -u root:calvin https://<iDRAC_IP>/redfish/v1/Systems/System.Embedded.1 > system_data.json
```
Use `grep` or `findstr` to isolate specific keys:
```bash
grep -E "SKU|BiosVersion|Model" system_data.json
```
