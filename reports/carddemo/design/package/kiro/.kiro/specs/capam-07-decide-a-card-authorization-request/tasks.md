# Implementation plan: Decide a card authorization request (CAPAM-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 106 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
- [ ] 2. CAPAM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-067.
  - _Requirements: CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _Rules: CAPAM-BR-064, CAPAM-BR-065, CAPAM-BR-066, CAPAM-BR-067_
  - _After: CAPAM-C07-T1_
- [ ] 3. CAPAM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060_
  - _Rules: CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063_
  - _After: CAPAM-C07-T1_
- [ ] 4. CAPAM-C07-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _Rules: CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-064, CAPAM-BR-065, CAPAM-BR-066, CAPAM-BR-067_
  - _After: CAPAM-C07-T1, CAPAM-C07-T2, CAPAM-C07-T3_
- [ ] 5. CAPAM-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C07.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _Criteria: CAPAM-C07-AC-01, CAPAM-C07-AC-02, CAPAM-C07-AC-03, CAPAM-C07-AC-04, CAPAM-C07-AC-05, CAPAM-C07-AC-06, CAPAM-C07-AC-07, CAPAM-C07-AC-08, CAPAM-C07-AC-09, CAPAM-C07-AC-10_
  - _Golden cases: CAPAM-C07-GD-01, CAPAM-C07-GD-02, CAPAM-C07-GD-03, CAPAM-C07-GD-04, CAPAM-C07-GD-05, CAPAM-C07-GD-06, CAPAM-C07-GD-07, CAPAM-C07-GD-08, CAPAM-C07-GD-09, CAPAM-C07-GD-10, CAPAM-C07-GD-11, CAPAM-C07-GD-12, CAPAM-C07-GD-13_
  - _After: CAPAM-C07-T1, CAPAM-C07-T2, CAPAM-C07-T3, CAPAM-C07-T4_
- [ ] 6. CAPAM-C07-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _After: CAPAM-C07-T1, CAPAM-C07-T2, CAPAM-C07-T3, CAPAM-C07-T4_
