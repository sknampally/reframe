# Tasks: Fetch account and customer for update (APPA-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 84 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C17-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C17-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094. Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125. After: APPA-C17-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C17-T3 [business-rules] Implement error handling and messages. Requirements: APPA-REQ-F-095. Rules: APPA-BR-126. After: APPA-C17-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] APPA-C17-T4 [api] Build the services behind the screens. Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095. Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125, APPA-BR-126. After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3.
  - Expose the rules as the service the screens call.
- [ ] APPA-C17-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095. Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125, APPA-BR-126. After: APPA-C17-T2, APPA-C17-T3, APPA-C17-T4.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Fetch account"
  - message "Lookup error"
  - button "Discard changes"
- [ ] APPA-C17-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095. Criteria: APPA-C17-AC-01, APPA-C17-AC-02, APPA-C17-AC-03, APPA-C17-AC-04, APPA-C17-AC-05, APPA-C17-AC-06, APPA-C17-AC-07, APPA-C17-AC-08. Golden cases: APPA-C17-GD-01, APPA-C17-GD-02, APPA-C17-GD-03, APPA-C17-GD-04, APPA-C17-GD-05, APPA-C17-GD-06, APPA-C17-GD-07. After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3, APPA-C17-T4, APPA-C17-T5.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C17.json: 7 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C17-T7 [compliance] Review the handling of money, personal data. Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095. After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3, APPA-C17-T4, APPA-C17-T5.
  - Check storage, logs, screens and audit against the rules.
