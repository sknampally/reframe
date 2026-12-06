# Implementation plan: Browse and filter the transaction type list (TTRDM-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 4 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.

- [ ] 1. TTRDM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022, TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032, TTRDM-REQ-F-033_
- [ ] 2. TTRDM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-013, TTRDM-REQ-F-016, TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-030_
  - _Rules: TTRDM-BR-015, TTRDM-BR-016, TTRDM-BR-019, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-035, TTRDM-BR-036_
  - _After: TTRDM-C02-T1_
- [ ] 3. TTRDM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-015, TTRDM-REQ-F-022, TTRDM-REQ-F-029, TTRDM-REQ-F-011, TTRDM-REQ-F-014, TTRDM-REQ-F-021, TTRDM-REQ-F-031, TTRDM-REQ-F-032, TTRDM-REQ-F-033_
  - _Rules: TTRDM-BR-013, TTRDM-BR-017, TTRDM-BR-018, TTRDM-BR-025, TTRDM-BR-026, TTRDM-BR-034, TTRDM-BR-037, TTRDM-BR-038, TTRDM-BR-039_
  - _After: TTRDM-C02-T1_
- [ ] 4. TTRDM-C02-T4 [api] Build the services behind the screens
  - TTRDM-BR-014: The page query returns the matching types ordered by code with the page number (starting at 1) and the first code of the page; the client keeps that first code as the anchor for redisplaying the same page and for paging backward (keyset pagination, not offsets).
  - TTRDM-BR-020: Fetch one row more than the page size (8 for a page of 7) so the service can tell whether a next page exists and where it starts, and return a hasNext flag instead of the client reading on until the data runs out.
  - _Requirements: TTRDM-REQ-F-012_
  - _Rules: TTRDM-BR-014_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3_
- [ ] 5. TTRDM-C02-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - page "Transaction types"
  - form "Filter"
  - text "Type code": If supplied, 2 digits: 'TYPE CODE FILTER,IF SUPPLIED MUST BE A 2 DIGIT NUMBER'.
  - button "Apply filter": When no type matches, the filters are marked and the page says no records were found — change the filter.
  - table "Transaction types": Next is disabled on the last page with a note that there are no more pages.
  - message "Page message"
  - _Requirements: TTRDM-REQ-F-011, TTRDM-REQ-F-013, TTRDM-REQ-F-018, TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-033, TTRDM-REQ-F-017, TTRDM-REQ-F-019, TTRDM-REQ-F-020_
  - _Rules: TTRDM-BR-013, TTRDM-BR-015, TTRDM-BR-016, TTRDM-BR-020, TTRDM-BR-021, TTRDM-BR-022, TTRDM-BR-023, TTRDM-BR-024, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-039_
  - _After: TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4_
- [ ] 6. TTRDM-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 40 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C02.json: 44 cases, 24 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022, TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032, TTRDM-REQ-F-033_
  - _Criteria: TTRDM-C02-AC-01, TTRDM-C02-AC-02, TTRDM-C02-AC-03, TTRDM-C02-AC-04, TTRDM-C02-AC-05, TTRDM-C02-AC-06, TTRDM-C02-AC-07, TTRDM-C02-AC-08, TTRDM-C02-AC-09, TTRDM-C02-AC-10, TTRDM-C02-AC-11, TTRDM-C02-AC-12, TTRDM-C02-AC-13, TTRDM-C02-AC-14, TTRDM-C02-AC-15, TTRDM-C02-AC-16, TTRDM-C02-AC-17, TTRDM-C02-AC-18, TTRDM-C02-AC-19, TTRDM-C02-AC-20, TTRDM-C02-AC-21, TTRDM-C02-AC-22, TTRDM-C02-AC-23, TTRDM-C02-AC-24, TTRDM-C02-AC-25, TTRDM-C02-AC-26, TTRDM-C02-AC-27, TTRDM-C02-AC-28, TTRDM-C02-AC-29, TTRDM-C02-AC-30, TTRDM-C02-AC-31, TTRDM-C02-AC-32, TTRDM-C02-AC-33, TTRDM-C02-AC-34, TTRDM-C02-AC-35, TTRDM-C02-AC-36, TTRDM-C02-AC-37, TTRDM-C02-AC-38, TTRDM-C02-AC-39, TTRDM-C02-AC-40_
  - _Golden cases: TTRDM-C02-GD-01, TTRDM-C02-GD-02, TTRDM-C02-GD-03, TTRDM-C02-GD-04, TTRDM-C02-GD-05, TTRDM-C02-GD-06, TTRDM-C02-GD-07, TTRDM-C02-GD-08, TTRDM-C02-GD-09, TTRDM-C02-GD-10, TTRDM-C02-GD-11, TTRDM-C02-GD-12, TTRDM-C02-GD-13, TTRDM-C02-GD-14, TTRDM-C02-GD-15, TTRDM-C02-GD-16, TTRDM-C02-GD-17, TTRDM-C02-GD-18, TTRDM-C02-GD-19, TTRDM-C02-GD-20, TTRDM-C02-GD-21, TTRDM-C02-GD-22, TTRDM-C02-GD-23, TTRDM-C02-GD-24, TTRDM-C02-GD-25, TTRDM-C02-GD-26, TTRDM-C02-GD-27, TTRDM-C02-GD-28, TTRDM-C02-GD-29, TTRDM-C02-GD-30, TTRDM-C02-GD-31, TTRDM-C02-GD-32, TTRDM-C02-GD-33, TTRDM-C02-GD-34, TTRDM-C02-GD-35, TTRDM-C02-GD-36, TTRDM-C02-GD-37, TTRDM-C02-GD-38, TTRDM-C02-GD-39, TTRDM-C02-GD-40, TTRDM-C02-GD-41, TTRDM-C02-GD-42, TTRDM-C02-GD-43, TTRDM-C02-GD-44_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4, TTRDM-C02-T5_
