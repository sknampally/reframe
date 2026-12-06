# Implementation plan: Record pending authorizations and account totals (CAPAM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 104 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015_
- [ ] 2. CAPAM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-012_
  - _Rules: CAPAM-BR-013_
  - _After: CAPAM-C02-T1_
- [ ] 3. CAPAM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-014_
  - _Rules: CAPAM-BR-015_
  - _After: CAPAM-C02-T1_
- [ ] 4. CAPAM-C02-T4 [api] Build the services behind the screens
  - CAPAM-BR-014: An upsert of the summary keyed by account id, in the same transaction as the authorization detail it reflects.
  - CAPAM-BR-016: Store the authorization date and time to the millisecond and index details by account and time descending, so they read newest first. The inverted date and time key (99999 minus the date, 999999999 minus the time) is needed only where data is exchanged with the legacy store.
  - _Requirements: CAPAM-REQ-F-013, CAPAM-REQ-F-015_
  - _Rules: CAPAM-BR-014, CAPAM-BR-016_
  - _After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3_
- [ ] 5. CAPAM-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C02.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015_
  - _Criteria: CAPAM-C02-AC-01, CAPAM-C02-AC-02, CAPAM-C02-AC-03, CAPAM-C02-AC-04, CAPAM-C02-AC-05, CAPAM-C02-AC-06, CAPAM-C02-AC-07, CAPAM-C02-AC-08_
  - _Golden cases: CAPAM-C02-GD-01, CAPAM-C02-GD-02, CAPAM-C02-GD-03, CAPAM-C02-GD-04_
  - _After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3, CAPAM-C02-T4_
- [ ] 6. CAPAM-C02-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015_
  - _After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3, CAPAM-C02-T4_
