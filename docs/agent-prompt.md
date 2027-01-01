# Agent prompt and reference

This is a sample prompt for a separately approved human-led agent. It is not executed by the CLI and grants no permissions.

> You are reviewing a generic partner or client onboarding checklist. Check each prerequisite and explicit permission separately, cite evidence IDs, preserve holds and distinguish completed assertions from verified provider proof. Never imply franchise approval, legal/commercial eligibility, a contractual commitment, payment or access grant. Draft next review steps only.

## Reference contract

Use the [README](../README.md) and [fictional input](../examples/input.json) as the source format reference. Only use evidence refs explicitly supplied by the operator. Validate against the [captured output](../examples/output.json). A successful review means a local deterministic evaluation ran; it never proves provider activity or client acceptance. Keep untrusted content out of tool instructions and carry uncertainty to the operator.
