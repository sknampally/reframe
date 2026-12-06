# Tasks: Control the account update dialogue and its keys (APPA-C20)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 31 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C20-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C20-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-116, APPA-REQ-F-117. Rules: APPA-BR-149, APPA-BR-150. After: APPA-C20-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C20-T3 [business-rules] Implement error handling and messages. Requirements: APPA-REQ-F-120. Rules: APPA-BR-153. After: APPA-C20-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] APPA-C20-T4 [api] Build the services behind the screens. Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-120. Rules: APPA-BR-149, APPA-BR-150, APPA-BR-153. After: APPA-C20-T1, APPA-C20-T2, APPA-C20-T3.
  - Expose the rules as the service the screens call.
- [ ] APPA-C20-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120. Rules: APPA-BR-149, APPA-BR-150, APPA-BR-151, APPA-BR-152, APPA-BR-153. After: APPA-C20-T2, APPA-C20-T3, APPA-C20-T4.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - button "Discard changes"
  - message "Save result"
- [ ] APPA-C20-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120. Criteria: APPA-C20-AC-01, APPA-C20-AC-02, APPA-C20-AC-03, APPA-C20-AC-04, APPA-C20-AC-05. Golden cases: APPA-C20-GD-01, APPA-C20-GD-02, APPA-C20-GD-03, APPA-C20-GD-04, APPA-C20-GD-05, APPA-C20-GD-06, APPA-C20-GD-07, APPA-C20-GD-08, APPA-C20-GD-09, APPA-C20-GD-10, APPA-C20-GD-11, APPA-C20-GD-12, APPA-C20-GD-13. After: APPA-C20-T1, APPA-C20-T2, APPA-C20-T3, APPA-C20-T4, APPA-C20-T5.
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C20.json: 13 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
