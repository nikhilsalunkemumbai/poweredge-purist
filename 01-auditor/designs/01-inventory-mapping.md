# Hardware Auditor (Redfish API)

## 1. Overview

The Hardware Auditor programmatically retrieves hardware and firmware inventory from a Dell PowerEdge storage or compute subsystem using the Redfish RESTful API.

The tool is designed for:

* Python 3.x environments
* Restricted systems with **no third-party dependencies**
* Lab or production deployments
* Controlled runtime behavior with retry and timeout support

The script exports a structured hardware summary to CSV format.

---

## 2. Redfish Resource Mapping

| Component  | Redfish Endpoint                                   | Key Attributes Used                   |
| ---------- | -------------------------------------------------- | ------------------------------------- |
| System     | `/redfish/v1/Systems/System.Embedded.1`            | Model, SKU (Service Tag), BiosVersion |
| Processors | `/redfish/v1/Systems/System.Embedded.1/Processors` | Model, TotalCores                     |
| Memory     | `/redfish/v1/Systems/System.Embedded.1/Memory`     | CapacityMiB                           |
| Storage    | `/redfish/v1/Systems/System.Embedded.1/Storage`    | Controller Name                       |
| Firmware   | `/redfish/v1/UpdateService/FirmwareInventory`      | Component Count                       |

---

## 3. Architecture & Logical Flow

### 3.1 Connection Initialization

* Establish HTTPS connection to iDRAC Redfish endpoint.
* SSL verification is configurable:

  * `verify_ssl=False` (default) — allows self-signed certificates.
  * `verify_ssl=True` — enforces certificate validation (production mode).
* Configurable request timeout.
* Configurable retry count for transient failures.

---

### 3.2 Authentication

* Uses HTTP Basic Authentication.
* Credentials are base64-encoded and passed in the Authorization header.

---

### 3.3 Data Retrieval

1. Retrieve the **critical System object**.

   * Failure raises `RuntimeError` and aborts execution.
2. Retrieve Processor, Memory, and Storage collections.
3. Iterate through collection members via `@odata.id`.
4. Retrieve Firmware inventory summary.
5. Validate HTTP status codes.
6. Retry failed network calls (configurable).
7. Enforce timeout protection.

---

### 3.4 Data Aggregation

* Summarize CPU models and total core counts.
* Calculate total RAM (MiB → GB conversion).
* Consolidate storage controller names.
* Count firmware components.
* Normalize results into a single-level dictionary.

---

### 3.5 Output Generation

* Export consolidated inventory to CSV.
* Fixed column schema ensures consistent report structure.
* Header written only once.
* Appends subsequent audit runs safely.

---

## 4. Runtime Safety & Error Handling

The auditor includes defensive mechanisms to prevent silent corruption or incomplete reporting:

* Retries transient network failures.
* Captures:

  * `URLError`
  * `HTTPError`
  * `TimeoutError`
  * `JSONDecodeError`
* Validates HTTP status codes before processing responses.
* Raises `RuntimeError` for critical endpoint failures.
* Prevents partial or misleading audit exports.
* Ensures schema-stable CSV output.

---

## 5. Operational Characteristics

* Python 3.x standard library only
* No external packages required
* Configurable timeout and retry logic
* Supports both lab (self-signed SSL) and production (verified SSL) modes
* Designed for restricted or air-gapped environments

---

## 6. Intended Use

This tool is intended for:

* Infrastructure auditing
* Hardware lifecycle tracking
* Firmware inventory reporting
* Compliance documentation
* Lab validation environments

It provides a lightweight, dependency-free inventory mechanism for Redfish-enabled systems.

