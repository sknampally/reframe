# Tasks: Validate required numeric entries (APPA-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 27 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C12-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C12-T2 [business-rules] Implement the business rules. Requirements: APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069. Rules: APPA-BR-094, APPA-BR-095, APPA-BR-096, APPA-BR-097. After: APPA-C12-T1.
  - Keep each business rule exactly as specified.
- [ ] APPA-C12-T3 [api] Build the services behind the screens. Requirements: APPA-REQ-F-065. Rules: APPA-BR-093. After: APPA-C12-T1, APPA-C12-T2.
  - APPA-BR-093: FICO score input: normalise blank or '*' to empty, clearing any previously proposed score, so the required-numeric check reports it; otherwise bind the entered text for the numeric and 300–850 range checks.
- [ ] APPA-C12-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069. Rules: APPA-BR-093, APPA-BR-094, APPA-BR-095, APPA-BR-096, APPA-BR-097. After: APPA-C12-T2, APPA-C12-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "SSN": Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'
  - number "FICO score": 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850'
  - text "ZIP code": 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state'
  - text "EFT account ID": 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.'
- [ ] APPA-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069. Criteria: APPA-C12-AC-01, APPA-C12-AC-02, APPA-C12-AC-03, APPA-C12-AC-04, APPA-C12-AC-05, APPA-C12-AC-06, APPA-C12-AC-07, APPA-C12-AC-08, APPA-C12-AC-09. Golden cases: APPA-C12-GD-01, APPA-C12-GD-02, APPA-C12-GD-03, APPA-C12-GD-04, APPA-C12-GD-05, APPA-C12-GD-06. After: APPA-C12-T1, APPA-C12-T2, APPA-C12-T3, APPA-C12-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C12.json: 6 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C12-T6 [compliance] Review the handling of personal data. Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069. After: APPA-C12-T1, APPA-C12-T2, APPA-C12-T3, APPA-C12-T4.
  - Check storage, logs, screens and audit against the rules.
