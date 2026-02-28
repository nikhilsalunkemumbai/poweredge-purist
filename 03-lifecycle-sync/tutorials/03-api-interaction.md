# Tutorial: Manual Dell API Authentication and Querying

## 1. Token Acquisition
Exchange your API credentials for a temporary bearer token using OAuth 2.0.

```bash
curl -X POST "https://apigtwb2c.us.dell.com/auth/oauth/v2/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "grant_type=client_credentials" \
     -d "client_id=YOUR_CLIENT_ID" \
     -d "client_secret=YOUR_CLIENT_SECRET"
```
**Required Action:** Store the `access_token` from the response.

## 2. Entitlement Lookup
Perform a batch query for multiple Service Tags (up to 100).

```bash
curl -X GET "https://apigtwb2c.us.dell.com/api/asset/entitlements?servicetags=TAG1,TAG2" \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Accept: application/json"
```

## 3. Data Analysis
Identify the `serviceLevelDescription` and `endDate` fields in the returned JSON to validate support tiers and maintenance windows.

## 4. Error Mapping
- **401 Unauthorized:** Token expired or credentials invalid.
- **403 Forbidden:** App registration lacks required scopes.
- **429 Rate Limit:** Exceeded hourly call quota.
