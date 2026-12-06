# Implementation plan: Page through an account's pending authorizations (CAPAM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 110 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. CAPAM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-086, CAPAM-REQ-F-087, CAPAM-REQ-F-088, CAPAM-REQ-F-089, CAPAM-REQ-F-090, CAPAM-REQ-F-091, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-095, CAPAM-REQ-F-096, CAPAM-REQ-F-097, CAPAM-REQ-F-098_
- [ ] 2. CAPAM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-086, CAPAM-REQ-F-089_
  - _Rules: CAPAM-BR-090, CAPAM-BR-093_
  - _After: CAPAM-C11-T1_
- [ ] 3. CAPAM-C11-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-091, CAPAM-REQ-F-098, CAPAM-REQ-F-087, CAPAM-REQ-F-088_
  - _Rules: CAPAM-BR-091, CAPAM-BR-092, CAPAM-BR-095, CAPAM-BR-105_
  - _After: CAPAM-C11-T1_
- [ ] 4. CAPAM-C11-T4 [api] Build the services behind the screens
  - CAPAM-BR-094: A keyset-paginated query of the account's authorization details in key order (newest first). It fetches page size plus one to know whether a next page exists, and treats no rows as the end of the list, not an error.
  - CAPAM-BR-101: Going back re-queries from the saved first key of the target page (inclusive), so keep the first key of each page in the screen's paging state.
  - CAPAM-BR-104: Start a page from a saved authorization key with a keyed range query, at or after the key for Previous and after it for Next, scoped to the account.
  - _Requirements: CAPAM-REQ-F-090, CAPAM-REQ-F-095, CAPAM-REQ-F-097_
  - _Rules: CAPAM-BR-094, CAPAM-BR-101, CAPAM-BR-104_
  - _After: CAPAM-C11-T1, CAPAM-C11-T2, CAPAM-C11-T3_
- [ ] 5. CAPAM-C11-T5 [ui-modernization] Build the screen Pending authorizations (S-PENDING-AUTHS)
  - To the prototype: ui-reference/index.html#/S-PENDING-AUTHS.
  - table "Pending authorizations": Previous on the first page is disabled with 'You are already at the top of the page...'; Next on the last page is disabled with 'You are already at the bottom of the page...'.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-087, CAPAM-REQ-F-089, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-096_
  - _Rules: CAPAM-BR-089, CAPAM-BR-091, CAPAM-BR-093, CAPAM-BR-096, CAPAM-BR-097, CAPAM-BR-098, CAPAM-BR-099, CAPAM-BR-100, CAPAM-BR-102, CAPAM-BR-103_
  - _After: CAPAM-C11-T2, CAPAM-C11-T3, CAPAM-C11-T4_
- [ ] 6. CAPAM-C11-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C11.json: 12 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-086, CAPAM-REQ-F-087, CAPAM-REQ-F-088, CAPAM-REQ-F-089, CAPAM-REQ-F-090, CAPAM-REQ-F-091, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-095, CAPAM-REQ-F-096, CAPAM-REQ-F-097, CAPAM-REQ-F-098_
  - _Criteria: CAPAM-C11-AC-01, CAPAM-C11-AC-02, CAPAM-C11-AC-03, CAPAM-C11-AC-04, CAPAM-C11-AC-05, CAPAM-C11-AC-06, CAPAM-C11-AC-07, CAPAM-C11-AC-08, CAPAM-C11-AC-09, CAPAM-C11-AC-10, CAPAM-C11-AC-11, CAPAM-C11-AC-12, CAPAM-C11-AC-13, CAPAM-C11-AC-14, CAPAM-C11-AC-15, CAPAM-C11-AC-16, CAPAM-C11-AC-17_
  - _Golden cases: CAPAM-C11-GD-01, CAPAM-C11-GD-02, CAPAM-C11-GD-03, CAPAM-C11-GD-04, CAPAM-C11-GD-05, CAPAM-C11-GD-06, CAPAM-C11-GD-07, CAPAM-C11-GD-08, CAPAM-C11-GD-09, CAPAM-C11-GD-10, CAPAM-C11-GD-11, CAPAM-C11-GD-12_
  - _After: CAPAM-C11-T1, CAPAM-C11-T2, CAPAM-C11-T3, CAPAM-C11-T4, CAPAM-C11-T5_
- [ ] 7. CAPAM-C11-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-086, CAPAM-REQ-F-087, CAPAM-REQ-F-088, CAPAM-REQ-F-089, CAPAM-REQ-F-090, CAPAM-REQ-F-091, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-095, CAPAM-REQ-F-096, CAPAM-REQ-F-097, CAPAM-REQ-F-098_
  - _After: CAPAM-C11-T1, CAPAM-C11-T2, CAPAM-C11-T3, CAPAM-C11-T4, CAPAM-C11-T5_
