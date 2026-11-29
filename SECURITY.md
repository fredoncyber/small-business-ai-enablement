# Security policy

## Scope and support
Report vulnerabilities affecting the current default branch or the latest published release of the toolkit. Older snapshots are not actively maintained. This is an independent project, not a managed security service; no response-time SLA or bounty is promised.

## Private reporting
Use the repository's Security tab and private vulnerability reporting if enabled. If that option is unavailable, open a minimal public issue requesting a private reporting channel, without exploit details, credentials, personal information or business records. Do not post sensitive evidence publicly. If the issue concerns an external AI provider, use its own reporting process.

Provide the affected version/commit, component, environment, minimal reproduction with fictional data, expected versus actual behavior, impact and suggested mitigation. Test only systems and data you own or are authorized to assess; do not access other users' information, disrupt services or test GitHub infrastructure without permission.

## Triage and remediation
The maintainer should acknowledge reports when available, reproduce safely, assess impact and affected versions, prioritize containment, implement a reviewed fix with regression tests, and coordinate disclosure with the reporter. Publish a sanitized advisory and release notes when appropriate. Do not promise confidentiality beyond available platform controls or a fixed resolution deadline. For actual organizational disclosure, follow the organization's incident procedure immediately.

## Boundaries
The toolkit generates prompts and estimates; it does not enforce authorization in external AI services, guarantee model accuracy, clear the OS clipboard or provide a regulatory compliance certification. See [threat model](docs/threat_model.md), [architecture](docs/architecture.md) and [release validation](docs/release_validation.md).
