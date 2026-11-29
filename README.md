# Small Business AI Enablement Toolkit

Release candidate: v0.3.0 · [Changelog](CHANGELOG.md) · [Release acceptance](docs/release_acceptance.md)

**Practical AI adoption · Responsible automation · Measurable business value**

Independent portfolio project by [fredoncyber](https://github.com/fredoncyber). Not affiliated with or endorsed by OpenAI or OpenWorks.

[Launch browser toolkit](https://fredoncyber.github.io/small-business-ai-enablement/) · [Professional portfolio](https://fredoncyber.github.io/small-business-ai-enablement/portfolio.html) · [CI history](https://github.com/fredoncyber/small-business-ai-enablement/actions)

Public URLs are intended deployment destinations; verify current deployment before relying on them. The local alternative below does not require hosting.

## For business owners and participants
The toolkit generates reviewable prompts for customer inquiries and operations planning, and estimates potential labor value. It does not call an AI model, automatically send messages or guarantee accurate responses.

1. Open the browser toolkit or download/clone the repository and open `web/index.html` in a modern browser.
2. Load a fictional example, build a prompt and inspect it.
3. Copy only approved sanitized information into an approved AI workspace.
4. Verify the AI output against source facts and obtain human approval.
5. Compare manual and assisted time including review and corrections.

See [participant quickstart](docs/participant_quickstart.md), [browser walkthrough](docs/browser_demo.md) and [solution catalog](docs/solution_catalog.md). No API key or paid platform is needed to run the toolkit itself.

## For trainers and consultants
- [90-minute workshop](workshop/README.md): facilitator guide, slide outline, workbook and assessment.
- [Pilot protocol](docs/pilot_protocol.md) and [community pilot plan](docs/community_pilot_plan.md): permission, matched trials and independent handover.
- [Evaluation methodology](docs/evaluation_methodology.md): quality, approval, time, regressions and acceptance criteria.
- [Trial CSV template](templates/community_pilot_trials.csv), [quality scorecard](templates/pilot_quality_scorecard.md), [case study template](templates/community_case_study.md), [readiness assessment](templates/ai_readiness_assessment.md).
- [Local pilot analyzer](docs/pilot_analysis.md): aggregate matched-trial evidence without sending records to external services.

Download the workshop source archive from a successful CI run or generate it locally with `python3 scripts/package_workshop.py`. See [release acceptance](docs/release_acceptance.md) for separate professional PDF/PPTX distribution.

Keep completed records outside GitHub. All example data are fictional.

## For developers
Python 3.10+ (standard library), Node 22 for JS tests. If local browser restrictions interfere, serve the web directory on loopback:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory web
```

Open http://127.0.0.1:8000 and stop the server with Ctrl+C.

```bash
python3 src/toolkit.py inquiry --question 'Can I pick up Saturday?' --facts examples/approved_business_facts.txt
python3 src/toolkit.py operations --details examples/program_details.txt
python3 src/toolkit.py metrics --csv examples/synthetic_time_study.csv
python3 src/pilot_analysis.py --csv examples/synthetic_community_trials.csv
python3 -m unittest discover -s tests -v
node --test web/core.test.js
python3 scripts/validate_docs.py
```

The two CSV analyzers use different schemas; see the [analysis guide](docs/pilot_analysis.md). Read [architecture](docs/architecture.md), [contribution guidelines](CONTRIBUTING.md), [browser testing and release validation](docs/release_validation.md), and [Pages setup](docs/public_demo_setup.md).

## For security and compliance reviewers
- [Security reporting policy](SECURITY.md)
- [Threat model](docs/threat_model.md)
- [Responsible AI checklist](docs/responsible_ai.md)

The toolkit is not a compliance certification, model security boundary or substitute for an approved external AI workspace. Browser extensions, clipboard, terminal history and provider data handling are outside its control.

## Evidence status
| Evidence | Status |
|---|---|
| Browser toolkit and Python CLI | Implemented |
| Matched-trial analyzer | Implemented; synthetic examples |
| Automated browser validation | Configured; see CI history for observed results |
| Workshop curriculum and pilot methodology | Prepared |
| Live public deployment | Verify current deployment |
| Real-world pilot, productivity gains, independent adoption and testimonials | Not yet verified |

See [evidence register](docs/portfolio_evidence.md). Future integrations, invoice extraction and connected automation are not implemented. MIT license; see [LICENSE](LICENSE).
