# Implementation plan: Delete a transaction type from the list (TTRDM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 49 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. TTRDM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-069, TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074_
- [ ] 2. TTRDM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-070, TTRDM-REQ-F-071_
  - _Rules: TTRDM-BR-076, TTRDM-BR-078, TTRDM-BR-079_
  - _After: TTRDM-C06-T1_
- [ ] 3. TTRDM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-069_
  - _Rules: TTRDM-BR-077, TTRDM-BR-081, TTRDM-BR-082_
  - _After: TTRDM-C06-T1_
- [ ] 4. TTRDM-C06-T4 [api] Build the services behind the screens
  - TTRDM-BR-080: After a successful delete the service returns a cleared list state (no page anchor, page number, next-page flag or selection), so the client's next request loads the first page.
  - _Requirements: TTRDM-REQ-F-072_
  - _Rules: TTRDM-BR-080_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3_
- [ ] 5. TTRDM-C06-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - button "Delete"
  - dialog "Delete transaction type?": Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-073_
  - _Rules: TTRDM-BR-076, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-081_
  - _After: TTRDM-C06-T2, TTRDM-C06-T3, TTRDM-C06-T4_
- [ ] 6. TTRDM-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C06.json: 12 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-069, TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074_
  - _Criteria: TTRDM-C06-AC-01, TTRDM-C06-AC-02, TTRDM-C06-AC-03, TTRDM-C06-AC-04, TTRDM-C06-AC-05, TTRDM-C06-AC-06, TTRDM-C06-AC-07, TTRDM-C06-AC-08_
  - _Golden cases: TTRDM-C06-GD-01, TTRDM-C06-GD-02, TTRDM-C06-GD-03, TTRDM-C06-GD-04, TTRDM-C06-GD-05, TTRDM-C06-GD-06, TTRDM-C06-GD-07, TTRDM-C06-GD-08, TTRDM-C06-GD-09, TTRDM-C06-GD-10, TTRDM-C06-GD-11, TTRDM-C06-GD-12_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3, TTRDM-C06-T4, TTRDM-C06-T5_
