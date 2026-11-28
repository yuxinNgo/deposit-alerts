# Deposit Alert Checklist

- Retry transient webhook failures with exponential backoff (max 3 attempts).
- Deduplicate notifications using `escrow_id + event_type`.
- Keep alert payloads free of sensitive tenant PII.
