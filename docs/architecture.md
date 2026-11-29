# System architecture

## Scope
The toolkit is a static browser application plus two offline Python command-line analyzers. It does not call a model, manage accounts, store business records, or send messages. A user separately transfers a generated prompt to an organization-approved AI workspace and reviews its output.

## Components and data flow

```mermaid
flowchart TD
  A[Approved sanitized inputs] --> B[Browser interface]
  B --> C[Local JS prompt builder and calculator]
  C --> D[Reviewable prompt or estimated value]
  D -->|Manual copy of prompt only| E[Approved external AI workspace]
  E --> F[Human review and approval]
  G[Private CSV outside repository] --> H[Local Python metrics or pilot analyzer]
  H --> I[Aggregate report for review]
  J[GitHub source] --> K[CI and browser tests]
  K -->|Pass| L[Allowlisted Pages assets]
  L --> B
```

| Component | Responsibility | Boundary |
|---|---|---|
| web/index.html, app.js | Forms, state, copy, reset | Browser memory; OS clipboard is separate |
| web/core.js | Prompt text and numeric estimation | No model calls |
| src/toolkit.py | CLI prompt generation and simple paired durations | Local filesystem and terminal |
| src/pilot_analysis.py | Matched-trial CSV validation and aggregates | Private local evidence; not certification |
| web/portfolio.html | Static professional presentation | External links navigate away |
| CI / Pages | Validate source and stage six approved public assets | GitHub infrastructure and public hosting |

Python and JS prompt text are synchronized with parity tests. They are not a single runtime source of truth. Pilot data must stay outside GitHub, including generated reports unless explicitly authorized and aggregated.

## Trust boundaries
Public hosting delivers code to the browser; a compromised source or dependency can change behavior. The page CSP limits script/style origins and blocks form submission and other default resource types, but is not an integrity guarantee. Browser extensions, autofill, clipboard history, local terminal history and external AI workspaces are outside application control. Human review is an organizational control, not an enforced authorization mechanism.

## Release flow
PR checks → review/merge → reusable CI on the triggering main commit → allowlisted asset staging → Pages deployment → manual acceptance. Branch protection and private reporting settings require administrator verification. See [release validation](release_validation.md) and [threat model](threat_model.md).
