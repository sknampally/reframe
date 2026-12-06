# Tasks: Find the account to update (APPA-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 23 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C06-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C06-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039. Rules: APPA-BR-062, APPA-BR-063, APPA-BR-064, APPA-BR-065, APPA-BR-066, APPA-BR-067. After: APPA-C06-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C06-T3 [api] Build the services behind the screens. Requirements: APPA-REQ-F-035. Rules: APPA-BR-061. After: APPA-C06-T1, APPA-C06-T2.
  - APPA-BR-061: Normalise blank or '*' to 'no account number'; otherwise the entered value is both the lookup key and the account number held in the update session.
  - APPA-BR-062: In the 'awaiting account' state bind only the account number from the request and reset the session's account and customer snapshot before the lookup.
- [ ] APPA-C06-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039. Rules: APPA-BR-061, APPA-BR-062, APPA-BR-063, APPA-BR-064, APPA-BR-065, APPA-BR-066, APPA-BR-067. After: APPA-C06-T2, APPA-C06-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Find account"
  - search "Account number": Blank: 'No input received'; not 11 digits or zero: 'Account Number if supplied must be a 11 digit Non-Zero Number'
- [ ] APPA-C06-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039. Criteria: APPA-C06-AC-01, APPA-C06-AC-02, APPA-C06-AC-03, APPA-C06-AC-04, APPA-C06-AC-05, APPA-C06-AC-06, APPA-C06-AC-07, APPA-C06-AC-08, APPA-C06-AC-09. Golden cases: APPA-C06-GD-01, APPA-C06-GD-02, APPA-C06-GD-03, APPA-C06-GD-04, APPA-C06-GD-05, APPA-C06-GD-06, APPA-C06-GD-07, APPA-C06-GD-08, APPA-C06-GD-09, APPA-C06-GD-10. After: APPA-C06-T1, APPA-C06-T2, APPA-C06-T3, APPA-C06-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C06.json: 10 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C06-T6 [compliance] Review the handling of personal data. Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039. After: APPA-C06-T1, APPA-C06-T2, APPA-C06-T3, APPA-C06-T4.
  - Check storage, logs, screens and audit against the rules.
