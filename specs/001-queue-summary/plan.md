# Delivery plan
Read the verified SQLite ledger through the existing transaction boundary. Aggregate QUEUED records by approved recipient and return sorted counts. No schema change, external service, model request or replacement of prior decisions.
## Coverage
FR-001 and FR-002 cover completeness and lifecycle. FR-003 and FR-004 cover disclosure, immutability and integrity.
## Recovery
Remove the summary entry point to roll back. It never changes stored records. Validate on a temporary copy first, then query the installed ledger before and after and compare event heads.
