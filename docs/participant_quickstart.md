# Participant quickstart — draft a safe customer reply

1. Open the [browser toolkit source](../web/index.html) locally in a modern browser, or visit the intended [public toolkit](https://fredoncyber.github.io/small-business-ai-enablement/) after confirming deployment. For local browser restrictions see [browser demo](browser_demo.md).
2. In Customer service, choose **Load fictional example**. Read the approved facts and note that Saturday hours and prices are unknown.
3. Choose **Build prompt**. Read the instructions; confirm the source facts are approved and no sensitive information is present.
4. Choose **Copy prompt** and paste into an organization-approved AI tool only if authorized. If clipboard access fails, select and copy manually. The toolkit itself does not generate AI responses.
5. Verify every claim against approved facts, flag unknowns and obtain human approval before sending. If the model invents Saturday hours, reject or correct the draft.
6. Clear the customer form when finished. This does not clear the operating-system clipboard; follow local data handling policy.
7. For a real low-risk task, time the whole process including review and corrections. Record privately and follow the [pilot methodology](evaluation_methodology.md).

For command-line users: `python3 src/toolkit.py inquiry --question 'Can I book on Saturday?' --facts examples/approved_business_facts.txt`.
