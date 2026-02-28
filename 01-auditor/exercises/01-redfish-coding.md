# Exercises: Redfish Integration Logic

## Objective
Implement core data extraction and matching logic using the Python Standard Library.

## Task 1: Basic Authentication Module
Write a function `create_auth_header(username, password)` that returns an HTTP Basic Authentication dictionary.
- **Requirement:** Use `base64` for encoding.

## Task 2: Robust HTTP Fetcher
Create a method `get_redfish_data(url)` that:
1. Performs an HTTPS GET.
2. Uses an unverified SSL context.
3. Returns a Python dictionary parsed from the JSON response.
- **Requirement:** Handle `urllib.error.HTTPError`.

## Task 3: BOM Comparison Engine
Write a function `is_bom_match(actual_model, expected_model)` that returns a boolean.
- **Requirement:** Ensure comparison is case-insensitive and ignores leading/trailing whitespace.

## Validation Criteria
- Auth header matches `Basic <base64_string>`.
- Fetcher returns `{"error": "message"}` on 404.
- Comparison engine correctly identifies `PowerEdge R760` vs `R760`.
