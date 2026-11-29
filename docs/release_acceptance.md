# v0.3.0 release acceptance record — blank

This is a release candidate until the maintainer completes the gates below. Record commit SHA, reviewer, date and evidence links. Do not mark items passed without observed evidence.

- [ ] PR CI succeeds for the final candidate commit: Python, JS, parity, documentation, packaging and browser tests.
- [ ] Main and Pages workflows pass for the merged release commit.
- [ ] Public toolkit and portfolio load, show v0.3.0 and navigate correctly.
- [ ] Manual customer/operations/metrics scenarios, real clipboard and keyboard behavior pass.
- [ ] Representative physical mobile device checked.
- [ ] Workshop source archive integrity verified; professional PPTX/PDF package reviewed and attached separately if distributing it.
- [ ] No known unresolved release-blocking defects; residual risks reviewed.
- [ ] Security reporting settings and branch rules reviewed by administrator.
- [ ] Release notes accurate; no claims of field outcomes.
- [ ] Tag/release v0.3.0 created from the accepted main commit.

Record release commit, run URLs, artifact checksum, browser/device observations, defects, exceptions and acceptance decision. A passing CI check alone is not public deployment validation or formal security assurance.

## Distribution
The CI artifact contains allowlisted Markdown workshop materials, blank templates and supporting local tools. Run `python3 scripts/package_workshop.py` to generate a local ZIP and SHA-256 file in dist. Verify using `sha256sum -c workshop-source-v0.3.0.zip.sha256` from the dist directory on Linux, or compare the recorded hash using an equivalent platform tool.

The professional PowerPoint and printable PDF package is separate; review it and manually attach the original ZIP to a GitHub Release after acceptance. Do not upload completed forms or private evidence. The source archive is not a substitute for the formatted PDF/PPTX package.

## Rollback
If a release fails after deployment, stop relying on the public app, notify affected users as appropriate and use the last verified local source if safe. Create a reviewed revert PR restoring known-good behavior, rerun the validation gate and confirm the redeployment. Do not force-push or overwrite an existing release tag. Publish a corrective patch version if necessary.

## Field validation
Workshop delivery, consent, matched trials, independent handover and measured outcomes remain separate from software release acceptance. See [evaluation methodology](evaluation_methodology.md).
