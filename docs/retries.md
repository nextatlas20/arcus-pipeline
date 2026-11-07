# Retry Backoff Policy

The scheduler retries a failed task up to `max_retries` times. The delay before
attempt `n` is `min(2 ** n, 60)` seconds, with jitter of up to 20% to avoid
synchronised retries across workers.

A task that exhausts its budget is marked `failed` and its downstream tasks are
skipped for the current run.
