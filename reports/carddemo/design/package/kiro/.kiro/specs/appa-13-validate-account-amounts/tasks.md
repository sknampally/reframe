# Implementation plan: Validate account amounts (APPA-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 82 of 152, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
- [ ] 2. APPA-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _Rules: APPA-BR-100, APPA-BR-101, APPA-BR-102_
  - _After: APPA-C13-T1_
- [ ] 3. APPA-C13-T3 [api] Build the services behind the screens
  - APPA-BR-098: Keep each amount field's raw text so it can be shown back as typed. Parse it with a currency-aware parser into a signed decimal with two decimal places, and use only the parsed value for validation and storage.
  - APPA-BR-099: Before validating, turn an empty or '*' amount input into 'not supplied' (null), so the required-field check can tell it apart from a zero amount.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071_
  - _Rules: APPA-BR-098, APPA-BR-099_
  - _After: APPA-C13-T1, APPA-C13-T2_
- [ ] 4. APPA-C13-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - money "Credit Limit": Required: 'Credit Limit must be supplied.'; not an amount: 'Credit Limit is not valid'. Negative values and any size are accepted
  - money "Cash Credit Limit": Required: 'Cash Credit Limit must be supplied.'; not an amount: 'Cash Credit Limit is not valid'. Negative values and any size are accepted
  - money "Current Balance": Required: 'Current Balance must be supplied.'; not an amount: 'Current Balance is not valid'. Negative values and any size are accepted
  - money "Current Cycle Credit": Required: 'Current Cycle Credit must be supplied.'; not an amount: 'Current Cycle Credit is not valid'. Negative values and any size are accepted
  - money "Current Cycle Debit": Required: 'Current Cycle Debit must be supplied.'; not an amount: 'Current Cycle Debit is not valid'. Negative values and any size are accepted
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _Rules: APPA-BR-098, APPA-BR-099, APPA-BR-100, APPA-BR-101, APPA-BR-102_
  - _After: APPA-C13-T2, APPA-C13-T3_
- [ ] 5. APPA-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C13.json: 5 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _Criteria: APPA-C13-AC-01, APPA-C13-AC-02, APPA-C13-AC-03, APPA-C13-AC-04, APPA-C13-AC-05, APPA-C13-AC-06, APPA-C13-AC-07, APPA-C13-AC-08_
  - _Golden cases: APPA-C13-GD-01, APPA-C13-GD-02, APPA-C13-GD-03, APPA-C13-GD-04, APPA-C13-GD-05_
  - _After: APPA-C13-T1, APPA-C13-T2, APPA-C13-T3, APPA-C13-T4_
- [ ] 6. APPA-C13-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _After: APPA-C13-T1, APPA-C13-T2, APPA-C13-T3, APPA-C13-T4_
