# Contributing

Use a focused branch and pull request; do not commit directly to main for routine changes. Before starting, review the [architecture](docs/architecture.md), [security policy](SECURITY.md) and [release validation](docs/release_validation.md).

1. Describe the problem, expected behavior and affected files; use fictional reproductions.
2. Keep changes small, preserve CLI compatibility where practical, and add regression tests. Update both prompt implementations and parity tests together when changing prompt instructions.
3. Run Python and JavaScript checks, documentation validation and Playwright using the release guide. Include observed results, not assumed successes.
4. Open a PR describing changes, test evidence, risk, limitations and rollback approach. Review all CI jobs before merge; do not bypass failures.
5. After merge, verify the Pages workflow and deployed URLs when applicable.

Never commit completed pilot logs, participant forms, secrets, private screenshots or organizational records. Public issues are not a safe place for vulnerability details; follow SECURITY.md. Dependency upgrades should be reviewed for runner compatibility and supply-chain risk. Use the MIT license for contributions; do not submit third-party material without permission.
