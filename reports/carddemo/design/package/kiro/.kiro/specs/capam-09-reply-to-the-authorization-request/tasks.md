# Implementation plan: Reply to the authorization request (CAPAM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 108 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069_
- [ ] 2. CAPAM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-068_
  - _Rules: CAPAM-BR-071_
  - _After: CAPAM-C09-T1_
- [ ] 3. CAPAM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-069_
  - _Rules: CAPAM-BR-073_
  - _After: CAPAM-C09-T1_
- [ ] 4. CAPAM-C09-T4 [api] Build the services behind the screens
  - CAPAM-BR-072: Publish the reply outside the request's transaction to the request's reply-to destination, non-persistent, with a 5-second time-to-live and the request's correlation id.
  - _Requirements: CAPAM-REQ-N-006_
  - _Rules: CAPAM-BR-072_
  - _After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3_
- [ ] 5. CAPAM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C09.json: 1 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069_
  - _Criteria: CAPAM-C09-AC-01, CAPAM-C09-AC-02, CAPAM-C09-AC-03, CAPAM-C09-AC-04_
  - _Golden cases: CAPAM-C09-GD-01_
  - _After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3, CAPAM-C09-T4_
- [ ] 6. CAPAM-C09-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069_
  - _After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3, CAPAM-C09-T4_
