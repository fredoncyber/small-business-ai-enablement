# Release validation

CI checks Python 3.10 and 3.13, CLI smoke commands, prompt parity, JavaScript core tests and syntax, local documentation and HTML references, and browser interactions with the six explicitly staged public assets. Playwright uses Chromium, Firefox, WebKit and a mobile Chromium emulation. Clipboard tests stub success and denial in the browser; they do not establish native OS clipboard behavior.

The browser job pins Ubuntu 24.04 after Playwright 1.58.2 failed on Ubuntu 26.04. Review compatibility when upgrading. See [verified PR #8 run](https://github.com/fredoncyber/small-business-ai-enablement/actions/runs/46213302070) for the historical passing run; subsequent commits require their own validation.

## Local commands
```bash
python3 -m unittest discover -s tests -v
node --test web/core.test.js
python3 scripts/validate_docs.py
npm install --no-save --no-package-lock --ignore-scripts @playwright/test@1.58.2
npx --no-install playwright install chromium firefox webkit
npx --no-install playwright test
```
Use Node 22 and Python 3.10+. Browser system dependencies may need installation. For exact staging validation on a clean checkout, run `python3 scripts/stage_pages.py` then `PAGES_STAGE=1 npx --no-install playwright test` (POSIX shell). The staging script refuses to overwrite an existing public directory.

## Deployment gate
Pages invokes the same reusable CI workflow at the triggering commit. Build depends on validation; deploy depends on build. Only main can deploy. Validation failure prevents the new deployment; the previous public release may remain visible. The regular CI workflow also runs independently on pull requests and main pushes. Review branch protection separately; this change does not configure it.

## Manual acceptance
After successful deployment, follow [public demo setup](public_demo_setup.md). Verify public URLs, real clipboard behavior, keyboard navigation and representative physical mobile devices. Browser automation is not a penetration test, accessibility certification or proof of organizational adoption. Review the CI report before claiming successful execution. All automated inputs are fictional.
