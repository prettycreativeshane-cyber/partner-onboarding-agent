<picture><img src="docs/banner.svg" width="100%" alt="Partner Onboarding"></picture>

# Partner Onboarding Agent

**Reconcile generic partner readiness, evidence, permissions and prerequisites.**

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A dependency-free, headless reference implementation for human-led operations. No network, external connector, provider authentication, resident process, paid model or automatic action. Accepts local JSON and emits JSON; all sample records are invented.

## Quick start

Requires Python 3.10+. No package installation needed.

```sh
python3 -B onboarding.py --input examples/input.json
python3 -B onboarding.py --version
python3 -B -m unittest discover -s tests -v
```

The sample intentionally exits 1: scope is evidenced complete, integration is blocked on permission, handoff is ready for human review. A captured actual synthetic result is in [examples/output.json](examples/output.json).

## Input and output contract

Input is an object with `partner_id`, `permissions` (unique `permission_id`, `state` approved/denied/pending/revoked, nonempty `scope`, optional `evidence_ref`), and `milestones` (unique `milestone_id`, `description`, `owner`, `requires`, `required_permissions`, `status` pending/complete/held and optional `evidence_ref`). Permissions with missing proof do not permit progression. A milestone requires all dependencies evidenced complete and each referenced permission approved with proof; explicit holds override. Cycles or duplicate identifiers fail closed. Unknown prerequisites or permissions block. `evidenced_complete` means locally supported completion assertion, not an authenticated provider result.

Exit 0: no blocked/unverified milestones in supplied input (may still include ready-for-review). Exit 1: blocked/unverified milestone. Exit 2: invalid input or cycle. Every output has activation_authorized=false, no external action, and no promise of eligibility.

See the [synthetic input](examples/input.json), [operator prompt/reference](docs/agent-prompt.md), [security](SECURITY.md) and [contribution guidance](CONTRIBUTING.md).

## Boundaries and next steps

The implementation evaluates only supplied data; a missing record is an unknown, not a guarantee of absence. References and verification states are caller assertions, not authenticated proof. Keep human ownership, sensitive files and permissions separate; no automated approvals or execution. Example extension: versioned local milestones and source-specific read-only receipt verification; legal agreement, eligibility, account provisioning and customer-facing actions remain outside the tool.

License: [MIT](LICENSE).

## Part of the Sleepy Hollow ecosystem

[Sleepy Hollow OS](https://github.com/prettycreativeshane-cyber/sleepy-hollow-os) keeps the work, evidence and decisions in your own hands. Use this pack independently on your machine.
