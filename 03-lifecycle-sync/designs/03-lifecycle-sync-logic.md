# Design: Lifecycle Sync (Dell API Integration)

## 1. Objective
Automate the synchronization of Service Tag entitlements (warranty, ship date) from the Dell TechDirect database.

## 2. API Specification
- **Base URL:** `https://apigtwb2c.us.dell.com`
- **Auth Endpoint:** `/auth/oauth/v2/token`
- **Asset Endpoint:** `/api/asset/entitlements`
- **Authentication Method:** OAuth 2.0 Client Credentials (Bearer Token).

## 3. Data Schema

| Field | Purpose | Validation Rule |
|-------|---------|-----------------|
| `shipDate` | Factory validation. | Must be <= current year. |
| `entitlements.endDate` | Expiry monitoring. | Threshold: Alert if < 90 days. |
| `serviceLevelCode` | Support tier. | Required: "PS" or "PSP". |

## 4. Logical Implementation
1. **Token Acquisition:**
   - Authenticate via POST request with Client ID/Secret.
   - Cache bearer token and monitor TTL (3600s).
2. **Batch Processing:**
   - Input: CSV list of Service Tags (max 100 per call).
   - Execute GET request with tags as query parameters.
3. **Data Merging:**
   - Join API response with local Hardware Auditor CSV output.
   - Calculate `DaysRemaining` for each entitlement.
4. **Reporting:**
   - Generate consolidated XLSX/CSV report.
   - Highlight expired or near-expiry assets.

## 5. Security Mandate
API credentials MUST be supplied via environment variables (`DELL_CLIENT_ID`, `DELL_CLIENT_SECRET`) to prevent inclusion in code repositories.
