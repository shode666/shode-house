# Acceptance for notification retry

- AC-1: Retry a failed send up to three attempts, with exponential backoff between attempts.
- AC-2: Return success immediately when a send succeeds.
- AC-3: Never sleep after the final failed send.
