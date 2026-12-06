# Implementation plan: Record the pending authorization (CAPAM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 107 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067_
- [ ] 2. CAPAM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-066_
  - _Rules: CAPAM-BR-069_
  - _After: CAPAM-C08-T1_
- [ ] 3. CAPAM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-067_
  - _Rules: CAPAM-BR-070_
  - _After: CAPAM-C08-T1_
- [ ] 4. CAPAM-C08-T4 [api] Build the services behind the screens
  - CAPAM-BR-068: Insert an authorization detail row linked to the account's summary and keyed by account and authorization date and time (newest first), in the same transaction as the summary update.
  - _Requirements: CAPAM-REQ-F-065_
  - _Rules: CAPAM-BR-068_
  - _After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3_
- [ ] 5. CAPAM-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C08.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067_
  - _Criteria: CAPAM-C08-AC-01, CAPAM-C08-AC-02, CAPAM-C08-AC-03, CAPAM-C08-AC-04, CAPAM-C08-AC-05_
  - _Golden cases: CAPAM-C08-GD-01, CAPAM-C08-GD-02, CAPAM-C08-GD-03_
  - _After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3, CAPAM-C08-T4_
- [ ] 6. CAPAM-C08-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067_
  - _After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3, CAPAM-C08-T4_
