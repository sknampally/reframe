# Implementation plan: Keep fetched details as the change baseline (APPA-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 76 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
- [ ] 2. APPA-C02-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-008_
  - _Rules: APPA-BR-009_
  - _After: APPA-C02-T1_
- [ ] 3. APPA-C02-T3 [api] Build the services behind the screens
  - APPA-BR-007: Keep a snapshot of the account and customer as read (or their version stamps) in the update session; it is the baseline for change detection and the optimistic-concurrency check at save time. Dates can be held as dates and presented as year/month/day parts.
  - APPA-BR-008: Expose the selected account context (account number, customer number, customer names, account status, card number) in shared navigation state or as route parameters so the next screen opens on the same account without re-searching.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007_
  - _Rules: APPA-BR-007, APPA-BR-008_
  - _After: APPA-C02-T1, APPA-C02-T2_
- [ ] 4. APPA-C02-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Fetch account"
  - button "Save changes": Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
  - _Rules: APPA-BR-007, APPA-BR-008, APPA-BR-009_
  - _After: APPA-C02-T2, APPA-C02-T3_
- [ ] 5. APPA-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C02.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
  - _Criteria: APPA-C02-AC-01, APPA-C02-AC-02, APPA-C02-AC-03, APPA-C02-AC-04, APPA-C02-AC-05, APPA-C02-AC-06_
  - _Golden cases: APPA-C02-GD-01, APPA-C02-GD-02, APPA-C02-GD-03_
  - _After: APPA-C02-T1, APPA-C02-T2, APPA-C02-T3, APPA-C02-T4_
- [ ] 6. APPA-C02-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
  - _After: APPA-C02-T1, APPA-C02-T2, APPA-C02-T3, APPA-C02-T4_
