# Tasks: Enter and leave the credit card list (CCRM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 36 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C04-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037.
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
- [ ] CCRM-C04-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037. Rules: CCRM-BR-037, CCRM-BR-038, CCRM-BR-039, CCRM-BR-040. After: CCRM-C04-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CCRM-BR-039, CCRM-BR-040.
- [ ] CCRM-C04-T3 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037. Rules: CCRM-BR-037, CCRM-BR-038, CCRM-BR-039, CCRM-BR-040. After: CCRM-C04-T1, CCRM-C04-T2.
  - Expose the rules as the service the screens call.
- [ ] CCRM-C04-T4 [ui-modernization] Build the screen Cards (S-CARD-LIST). Requirements: CCRM-REQ-F-035, CCRM-REQ-F-037. Rules: CCRM-BR-037, CCRM-BR-039, CCRM-BR-040. After: CCRM-C04-T2, CCRM-C04-T3.
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - page "Cards"
  - link "Back to main navigation"
- [ ] CCRM-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037. Criteria: CCRM-C04-AC-01, CCRM-C04-AC-02, CCRM-C04-AC-03. Golden cases: CCRM-C04-GD-01, CCRM-C04-GD-02, CCRM-C04-GD-03. After: CCRM-C04-T1, CCRM-C04-T2, CCRM-C04-T3, CCRM-C04-T4.
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C04.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C04-T6 [compliance] Review the handling of card data. Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037. After: CCRM-C04-T1, CCRM-C04-T2, CCRM-C04-T3, CCRM-C04-T4.
  - Check storage, logs, screens and audit against the rules.
