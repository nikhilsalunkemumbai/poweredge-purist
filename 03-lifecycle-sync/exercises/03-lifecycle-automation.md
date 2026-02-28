# Exercises: Lifecycle Automation Logic

## Objective
Implement OAuth 2.0 token management and batch request chunking.

## Task 1: Token Expiry Monitor
Write a class `TokenManager` that:
1. Stores a token string and timestamp.
2. Implements `needs_refresh()` which returns `True` if the token is > 55 minutes old.

## Task 2: Service Tag Batcher
Write a function `batch_tags(tags, limit=100)` that returns a list of sub-lists, each containing a maximum of 100 tags.

## Task 3: Expiry Delta Calculator
Given an entitlement `endDate` string, calculate the number of days remaining until expiry.

## Validation Criteria
- `needs_refresh()` correctly identifies an old token.
- `batch_tags()` produces exactly 5 chunks for 450 tags.
- Delta calculator handles ISO date formats correctly.
