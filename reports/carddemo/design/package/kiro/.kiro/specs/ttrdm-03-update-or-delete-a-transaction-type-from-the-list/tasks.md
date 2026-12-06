# Implementation plan: Update or delete a transaction type from the list (TTRDM-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 47 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] 1. TTRDM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051, TTRDM-REQ-F-052_
- [ ] 2. TTRDM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-049, TTRDM-REQ-F-050_
  - _Rules: TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052, TTRDM-BR-053, TTRDM-BR-057, TTRDM-BR-058_
  - _After: TTRDM-C03-T1_
- [ ] 3. TTRDM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-051_
  - _Rules: TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-059, TTRDM-BR-060_
  - _After: TTRDM-C03-T1_
- [ ] 4. TTRDM-C03-T4 [api] Build the services behind the screens
  - TTRDM-BR-040: The list's submit request carries the two filters and, for each listed row, its type code, action and edited description; the service trims descriptions and treats '*' or blank as absent before any check.
  - TTRDM-BR-041: Same input normalisation as the list submit: one shared function trims each row's description and maps '*' or all spaces to 'not supplied', so every check sees the same value.
  - TTRDM-BR-044: Selection checking is a small pure function over the submitted rows: it counts 'D', 'U', blank and other actions and returns the topmost 'D' or 'U' row as the selected row; it runs only when the filters are unchanged.
  - TTRDM-BR-045: Keep the selected row's type code (not its screen position) in the pending-action state returned to the client, and compare it on the next submit; a different row means the selection changed and any confirmation is not honoured.
  - _Requirements: TTRDM-REQ-F-034, TTRDM-REQ-F-037, TTRDM-REQ-F-038_
  - _Rules: TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-044, TTRDM-BR-045_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3_
- [ ] 5. TTRDM-C03-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - button "Edit description": One row at a time (legacy 'Action code selected is invalid', 'Please select only 1 action').
  - text "Description": Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.'
  - button "Save description": The save is honoured only while an update is pending and nothing changed since the prompt.
  - dialog "Save description?"
  - dialog "Delete transaction type?": Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked.
  - _Requirements: TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-049, TTRDM-REQ-F-050_
  - _Rules: TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052, TTRDM-BR-053, TTRDM-BR-057, TTRDM-BR-058_
  - _After: TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4_
- [ ] 6. TTRDM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 29 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C03.json: 32 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051, TTRDM-REQ-F-052_
  - _Criteria: TTRDM-C03-AC-01, TTRDM-C03-AC-02, TTRDM-C03-AC-03, TTRDM-C03-AC-04, TTRDM-C03-AC-05, TTRDM-C03-AC-06, TTRDM-C03-AC-07, TTRDM-C03-AC-08, TTRDM-C03-AC-09, TTRDM-C03-AC-10, TTRDM-C03-AC-11, TTRDM-C03-AC-12, TTRDM-C03-AC-13, TTRDM-C03-AC-14, TTRDM-C03-AC-15, TTRDM-C03-AC-16, TTRDM-C03-AC-17, TTRDM-C03-AC-18, TTRDM-C03-AC-19, TTRDM-C03-AC-20, TTRDM-C03-AC-21, TTRDM-C03-AC-22, TTRDM-C03-AC-23, TTRDM-C03-AC-24, TTRDM-C03-AC-25, TTRDM-C03-AC-26, TTRDM-C03-AC-27, TTRDM-C03-AC-28, TTRDM-C03-AC-29_
  - _Golden cases: TTRDM-C03-GD-01, TTRDM-C03-GD-02, TTRDM-C03-GD-03, TTRDM-C03-GD-04, TTRDM-C03-GD-05, TTRDM-C03-GD-06, TTRDM-C03-GD-07, TTRDM-C03-GD-08, TTRDM-C03-GD-09, TTRDM-C03-GD-10, TTRDM-C03-GD-11, TTRDM-C03-GD-12, TTRDM-C03-GD-13, TTRDM-C03-GD-14, TTRDM-C03-GD-15, TTRDM-C03-GD-16, TTRDM-C03-GD-17, TTRDM-C03-GD-18, TTRDM-C03-GD-19, TTRDM-C03-GD-20, TTRDM-C03-GD-21, TTRDM-C03-GD-22, TTRDM-C03-GD-23, TTRDM-C03-GD-24, TTRDM-C03-GD-25, TTRDM-C03-GD-26, TTRDM-C03-GD-27, TTRDM-C03-GD-28, TTRDM-C03-GD-29, TTRDM-C03-GD-30, TTRDM-C03-GD-31, TTRDM-C03-GD-32_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4, TTRDM-C03-T5_
