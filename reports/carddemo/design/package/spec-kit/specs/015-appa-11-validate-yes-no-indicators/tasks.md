# Tasks: Validate yes/no indicators (APPA-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 26 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C11-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-063, APPA-REQ-F-064.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C11-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-063, APPA-REQ-F-064. Rules: APPA-BR-091, APPA-BR-092. After: APPA-C11-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C11-T3 [api] Build the services behind the screens. Requirements: APPA-REQ-F-063, APPA-REQ-F-064. Rules: APPA-BR-091, APPA-BR-092. After: APPA-C11-T1, APPA-C11-T2.
  - Expose the rules as the service the screens call.
- [ ] APPA-C11-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-063, APPA-REQ-F-064. Rules: APPA-BR-091, APPA-BR-092. After: APPA-C11-T2, APPA-C11-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - radio "Account active": 'Account Status must be supplied.'; 'Account Status must be Y or N.'
  - radio "Primary card holder": 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.'
- [ ] APPA-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-063, APPA-REQ-F-064. Criteria: APPA-C11-AC-01, APPA-C11-AC-02, APPA-C11-AC-03, APPA-C11-AC-04. Golden cases: APPA-C11-GD-01. After: APPA-C11-T1, APPA-C11-T2, APPA-C11-T3, APPA-C11-T4.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C11.json: 1 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C11-T6 [compliance] Review the handling of personal data. Requirements: APPA-REQ-F-063, APPA-REQ-F-064. After: APPA-C11-T1, APPA-C11-T2, APPA-C11-T3, APPA-C11-T4.
  - Check storage, logs, screens and audit against the rules.
