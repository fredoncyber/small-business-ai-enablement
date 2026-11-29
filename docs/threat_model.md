# Lightweight threat model

## Scope and assumptions
Reviewed design: static browser prompt builder and estimator, local CLI tools, GitHub Actions/Pages and manual transfer to an external AI workspace. Assets: approved facts, prompts, private pilot records, integrity of code/reports, maintainer credentials and public reputation. Actors: users, reviewers, maintainers, malicious source-text authors, compromised dependencies or accounts. Assume an approved device, browser and workspace; these assumptions must be checked before use.

Risk ratings below are qualitative proposed priorities, not CVSS scores or verified vulnerabilities.

| ID | Threat / boundary | Existing mitigation | Residual risk / action | Priority |
|---|---|---|---|---|
| T01 | Sensitive input copied to external AI | Sanitization guidance, local generation, manual transfer | User may disclose data; require approval and provider settings review | High |
| T02 | Embedded prompt injection / fabricated output | Source marked untrusted, unknowns and human review instructions | Model can ignore instructions; verify against facts, stop on consequential errors | High |
| T03 | Compromised repository or build dependency | Read-only CI permissions, scoped Pages deploy, tests, asset allowlist | Maintainer compromise or malicious dependency; enable MFA, branch rules, review dependencies and pin action SHAs as future hardening | High |
| T04 | Clipboard, autofill, extension or terminal exposure | No intentional app persistence, clear controls, warnings | OS/browser/terminal history remains; use approved managed devices and clear according to policy | Medium |
| T05 | Malformed CSV, manipulated or misleading results | Required fields, paired validation, numeric bounds, negative results retained | Valid-looking false records remain possible; independent reviewer and evidence custody | High |
| T06 | Unsafe rendering or unintended network transfer | Text/value DOM assignments, CSP, browser regression checks | Compromised same-origin script or browser can bypass assumptions; re-test after changes | Medium |
| T07 | Public deployment of private evidence | Explicit six-file staging allowlist, private-storage guidance | Git commits and CI logs can still expose data; never commit records, inspect changes and follow incident process | High |
| T08 | Service outage or stale deployment | Local offline alternative, validation gate | Public hosting can fail or serve previous release; verify deployed commit and use local backup | Medium |
| T09 | Unauthorized distribution of generated output | Human review instructions | No technical enforcement; organization must control publication | High |

## Verification and response
Use fictional fixtures for all tests. Review CI, CSP, DOM rendering, network-request checks, staged assets and manual clipboard behavior; do not equate these with a penetration test. Record actual results and unresolved risks. If a disclosure or consequential error occurs, stop the affected workflow, notify the authorized owner, preserve minimal evidence privately, correct or withdraw outputs, and follow the organization's incident procedure. Report repository vulnerabilities via [SECURITY.md](../SECURITY.md).

## Ownership
Maintainer: code, CI, release and vulnerability triage. Organizational owner: data authorization and acceptance of residual risk. Reviewer: output verification and release approval. Operator: approved inputs, manual transfer and incident escalation. No formal compliance certification or external AI assurance is claimed.
