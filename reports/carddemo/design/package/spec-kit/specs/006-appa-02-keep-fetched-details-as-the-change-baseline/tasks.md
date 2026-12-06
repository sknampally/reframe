# Tasks: Keep fetched details as the change baseline (APPA-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 76 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] APPA-C02-T1 [data] Model the data the capability reads and writes. Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
- [ ] APPA-C02-T2 [business-rules] Implement error handling and messages. Requirements: APPA-REQ-F-008. Rules: APPA-BR-009. After: APPA-C02-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] APPA-C02-T3 [api] Build the services behind the screens. Requirements: APPA-REQ-F-006, APPA-REQ-F-007. Rules: APPA-BR-007, APPA-BR-008. After: APPA-C02-T1, APPA-C02-T2.
  - APPA-BR-007: Keep a snapshot of the account and customer as read (or their version stamps) in the update session; it is the baseline for change detection and the optimistic-concurrency check at save time. Dates can be held as dates and presented as year/month/day parts.
  - APPA-BR-008: Expose the selected account context (account number, customer number, customer names, account status, card number) in shared navigation state or as route parameters so the next screen opens on the same account without re-searching.
- [ ] APPA-C02-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE). Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008. Rules: APPA-BR-007, APPA-BR-008, APPA-BR-009. After: APPA-C02-T2, APPA-C02-T3.
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Fetch account"
  - button "Save changes": Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values
- [ ] APPA-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008. Criteria: APPA-C02-AC-01, APPA-C02-AC-02, APPA-C02-AC-03, APPA-C02-AC-04, APPA-C02-AC-05, APPA-C02-AC-06. Golden cases: APPA-C02-GD-01, APPA-C02-GD-02, APPA-C02-GD-03. After: APPA-C02-T1, APPA-C02-T2, APPA-C02-T3, APPA-C02-T4.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C02.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] APPA-C02-T6 [compliance] Review the handling of card data, money, personal data. Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008. After: APPA-C02-T1, APPA-C02-T2, APPA-C02-T3, APPA-C02-T4.
  - Check storage, logs, screens and audit against the rules.
