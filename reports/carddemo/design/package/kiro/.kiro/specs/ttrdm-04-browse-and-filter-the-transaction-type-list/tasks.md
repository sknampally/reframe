# Implementation plan: Browse and filter the transaction type list (TTRDM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 5 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.

- [ ] 1. TTRDM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061_
- [ ] 2. TTRDM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055_
  - _Rules: TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-063_
  - _After: TTRDM-C04-T1_
- [ ] 3. TTRDM-C04-T3 [api] Build the services behind the screens
  - TTRDM-BR-066: The previous-page query selects matching codes below the current page's first code in descending order with a limit of 7, then reverses the result so the page is shown in ascending code order.
  - _Requirements: TTRDM-REQ-F-058_
  - _Rules: TTRDM-BR-066_
  - _After: TTRDM-C04-T1, TTRDM-C04-T2_
- [ ] 4. TTRDM-C04-T4 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - text "Description contains"
  - table "Transaction types": Next is disabled on the last page with a note that there are no more pages.
  - button "Add transaction type"
  - link "Back to main navigation"
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-057, TTRDM-REQ-F-060, TTRDM-REQ-F-061, TTRDM-REQ-F-056, TTRDM-REQ-F-059_
  - _Rules: TTRDM-BR-061, TTRDM-BR-064, TTRDM-BR-065, TTRDM-BR-067, TTRDM-BR-068, TTRDM-BR-069_
  - _After: TTRDM-C04-T2, TTRDM-C04-T3_
- [ ] 5. TTRDM-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C04.json: 4 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061_
  - _Criteria: TTRDM-C04-AC-01, TTRDM-C04-AC-02, TTRDM-C04-AC-03, TTRDM-C04-AC-04, TTRDM-C04-AC-05, TTRDM-C04-AC-06, TTRDM-C04-AC-07, TTRDM-C04-AC-08, TTRDM-C04-AC-09_
  - _Golden cases: TTRDM-C04-GD-01, TTRDM-C04-GD-02, TTRDM-C04-GD-03, TTRDM-C04-GD-04_
  - _After: TTRDM-C04-T1, TTRDM-C04-T2, TTRDM-C04-T3, TTRDM-C04-T4_
