# Reference: Redfish Resource Map (Dell PowerEdge)

This document maps common infrastructure components to their Redfish API endpoints for DELL PowerEdge 14G-16G servers.

## 1. System & Firmware
| Resource | URI |
|----------|-----|
| Root Service | `/redfish/v1` |
| System Summary | `/redfish/v1/Systems/System.Embedded.1` |
| BIOS Settings | `/redfish/v1/Systems/System.Embedded.1/Bios` |
| Firmware Inventory | `/redfish/v1/UpdateService/FirmwareInventory` |
| Software Inventory | `/redfish/v1/UpdateService/SoftwareInventory` |

## 2. Hardware Inventory
| Resource | URI |
|----------|-----|
| Processors | `/redfish/v1/Systems/System.Embedded.1/Processors` |
| Memory (DIMMs) | `/redfish/v1/Systems/System.Embedded.1/Memory` |
| Storage Controllers | `/redfish/v1/Systems/System.Embedded.1/Storage` |
| Network Interfaces | `/redfish/v1/Systems/System.Embedded.1/NetworkInterfaces` |
| Power Supplies | `/redfish/v1/Chassis/System.Embedded.1/Power` |
| Thermal/Fans | `/redfish/v1/Chassis/System.Embedded.1/Thermal` |

## 3. iDRAC Management
| Resource | URI |
|----------|-----|
| iDRAC Attributes | `/redfish/v1/Managers/iDRAC.Embedded.1/Attributes` |
| Account Service | `/redfish/v1/AccountService/Accounts` |
| Job Queue | `/redfish/v1/Managers/iDRAC.Embedded.1/Jobs` |
| Lifecycle Logs | `/redfish/v1/Managers/iDRAC.Embedded.1/LogServices/Lclog/Entries` |

## 4. Oem Dell Extensions
| Resource | URI |
|----------|-----|
| Dell Attributes | `/redfish/v1/Managers/iDRAC.Embedded.1/Oem/Dell/DellAttributes` |
| Telemetry Service | `/redfish/v1/TelemetryService` |
