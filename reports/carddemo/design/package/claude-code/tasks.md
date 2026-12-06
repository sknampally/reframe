# Tasks

Build the capabilities in the order of replacement below, from their risk and what they touch (P4-12). Each task names its role and the IDs it implements.

## APPA-C21 Enter and check the account to view (draft)

**Order of replacement:** 1 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] APPA-C21-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125, APPA-REQ-F-126_
- [ ] APPA-C21-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123_
  - _Rules: APPA-BR-154, APPA-BR-155, APPA-BR-156, APPA-BR-157_
  - _After: APPA-C21-T1_
- [ ] APPA-C21-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-124, APPA-REQ-F-125_
  - _Rules: APPA-BR-158, APPA-BR-159_
  - _After: APPA-C21-T1_
- [ ] APPA-C21-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125_
  - _Rules: APPA-BR-154, APPA-BR-155, APPA-BR-156, APPA-BR-157, APPA-BR-158, APPA-BR-159_
  - _After: APPA-C21-T1, APPA-C21-T2, APPA-C21-T3_
- [ ] APPA-C21-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - search "Account number": Blank: 'No input received'; not 11 digits or all zeros: 'Account Filter must be a non-zero 11 digit number'
  - button "Show account"
  - message "Prompt"
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125, APPA-REQ-F-126_
  - _Rules: APPA-BR-154, APPA-BR-155, APPA-BR-156, APPA-BR-157, APPA-BR-158, APPA-BR-159, APPA-BR-160_
  - _After: APPA-C21-T2, APPA-C21-T3, APPA-C21-T4_
- [ ] APPA-C21-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C21.json: 9 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-121, APPA-REQ-F-122, APPA-REQ-F-123, APPA-REQ-F-124, APPA-REQ-F-125, APPA-REQ-F-126_
  - _Criteria: APPA-C21-AC-01, APPA-C21-AC-02, APPA-C21-AC-03, APPA-C21-AC-04, APPA-C21-AC-05, APPA-C21-AC-06, APPA-C21-AC-07, APPA-C21-AC-08, APPA-C21-AC-09, APPA-C21-AC-10, APPA-C21-AC-11, APPA-C21-AC-12, APPA-C21-AC-13_
  - _Golden cases: APPA-C21-GD-01, APPA-C21-GD-02, APPA-C21-GD-03, APPA-C21-GD-04, APPA-C21-GD-05, APPA-C21-GD-06, APPA-C21-GD-07, APPA-C21-GD-08, APPA-C21-GD-09_
  - _After: APPA-C21-T1, APPA-C21-T2, APPA-C21-T3, APPA-C21-T4, APPA-C21-T5_

## DTRB-C03 Control the report by its date range (draft)

**Order of replacement:** 2 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share CVACT03Y.

- [ ] DTRB-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA03Y, CVTRA04Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: CVTRA07Y.
  - _Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-012, DTRB-REQ-F-013, DTRB-REQ-F-014_
- [ ] DTRB-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-013, DTRB-REQ-F-014_
  - _Rules: DTRB-BR-009, DTRB-BR-010, DTRB-BR-012, DTRB-BR-013_
  - _After: DTRB-C03-T1_
- [ ] DTRB-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTRB-REQ-F-012_
  - _Rules: DTRB-BR-011_
  - _After: DTRB-C03-T1_
- [ ] DTRB-C03-T4 [api] Build the scheduled job
  - Build the scheduled job: CBTRN03C in the legacy source.
  - _Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-012, DTRB-REQ-F-013, DTRB-REQ-F-014_
  - _Rules: DTRB-BR-009, DTRB-BR-010, DTRB-BR-011, DTRB-BR-012, DTRB-BR-013_
  - _After: DTRB-C03-T1, DTRB-C03-T2, DTRB-C03-T3_
- [ ] DTRB-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C03.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTRB-REQ-F-010, DTRB-REQ-F-011, DTRB-REQ-F-012, DTRB-REQ-F-013, DTRB-REQ-F-014_
  - _Criteria: DTRB-C03-AC-01, DTRB-C03-AC-02, DTRB-C03-AC-03, DTRB-C03-AC-04, DTRB-C03-AC-05, DTRB-C03-AC-06_
  - _Golden cases: DTRB-C03-GD-01, DTRB-C03-GD-02, DTRB-C03-GD-03, DTRB-C03-GD-04, DTRB-C03-GD-05, DTRB-C03-GD-06_
  - _After: DTRB-C03-T1, DTRB-C03-T2, DTRB-C03-T3, DTRB-C03-T4_

## OTEI-C03 Select a transaction from the list (draft)

**Order of replacement:** 3 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] OTEI-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: OTEI-REQ-F-025, OTEI-REQ-F-026, OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029_
- [ ] OTEI-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-025, OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029_
  - _Rules: OTEI-BR-025, OTEI-BR-027, OTEI-BR-028, OTEI-BR-029_
  - _After: OTEI-C03-T1_
- [ ] OTEI-C03-T3 [api] Build the services behind the screens
  - OTEI-BR-026: Each submission of the list carries the selection afresh. When no row is selected the selected transaction ID is cleared, so that no earlier selection is passed on to the details screen.
  - _Requirements: OTEI-REQ-F-026_
  - _Rules: OTEI-BR-026_
  - _After: OTEI-C03-T1, OTEI-C03-T2_
- [ ] OTEI-C03-T4 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - button "View": No selection letter is typed (legacy 'Invalid selection. Valid value is S'); empty rows have no action.
  - _Requirements: OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029_
  - _Rules: OTEI-BR-027, OTEI-BR-028, OTEI-BR-029_
  - _After: OTEI-C03-T2, OTEI-C03-T3_
- [ ] OTEI-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C03.json: 9 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-025, OTEI-REQ-F-026, OTEI-REQ-F-027, OTEI-REQ-F-028, OTEI-REQ-F-029_
  - _Criteria: OTEI-C03-AC-01, OTEI-C03-AC-02, OTEI-C03-AC-03, OTEI-C03-AC-04, OTEI-C03-AC-05, OTEI-C03-AC-06_
  - _Golden cases: OTEI-C03-GD-01, OTEI-C03-GD-02, OTEI-C03-GD-03, OTEI-C03-GD-04, OTEI-C03-GD-05, OTEI-C03-GD-06, OTEI-C03-GD-07, OTEI-C03-GD-08, OTEI-C03-GD-09_
  - _After: OTEI-C03-T1, OTEI-C03-T2, OTEI-C03-T3, OTEI-C03-T4_

## TTRDM-C02 Browse and filter the transaction type list (draft)

**Order of replacement:** 4 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.

- [ ] TTRDM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022, TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032, TTRDM-REQ-F-033_
- [ ] TTRDM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-013, TTRDM-REQ-F-016, TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-030_
  - _Rules: TTRDM-BR-015, TTRDM-BR-016, TTRDM-BR-019, TTRDM-BR-027, TTRDM-BR-028, TTRDM-BR-029, TTRDM-BR-030, TTRDM-BR-031, TTRDM-BR-032, TTRDM-BR-033, TTRDM-BR-035, TTRDM-BR-036_
  - _After: TTRDM-C02-T1_
- [ ] TTRDM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-015, TTRDM-REQ-F-022, TTRDM-REQ-F-029, TTRDM-REQ-F-011, TTRDM-REQ-F-014, TTRDM-REQ-F-021, TTRDM-REQ-F-031, TTRDM-REQ-F-032, TTRDM-REQ-F-033_
  - _Rules: TTRDM-BR-013, TTRDM-BR-017, TTRDM-BR-018, TTRDM-BR-025, TTRDM-BR-026, TTRDM-BR-034, TTRDM-BR-037, TTRDM-BR-038, TTRDM-BR-039_
  - _After: TTRDM-C02-T1_
- [ ] TTRDM-C02-T4 [api] Build the services behind the screens
  - TTRDM-BR-014: The page query returns the matching types ordered by code with the page number (starting at 1) and the first code of the page; the client keeps that first code as the anchor for redisplaying the same page and for paging backward (keyset pagination, not offsets).
  - TTRDM-BR-020: Fetch one row more than the page size (8 for a page of 7) so the service can tell whether a next page exists and where it starts, and return a hasNext flag instead of the client reading on until the data runs out.
  - _Requirements: TTRDM-REQ-F-012_
  - _Rules: TTRDM-BR-014_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3_
- [ ] TTRDM-C02-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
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
- [ ] TTRDM-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 40 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C02.json: 44 cases, 24 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-011, TTRDM-REQ-F-012, TTRDM-REQ-F-013, TTRDM-REQ-F-014, TTRDM-REQ-F-015, TTRDM-REQ-F-016, TTRDM-REQ-F-017, TTRDM-REQ-F-018, TTRDM-REQ-F-019, TTRDM-REQ-F-020, TTRDM-REQ-F-021, TTRDM-REQ-F-022, TTRDM-REQ-F-023, TTRDM-REQ-F-024, TTRDM-REQ-F-025, TTRDM-REQ-F-026, TTRDM-REQ-F-027, TTRDM-REQ-F-028, TTRDM-REQ-F-029, TTRDM-REQ-F-030, TTRDM-REQ-F-031, TTRDM-REQ-F-032, TTRDM-REQ-F-033_
  - _Criteria: TTRDM-C02-AC-01, TTRDM-C02-AC-02, TTRDM-C02-AC-03, TTRDM-C02-AC-04, TTRDM-C02-AC-05, TTRDM-C02-AC-06, TTRDM-C02-AC-07, TTRDM-C02-AC-08, TTRDM-C02-AC-09, TTRDM-C02-AC-10, TTRDM-C02-AC-11, TTRDM-C02-AC-12, TTRDM-C02-AC-13, TTRDM-C02-AC-14, TTRDM-C02-AC-15, TTRDM-C02-AC-16, TTRDM-C02-AC-17, TTRDM-C02-AC-18, TTRDM-C02-AC-19, TTRDM-C02-AC-20, TTRDM-C02-AC-21, TTRDM-C02-AC-22, TTRDM-C02-AC-23, TTRDM-C02-AC-24, TTRDM-C02-AC-25, TTRDM-C02-AC-26, TTRDM-C02-AC-27, TTRDM-C02-AC-28, TTRDM-C02-AC-29, TTRDM-C02-AC-30, TTRDM-C02-AC-31, TTRDM-C02-AC-32, TTRDM-C02-AC-33, TTRDM-C02-AC-34, TTRDM-C02-AC-35, TTRDM-C02-AC-36, TTRDM-C02-AC-37, TTRDM-C02-AC-38, TTRDM-C02-AC-39, TTRDM-C02-AC-40_
  - _Golden cases: TTRDM-C02-GD-01, TTRDM-C02-GD-02, TTRDM-C02-GD-03, TTRDM-C02-GD-04, TTRDM-C02-GD-05, TTRDM-C02-GD-06, TTRDM-C02-GD-07, TTRDM-C02-GD-08, TTRDM-C02-GD-09, TTRDM-C02-GD-10, TTRDM-C02-GD-11, TTRDM-C02-GD-12, TTRDM-C02-GD-13, TTRDM-C02-GD-14, TTRDM-C02-GD-15, TTRDM-C02-GD-16, TTRDM-C02-GD-17, TTRDM-C02-GD-18, TTRDM-C02-GD-19, TTRDM-C02-GD-20, TTRDM-C02-GD-21, TTRDM-C02-GD-22, TTRDM-C02-GD-23, TTRDM-C02-GD-24, TTRDM-C02-GD-25, TTRDM-C02-GD-26, TTRDM-C02-GD-27, TTRDM-C02-GD-28, TTRDM-C02-GD-29, TTRDM-C02-GD-30, TTRDM-C02-GD-31, TTRDM-C02-GD-32, TTRDM-C02-GD-33, TTRDM-C02-GD-34, TTRDM-C02-GD-35, TTRDM-C02-GD-36, TTRDM-C02-GD-37, TTRDM-C02-GD-38, TTRDM-C02-GD-39, TTRDM-C02-GD-40, TTRDM-C02-GD-41, TTRDM-C02-GD-42, TTRDM-C02-GD-43, TTRDM-C02-GD-44_
  - _After: TTRDM-C02-T1, TTRDM-C02-T2, TTRDM-C02-T3, TTRDM-C02-T4, TTRDM-C02-T5_

## TTRDM-C04 Browse and filter the transaction type list (draft)

**Order of replacement:** 5 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.

- [ ] TTRDM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061_
- [ ] TTRDM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055_
  - _Rules: TTRDM-BR-061, TTRDM-BR-062, TTRDM-BR-063_
  - _After: TTRDM-C04-T1_
- [ ] TTRDM-C04-T3 [api] Build the services behind the screens
  - TTRDM-BR-066: The previous-page query selects matching codes below the current page's first code in descending order with a limit of 7, then reverses the result so the page is shown in ascending code order.
  - _Requirements: TTRDM-REQ-F-058_
  - _Rules: TTRDM-BR-066_
  - _After: TTRDM-C04-T1, TTRDM-C04-T2_
- [ ] TTRDM-C04-T4 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - text "Description contains"
  - table "Transaction types": Next is disabled on the last page with a note that there are no more pages.
  - button "Add transaction type"
  - link "Back to main navigation"
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-057, TTRDM-REQ-F-060, TTRDM-REQ-F-061, TTRDM-REQ-F-056, TTRDM-REQ-F-059_
  - _Rules: TTRDM-BR-061, TTRDM-BR-064, TTRDM-BR-065, TTRDM-BR-067, TTRDM-BR-068, TTRDM-BR-069_
  - _After: TTRDM-C04-T2, TTRDM-C04-T3_
- [ ] TTRDM-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C04.json: 4 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-053, TTRDM-REQ-F-054, TTRDM-REQ-F-055, TTRDM-REQ-F-056, TTRDM-REQ-F-057, TTRDM-REQ-F-058, TTRDM-REQ-F-059, TTRDM-REQ-F-060, TTRDM-REQ-F-061_
  - _Criteria: TTRDM-C04-AC-01, TTRDM-C04-AC-02, TTRDM-C04-AC-03, TTRDM-C04-AC-04, TTRDM-C04-AC-05, TTRDM-C04-AC-06, TTRDM-C04-AC-07, TTRDM-C04-AC-08, TTRDM-C04-AC-09_
  - _Golden cases: TTRDM-C04-GD-01, TTRDM-C04-GD-02, TTRDM-C04-GD-03, TTRDM-C04-GD-04_
  - _After: TTRDM-C04-T1, TTRDM-C04-T2, TTRDM-C04-T3, TTRDM-C04-T4_

## TTRDM-C07 Look up a transaction type for maintenance (draft)

**Order of replacement:** 6 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
- [ ] TTRDM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: TTRDM-BR-095.
  - _Requirements: TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-086, TTRDM-REQ-F-088, TTRDM-REQ-F-087_
  - _Rules: TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092, TTRDM-BR-094, TTRDM-BR-095, TTRDM-BR-096, TTRDM-BR-097_
  - _After: TTRDM-C07-T1_
- [ ] TTRDM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-085, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-085, TTRDM-BR-093, TTRDM-BR-099, TTRDM-BR-100, TTRDM-BR-101_
  - _After: TTRDM-C07-T1_
- [ ] TTRDM-C07-T4 [api] Build the services behind the screens
  - TTRDM-BR-088: Normalise input at the API boundary: trim the code and description, and map '*' or blank to absent before validation, shared with the list screen's normalisation.
  - TTRDM-BR-098: When a not-found code is resubmitted unchanged, the service keeps the code and description held from the previous request instead of re-reading them from the form; with a stateless API this just means the request carries the same code and the lookup is repeated.
  - _Requirements: TTRDM-REQ-F-080, TTRDM-REQ-F-089_
  - _Rules: TTRDM-BR-088, TTRDM-BR-098_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2, TTRDM-C07-T3_
- [ ] TTRDM-C07-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - page "Transaction type"
  - text "Type code": Required: 'Tran Type code must be supplied.' Digits only: 'Tran Type code must be numeric.' Not zero: 'Tran Type code must not be zero.'
  - button "Cancel"
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-079, TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-078_
  - _Rules: TTRDM-BR-083, TTRDM-BR-084, TTRDM-BR-086, TTRDM-BR-087, TTRDM-BR-089, TTRDM-BR-090, TTRDM-BR-091, TTRDM-BR-092_
  - _After: TTRDM-C07-T2, TTRDM-C07-T3, TTRDM-C07-T4_
- [ ] TTRDM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C07.json: 17 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-075, TTRDM-REQ-F-076, TTRDM-REQ-F-077, TTRDM-REQ-F-078, TTRDM-REQ-F-079, TTRDM-REQ-F-080, TTRDM-REQ-F-081, TTRDM-REQ-F-082, TTRDM-REQ-F-083, TTRDM-REQ-F-084, TTRDM-REQ-F-085, TTRDM-REQ-F-086, TTRDM-REQ-F-087, TTRDM-REQ-F-088, TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092_
  - _Criteria: TTRDM-C07-AC-01, TTRDM-C07-AC-02, TTRDM-C07-AC-03, TTRDM-C07-AC-04, TTRDM-C07-AC-05, TTRDM-C07-AC-06, TTRDM-C07-AC-07, TTRDM-C07-AC-08, TTRDM-C07-AC-09, TTRDM-C07-AC-10, TTRDM-C07-AC-11, TTRDM-C07-AC-12, TTRDM-C07-AC-13, TTRDM-C07-AC-14, TTRDM-C07-AC-15, TTRDM-C07-AC-16, TTRDM-C07-AC-17, TTRDM-C07-AC-18, TTRDM-C07-AC-19, TTRDM-C07-AC-20_
  - _Golden cases: TTRDM-C07-GD-01, TTRDM-C07-GD-02, TTRDM-C07-GD-03, TTRDM-C07-GD-04, TTRDM-C07-GD-05, TTRDM-C07-GD-06, TTRDM-C07-GD-07, TTRDM-C07-GD-08, TTRDM-C07-GD-09, TTRDM-C07-GD-10, TTRDM-C07-GD-11, TTRDM-C07-GD-12, TTRDM-C07-GD-13, TTRDM-C07-GD-14, TTRDM-C07-GD-15, TTRDM-C07-GD-16, TTRDM-C07-GD-17_
  - _After: TTRDM-C07-T1, TTRDM-C07-T2, TTRDM-C07-T3, TTRDM-C07-T4, TTRDM-C07-T5_

## TTRDM-C09 Look up a transaction type (draft)

**Order of replacement:** 7 of 152, read-only. Read-only, so first: it touches reporting only; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111_
- [ ] TTRDM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109_
  - _Rules: TTRDM-BR-121, TTRDM-BR-122_
  - _After: TTRDM-C09-T1_
- [ ] TTRDM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-110_
  - _Rules: TTRDM-BR-123_
  - _After: TTRDM-C09-T1_
- [ ] TTRDM-C09-T4 [api] Build the services behind the screens
  - TTRDM-BR-124: A keyed lookup by type code; the response carries the stored code and description as the original values (cleared when not found), which the client sends back with later edits so the service can detect changes.
  - _Requirements: TTRDM-REQ-F-111_
  - _Rules: TTRDM-BR-124_
  - _After: TTRDM-C09-T1, TTRDM-C09-T2, TTRDM-C09-T3_
- [ ] TTRDM-C09-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Find": Unknown code: 'No record found for this key in database'; the page then offers to add it.
  - _Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109_
  - _Rules: TTRDM-BR-121, TTRDM-BR-122_
  - _After: TTRDM-C09-T2, TTRDM-C09-T3, TTRDM-C09-T4_
- [ ] TTRDM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C09.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-108, TTRDM-REQ-F-109, TTRDM-REQ-F-110, TTRDM-REQ-F-111_
  - _Criteria: TTRDM-C09-AC-01, TTRDM-C09-AC-02, TTRDM-C09-AC-03, TTRDM-C09-AC-04, TTRDM-C09-AC-05_
  - _Golden cases: TTRDM-C09-GD-01, TTRDM-C09-GD-02, TTRDM-C09-GD-03, TTRDM-C09-GD-04_
  - _After: TTRDM-C09-T1, TTRDM-C09-T2, TTRDM-C09-T3, TTRDM-C09-T4, TTRDM-C09-T5_

## TTRDM-C12 Cancel pending work and restart (draft)

**Order of replacement:** 8 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-131, TTRDM-REQ-F-132_
- [ ] TTRDM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-129, TTRDM-REQ-F-131_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142, TTRDM-BR-145_
  - _After: TTRDM-C12-T1_
- [ ] TTRDM-C12-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-129, TTRDM-REQ-F-131_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142, TTRDM-BR-145_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2_
- [ ] TTRDM-C12-T4 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Find": Unknown code: 'No record found for this key in database'; the page then offers to add it.
  - button "Cancel"
  - message "Page message": Only the actions enabled for the current step work; any other key processes nothing and the page says 'Invalid key pressed'.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-128, TTRDM-REQ-F-132_
  - _Rules: TTRDM-BR-140, TTRDM-BR-141, TTRDM-BR-142, TTRDM-BR-143, TTRDM-BR-144, TTRDM-BR-146_
  - _After: TTRDM-C12-T2, TTRDM-C12-T3_
- [ ] TTRDM-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C12.json: 10 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-126, TTRDM-REQ-F-127, TTRDM-REQ-F-128, TTRDM-REQ-F-129, TTRDM-REQ-F-130, TTRDM-REQ-F-131, TTRDM-REQ-F-132_
  - _Criteria: TTRDM-C12-AC-01, TTRDM-C12-AC-02, TTRDM-C12-AC-03, TTRDM-C12-AC-04, TTRDM-C12-AC-05, TTRDM-C12-AC-06, TTRDM-C12-AC-07_
  - _Golden cases: TTRDM-C12-GD-01, TTRDM-C12-GD-02, TTRDM-C12-GD-03, TTRDM-C12-GD-04, TTRDM-C12-GD-05, TTRDM-C12-GD-06, TTRDM-C12-GD-07, TTRDM-C12-GD-08, TTRDM-C12-GD-09, TTRDM-C12-GD-10_
  - _After: TTRDM-C12-T1, TTRDM-C12-T2, TTRDM-C12-T3, TTRDM-C12-T4_

## TTRDM-C13 Allow only the keys valid at each step (draft)

**Order of replacement:** 9 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk. Follows Enter and check the account to view: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-F-136_
- [ ] TTRDM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149_
  - _After: TTRDM-C13-T1_
- [ ] TTRDM-C13-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2_
- [ ] TTRDM-C13-T4 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Save"
  - button "Delete"
  - button "Cancel"
  - link "Back to transaction types"
  - message "Page message": Only the actions enabled for the current step work; any other key processes nothing and the page says 'Invalid key pressed'.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-F-136_
  - _Rules: TTRDM-BR-147, TTRDM-BR-148, TTRDM-BR-149, TTRDM-BR-150_
  - _After: TTRDM-C13-T2, TTRDM-C13-T3_
- [ ] TTRDM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C13.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-F-136_
  - _Criteria: TTRDM-C13-AC-01, TTRDM-C13-AC-02, TTRDM-C13-AC-03_
  - _Golden cases: TTRDM-C13-GD-01, TTRDM-C13-GD-02, TTRDM-C13-GD-03, TTRDM-C13-GD-04, TTRDM-C13-GD-05, TTRDM-C13-GD-06, TTRDM-C13-GD-07, TTRDM-C13-GD-08, TTRDM-C13-GD-09, TTRDM-C13-GD-10_
  - _After: TTRDM-C13-T1, TTRDM-C13-T2, TTRDM-C13-T3, TTRDM-C13-T4_

## APPA-C28 Validate dates against a format mask (draft)

**Order of replacement:** 10 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] APPA-C28-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-165, APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170, APPA-REQ-F-171_
  - _Rules: APPA-BR-208, APPA-BR-209, APPA-BR-210, APPA-BR-211, APPA-BR-212, APPA-BR-213, APPA-BR-214, APPA-BR-215, APPA-BR-216, APPA-BR-217, APPA-BR-218, APPA-BR-219_
- [ ] APPA-C28-T2 [api] Build the services behind the screens
  - APPA-BR-206: Provide one shared date-validation function that takes a date and a format, starts each call with an empty result, and returns a structured result (severity, message number, result text, date tested, format used) that the screens can read field by field; a standard date library replaces the system date service, and the fixed 80-character message layout is not needed.
  - APPA-BR-207: Expose the severity as the function's outcome (for example a status value in the result) so callers can tell valid from invalid without parsing the text; no separate program return code is needed.
  - _Requirements: APPA-REQ-F-164_
  - _Rules: APPA-BR-207_
  - _After: APPA-C28-T1_
- [ ] APPA-C28-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - date "Open Date": 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - _Requirements: APPA-REQ-F-163, APPA-REQ-F-164, APPA-REQ-F-165, APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170, APPA-REQ-F-171_
  - _Rules: APPA-BR-205, APPA-BR-206, APPA-BR-207, APPA-BR-208, APPA-BR-209, APPA-BR-210, APPA-BR-211, APPA-BR-212, APPA-BR-213, APPA-BR-214, APPA-BR-215, APPA-BR-216, APPA-BR-217, APPA-BR-218, APPA-BR-219_
  - _After: APPA-C28-T1, APPA-C28-T2_
- [ ] APPA-C28-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C28.json: 16 cases, 10 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-163, APPA-REQ-F-164, APPA-REQ-F-165, APPA-REQ-F-166, APPA-REQ-F-167, APPA-REQ-F-168, APPA-REQ-F-169, APPA-REQ-F-170, APPA-REQ-F-171_
  - _Criteria: APPA-C28-AC-01, APPA-C28-AC-02, APPA-C28-AC-03, APPA-C28-AC-04, APPA-C28-AC-05, APPA-C28-AC-06, APPA-C28-AC-07, APPA-C28-AC-08, APPA-C28-AC-09, APPA-C28-AC-10_
  - _Golden cases: APPA-C28-GD-01, APPA-C28-GD-02, APPA-C28-GD-03, APPA-C28-GD-04, APPA-C28-GD-05, APPA-C28-GD-06, APPA-C28-GD-07, APPA-C28-GD-08, APPA-C28-GD-09, APPA-C28-GD-10, APPA-C28-GD-11, APPA-C28-GD-12, APPA-C28-GD-13, APPA-C28-GD-14, APPA-C28-GD-15, APPA-C28-GD-16_
  - _After: APPA-C28-T1, APPA-C28-T2, APPA-C28-T3_

## SOAA-C04 Date validation service (draft)

**Order of replacement:** 11 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] SOAA-C04-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-F-048, SOAA-REQ-F-049, SOAA-REQ-F-055_
  - _Rules: SOAA-BR-049, SOAA-BR-050, SOAA-BR-056_
- [ ] SOAA-C04-T2 [api] Build the service
  - SOAA-BR-046: A stateless date-validation function or library: given a date string and a format (for example 'YYYY-MM-DD'), it parses the date with the platform's calendar library and builds a new result on every call, keeping nothing between calls.
  - SOAA-BR-048: Return the severity as a structured value next to the message, for example a valid flag or result code where zero means valid, so callers test that value instead of parsing the text.
  - _Requirements: SOAA-REQ-F-045, SOAA-REQ-F-047, SOAA-REQ-F-046, SOAA-REQ-F-050, SOAA-REQ-F-051, SOAA-REQ-F-052, SOAA-REQ-F-053, SOAA-REQ-F-054_
  - _Rules: SOAA-BR-046, SOAA-BR-048_
  - _After: SOAA-C04-T1_
- [ ] SOAA-C04-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C04.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-045, SOAA-REQ-F-046, SOAA-REQ-F-047, SOAA-REQ-F-048, SOAA-REQ-F-049, SOAA-REQ-F-050, SOAA-REQ-F-051, SOAA-REQ-F-052, SOAA-REQ-F-053, SOAA-REQ-F-054, SOAA-REQ-F-055_
  - _Criteria: SOAA-C04-AC-01, SOAA-C04-AC-02, SOAA-C04-AC-03, SOAA-C04-AC-04, SOAA-C04-AC-05, SOAA-C04-AC-06, SOAA-C04-AC-07, SOAA-C04-AC-08, SOAA-C04-AC-09, SOAA-C04-AC-10, SOAA-C04-AC-11, SOAA-C04-AC-12, SOAA-C04-AC-13_
  - _Golden cases: SOAA-C04-GD-01, SOAA-C04-GD-02, SOAA-C04-GD-03, SOAA-C04-GD-04, SOAA-C04-GD-05, SOAA-C04-GD-06, SOAA-C04-GD-07, SOAA-C04-GD-08, SOAA-C04-GD-09_
  - _After: SOAA-C04-T1, SOAA-C04-T2_

## SOAA-C06 Back up and replicate the FTP test file (draft)

**Order of replacement:** 12 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] SOAA-C06-T1 [api] Build the scheduled job
  - SOAA-BR-061: A scheduled copy of the FTP test data into its existing backup location (for example an object-storage copy or a snapshot). It must read without exclusive locks, so other jobs can keep reading and writing both.
  - SOAA-BR-062: A scheduled step that runs after the backup and copies it into the existing internal-reader copy location, also without exclusive locks.
  - _Requirements: SOAA-REQ-F-059, SOAA-REQ-N-003, SOAA-REQ-F-060, SOAA-REQ-N-004_
  - _Rules: SOAA-BR-061, SOAA-BR-062_
- [ ] SOAA-C06-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: SOAA-REQ-F-059, SOAA-REQ-N-003, SOAA-REQ-F-060, SOAA-REQ-N-004_
  - _Criteria: SOAA-C06-AC-01, SOAA-C06-AC-02, SOAA-C06-AC-03, SOAA-C06-AC-04_
  - _After: SOAA-C06-T1_

## ASGD-C05 Run statement production and write the statement reports (draft)

**Order of replacement:** 13 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] ASGD-C05-T1 [api] Build the scheduled job
  - ASGD-BR-033: A scheduled job step that starts statement generation only after the preparation steps report success, reading transactions by card, card cross-references, accounts and customers.
  - ASGD-BR-034: Write the text and HTML statement outputs to new files or objects per run, published atomically on success and removed on failure; the 80- and 100-byte record lengths need not be kept.
  - _Requirements: ASGD-REQ-F-029, ASGD-REQ-F-030_
  - _Rules: ASGD-BR-033, ASGD-BR-034_
- [ ] ASGD-C05-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: ASGD-REQ-F-029, ASGD-REQ-F-030_
  - _Criteria: ASGD-C05-AC-01, ASGD-C05-AC-02, ASGD-C05-AC-03, ASGD-C05-AC-04_
  - _After: ASGD-C05-T1_

## ASGD-C06 Publish statements as PDF (draft)

**Order of replacement:** 14 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] ASGD-C06-T1 [api] Build the scheduled job
  - ASGD-BR-035: A scheduled job triggered by completion of the statement creation job; the conversion step runs unconditionally.
  - ASGD-BR-036: A text-to-PDF conversion (any PDF library) reading the text statement output in shared, read-only mode and writing a PDF alongside it, in place of the TXT2PDF routine.
  - _Requirements: ASGD-REQ-F-031, ASGD-REQ-F-032_
  - _Rules: ASGD-BR-035, ASGD-BR-036_
- [ ] ASGD-C06-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: ASGD-REQ-F-031, ASGD-REQ-F-032_
  - _Criteria: ASGD-C06-AC-01, ASGD-C06-AC-02_
  - _After: ASGD-C06-T1_

## CAPAM-C06 Answer system date and time inquiries over the message queue (draft)

**Order of replacement:** 15 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] CAPAM-C06-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-057.
  - _Requirements: CAPAM-REQ-F-052, CAPAM-REQ-N-005, CAPAM-REQ-F-053_
  - _Rules: CAPAM-BR-054, CAPAM-BR-055, CAPAM-BR-057, CAPAM-BR-059_
- [ ] CAPAM-C06-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-046, CAPAM-REQ-F-048, CAPAM-REQ-F-049, CAPAM-REQ-F-051, CAPAM-REQ-F-054, CAPAM-REQ-F-055_
  - _Rules: CAPAM-BR-048, CAPAM-BR-050, CAPAM-BR-051, CAPAM-BR-053, CAPAM-BR-058, CAPAM-BR-060_
- [ ] CAPAM-C06-T3 [api] Build the services behind the screens
  - CAPAM-BR-049: The service is started for a named request queue (by a queue trigger or a listener's configuration) and always replies to 'CARD.DEMO.REPLY.DATE'.
  - CAPAM-BR-052: A message consumer with a 5-second receive timeout that handles one request per transaction, commits after each, and ends when the timeout passes with no message.
  - CAPAM-BR-056: The reply message contract: 1000-character text in the queue manager's character set, sent in the consuming transaction to 'CARD.DEMO.REPLY.DATE', with the request's message and correlation ids copied.
  - _Requirements: CAPAM-REQ-F-047, CAPAM-REQ-F-050, CAPAM-REQ-N-004_
  - _Rules: CAPAM-BR-049, CAPAM-BR-052, CAPAM-BR-056_
  - _After: CAPAM-C06-T1, CAPAM-C06-T2_
- [ ] CAPAM-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C06.json: 8 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-046, CAPAM-REQ-F-047, CAPAM-REQ-F-048, CAPAM-REQ-F-049, CAPAM-REQ-F-050, CAPAM-REQ-F-051, CAPAM-REQ-F-052, CAPAM-REQ-N-004, CAPAM-REQ-F-053, CAPAM-REQ-F-054, CAPAM-REQ-N-005, CAPAM-REQ-F-055_
  - _Criteria: CAPAM-C06-AC-01, CAPAM-C06-AC-02, CAPAM-C06-AC-03, CAPAM-C06-AC-04, CAPAM-C06-AC-05, CAPAM-C06-AC-06, CAPAM-C06-AC-07, CAPAM-C06-AC-08, CAPAM-C06-AC-09, CAPAM-C06-AC-10, CAPAM-C06-AC-11, CAPAM-C06-AC-12, CAPAM-C06-AC-13_
  - _Golden cases: CAPAM-C06-GD-01, CAPAM-C06-GD-02, CAPAM-C06-GD-03, CAPAM-C06-GD-04, CAPAM-C06-GD-05, CAPAM-C06-GD-06, CAPAM-C06-GD-07, CAPAM-C06-GD-08_
  - _After: CAPAM-C06-T1, CAPAM-C06-T2, CAPAM-C06-T3_

## OTEI-C09 Validate a date (draft)

**Order of replacement:** 16 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] OTEI-C09-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: OTEI-BR-093.
  - _Requirements: OTEI-REQ-F-092, OTEI-REQ-F-094, OTEI-REQ-F-095, OTEI-REQ-F-096, OTEI-REQ-F-097, OTEI-REQ-F-098, OTEI-REQ-F-099, OTEI-REQ-F-093_
  - _Rules: OTEI-BR-092, OTEI-BR-093, OTEI-BR-094, OTEI-BR-095, OTEI-BR-096, OTEI-BR-097, OTEI-BR-098, OTEI-BR-099_
- [ ] OTEI-C09-T2 [api] Build the services behind the screens
  - OTEI-BR-089: A stateless date check (a shared library function or small internal service) that takes a 10-character date and a 10-character format, checks it with a standard calendar library, and builds a new result every call. It keeps the legacy message numbers (2507, 2513, 2517, 2518, 2520, 2521) so callers can still accept 2513 as described in the add-transaction checks.
  - OTEI-BR-091: Return the severity as a typed result field (zero meaning valid) next to the message, so callers decide on the code rather than by parsing the text.
  - _Requirements: OTEI-REQ-F-089, OTEI-REQ-F-091, OTEI-REQ-F-090_
  - _Rules: OTEI-BR-089, OTEI-BR-091_
  - _After: OTEI-C09-T1_
- [ ] OTEI-C09-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C09.json: 11 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-089, OTEI-REQ-F-090, OTEI-REQ-F-091, OTEI-REQ-F-092, OTEI-REQ-F-093, OTEI-REQ-F-094, OTEI-REQ-F-095, OTEI-REQ-F-096, OTEI-REQ-F-097, OTEI-REQ-F-098, OTEI-REQ-F-099_
  - _Criteria: OTEI-C09-AC-01, OTEI-C09-AC-02, OTEI-C09-AC-03, OTEI-C09-AC-04, OTEI-C09-AC-05, OTEI-C09-AC-06, OTEI-C09-AC-07, OTEI-C09-AC-08, OTEI-C09-AC-09, OTEI-C09-AC-10, OTEI-C09-AC-11, OTEI-C09-AC-12, OTEI-C09-AC-13_
  - _Golden cases: OTEI-C09-GD-01, OTEI-C09-GD-02, OTEI-C09-GD-03, OTEI-C09-GD-04, OTEI-C09-GD-05, OTEI-C09-GD-06, OTEI-C09-GD-07, OTEI-C09-GD-08, OTEI-C09-GD-09, OTEI-C09-GD-10, OTEI-C09-GD-11_
  - _After: OTEI-C09-T1, OTEI-C09-T2_

## UP-C01 Build a screen map (draft)

**Order of replacement:** 17 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C01-T1 [api] Build the scheduled job
  - UP-BR-001: A build step parameterised by screen name (the legacy sample uses the placeholder 'CICSMAP'); in the new application this is part of the front-end build pipeline, run per screen, not a scheduled business job.
  - UP-BR-002: Compiling the screen definition into its rendered form is ordinary UI build tooling; no intermediate artefact needs to be kept.
  - UP-BR-003: Publishing the built screen under its name into the deployable application bundle; temporary build outputs are discarded afterwards.
  - UP-BR-004: Generate the screen's field model (a shared typed view-model or schema) from the same definition the screen is built from, so the UI and back end share one contract.
  - _Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003, UP-REQ-F-004_
  - _Rules: UP-BR-001, UP-BR-002, UP-BR-003, UP-BR-004_
- [ ] UP-C01-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003, UP-REQ-F-004_
  - _Criteria: UP-C01-AC-01, UP-C01-AC-02, UP-C01-AC-03, UP-C01-AC-04_
  - _After: UP-C01-T1_

## UP-C06 Convert a date between compact and dashed formats (draft)

**Order of replacement:** 18 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C06-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: UP-REQ-F-036, UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039_
  - _Rules: UP-BR-039, UP-BR-040, UP-BR-041, UP-BR-042_
- [ ] UP-C06-T2 [api] Build the scheduled job
  - UP-BR-037: Expose the conversion as a pure function returning only the converted date; where a fixed 20-character field must be kept for compatibility, write only its leading 10 or 8 characters.
  - _Requirements: UP-REQ-F-034, UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-035_
  - _Rules: UP-BR-037_
  - _After: UP-C06-T1_
- [ ] UP-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C06.json: 7 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-032, UP-REQ-F-033, UP-REQ-F-034, UP-REQ-F-035, UP-REQ-F-036, UP-REQ-F-037, UP-REQ-F-038, UP-REQ-F-039_
  - _Criteria: UP-C06-AC-01, UP-C06-AC-02, UP-C06-AC-03, UP-C06-AC-04, UP-C06-AC-05, UP-C06-AC-06, UP-C06-AC-07, UP-C06-AC-08, UP-C06-AC-09_
  - _Golden cases: UP-C06-GD-01, UP-C06-GD-02, UP-C06-GD-03, UP-C06-GD-04, UP-C06-GD-05, UP-C06-GD-06, UP-C06-GD-07_
  - _After: UP-C06-T1, UP-C06-T2_

## UP-C07 Pause processing for a set interval (draft)

**Order of replacement:** 19 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C07-T1 [api] Build the scheduled job
  - UP-BR-043: A scheduler wait or delay step configured with a duration (the legacy input gives it as up to 8 digits of hundredths of a second); most workflow schedulers provide this natively.
  - UP-BR-044: A non-blocking sleep or timer for the given number of hundredths of a second, returning success when it elapses.
  - _Requirements: UP-REQ-F-040, UP-REQ-F-041_
  - _Rules: UP-BR-043, UP-BR-044_
- [ ] UP-C07-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-040, UP-REQ-F-041_
  - _Criteria: UP-C07-AC-01, UP-C07-AC-02, UP-C07-AC-03_
  - _After: UP-C07-T1_

## UP-C08 Set up transaction file generation groups (draft)

**Order of replacement:** 20 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C08-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-047, UP-REQ-F-048_
  - _Rules: UP-BR-050, UP-BR-051, UP-BR-052, UP-BR-053, UP-BR-054_
- [ ] UP-C08-T2 [api] Build the scheduled job
  - UP-BR-045: A retention policy on daily transaction file versions: keep the latest 5 and delete the oldest when a new one is written (e.g. versioned object storage with a lifecycle rule or dated partitions with a cleanup).
  - UP-BR-046: The same keep-latest-5 retention policy on transaction backups.
  - UP-BR-047: The same keep-latest-5 retention policy on combined transaction files.
  - UP-BR-048: The same keep-latest-5 retention policy on transaction reports.
  - UP-BR-049: The same keep-latest-5 retention policy on system transaction files.
  - _Requirements: UP-REQ-F-042, UP-REQ-F-043, UP-REQ-F-044, UP-REQ-F-045, UP-REQ-F-046_
  - _Rules: UP-BR-045, UP-BR-046, UP-BR-047, UP-BR-048, UP-BR-049_
  - _After: UP-C08-T1_
- [ ] UP-C08-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C08.json: 10 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-042, UP-REQ-F-043, UP-REQ-F-044, UP-REQ-F-045, UP-REQ-F-046, UP-REQ-F-047, UP-REQ-F-048_
  - _Criteria: UP-C08-AC-01, UP-C08-AC-02, UP-C08-AC-03, UP-C08-AC-04, UP-C08-AC-05, UP-C08-AC-06, UP-C08-AC-07, UP-C08-AC-08, UP-C08-AC-09, UP-C08-AC-10_
  - _Golden cases: UP-C08-GD-01, UP-C08-GD-02, UP-C08-GD-03, UP-C08-GD-04, UP-C08-GD-05, UP-C08-GD-06, UP-C08-GD-07, UP-C08-GD-08, UP-C08-GD-09, UP-C08-GD-10_
  - _After: UP-C08-T1, UP-C08-T2_

## UP-C09 Produce the catalog listing report (draft)

**Order of replacement:** 21 of 152, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] UP-C09-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-050_
  - _Rules: UP-BR-056_
- [ ] UP-C09-T2 [api] Build the scheduled job
  - UP-BR-055: Delete or overwrite the previous inventory report before generating a new one; in the new application this is an inventory query over the data platform's catalog or infrastructure state, written atomically.
  - _Requirements: UP-REQ-F-049_
  - _Rules: UP-BR-055_
  - _After: UP-C09-T1_
- [ ] UP-C09-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C09.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-049, UP-REQ-F-050_
  - _Criteria: UP-C09-AC-01, UP-C09-AC-02, UP-C09-AC-03_
  - _Golden cases: UP-C09-GD-01, UP-C09-GD-02_
  - _After: UP-C09-T1, UP-C09-T2_

## UP-C10 Build the transaction alternate index (draft)

**Order of replacement:** 22 of 152, read-only. Read-only, so first: it touches nothing on the list; low risk.

- [ ] UP-C10-T1 [api] Build the scheduled job
  - UP-BR-057: A non-unique database index on the transaction processed-timestamp column, maintained automatically on insert and update.
  - UP-BR-058: Programs query transactions through that index (ordered or ranged by processed timestamp); no separate access object is needed.
  - UP-BR-059: Build the index over all existing transactions as part of the schema migration and record the outcome in the migration log.
  - _Requirements: UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053_
  - _Rules: UP-BR-057, UP-BR-058, UP-BR-059_
- [ ] UP-C10-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: UP-REQ-F-051, UP-REQ-F-052, UP-REQ-F-053_
  - _Criteria: UP-C10-AC-01, UP-C10-AC-02, UP-C10-AC-03_
  - _After: UP-C10-T1_

## APPA-C06 Find the account to update (draft)

**Order of replacement:** 23 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk.

- [ ] APPA-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039_
- [ ] APPA-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039_
  - _Rules: APPA-BR-062, APPA-BR-063, APPA-BR-064, APPA-BR-065, APPA-BR-066, APPA-BR-067_
  - _After: APPA-C06-T1_
- [ ] APPA-C06-T3 [api] Build the services behind the screens
  - APPA-BR-061: Normalise blank or '*' to 'no account number'; otherwise the entered value is both the lookup key and the account number held in the update session.
  - APPA-BR-062: In the 'awaiting account' state bind only the account number from the request and reset the session's account and customer snapshot before the lookup.
  - _Requirements: APPA-REQ-F-035_
  - _Rules: APPA-BR-061_
  - _After: APPA-C06-T1, APPA-C06-T2_
- [ ] APPA-C06-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Find account"
  - search "Account number": Blank: 'No input received'; not 11 digits or zero: 'Account Number if supplied must be a 11 digit Non-Zero Number'
  - _Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039_
  - _Rules: APPA-BR-061, APPA-BR-062, APPA-BR-063, APPA-BR-064, APPA-BR-065, APPA-BR-066, APPA-BR-067_
  - _After: APPA-C06-T2, APPA-C06-T3_
- [ ] APPA-C06-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C06.json: 10 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039_
  - _Criteria: APPA-C06-AC-01, APPA-C06-AC-02, APPA-C06-AC-03, APPA-C06-AC-04, APPA-C06-AC-05, APPA-C06-AC-06, APPA-C06-AC-07, APPA-C06-AC-08, APPA-C06-AC-09_
  - _Golden cases: APPA-C06-GD-01, APPA-C06-GD-02, APPA-C06-GD-03, APPA-C06-GD-04, APPA-C06-GD-05, APPA-C06-GD-06, APPA-C06-GD-07, APPA-C06-GD-08, APPA-C06-GD-09, APPA-C06-GD-10_
  - _After: APPA-C06-T1, APPA-C06-T2, APPA-C06-T3, APPA-C06-T4_
- [ ] APPA-C06-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-035, APPA-REQ-F-036, APPA-REQ-F-037, APPA-REQ-F-038, APPA-REQ-F-039_
  - _After: APPA-C06-T1, APPA-C06-T2, APPA-C06-T3, APPA-C06-T4_

## APPA-C09 Validate account and birth dates (draft)

**Order of replacement:** 24 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
- [ ] APPA-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Rules: APPA-BR-074, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082, APPA-BR-083, APPA-BR-084, APPA-BR-085_
  - _After: APPA-C09-T1_
- [ ] APPA-C09-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Rules: APPA-BR-074, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082, APPA-BR-083, APPA-BR-084, APPA-BR-085_
  - _After: APPA-C09-T1, APPA-C09-T2_
- [ ] APPA-C09-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - date "Open Date": 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Expiry Date": 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Reissue Date": 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Rules: APPA-BR-074, APPA-BR-075, APPA-BR-076, APPA-BR-077, APPA-BR-078, APPA-BR-079, APPA-BR-080, APPA-BR-081, APPA-BR-082, APPA-BR-083, APPA-BR-084, APPA-BR-085_
  - _After: APPA-C09-T2, APPA-C09-T3_
- [ ] APPA-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C09.json: 19 cases, 18 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _Criteria: APPA-C09-AC-01, APPA-C09-AC-02, APPA-C09-AC-03, APPA-C09-AC-04, APPA-C09-AC-05, APPA-C09-AC-06, APPA-C09-AC-07, APPA-C09-AC-08, APPA-C09-AC-09, APPA-C09-AC-10, APPA-C09-AC-11, APPA-C09-AC-12, APPA-C09-AC-13, APPA-C09-AC-14_
  - _Golden cases: APPA-C09-GD-01, APPA-C09-GD-02, APPA-C09-GD-03, APPA-C09-GD-04, APPA-C09-GD-05, APPA-C09-GD-06, APPA-C09-GD-07, APPA-C09-GD-08, APPA-C09-GD-09, APPA-C09-GD-10, APPA-C09-GD-11, APPA-C09-GD-12, APPA-C09-GD-13, APPA-C09-GD-14, APPA-C09-GD-15, APPA-C09-GD-16, APPA-C09-GD-17, APPA-C09-GD-18, APPA-C09-GD-19_
  - _After: APPA-C09-T1, APPA-C09-T2, APPA-C09-T3, APPA-C09-T4_
- [ ] APPA-C09-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-046, APPA-REQ-F-047, APPA-REQ-F-048, APPA-REQ-F-049, APPA-REQ-F-050, APPA-REQ-F-051, APPA-REQ-F-052, APPA-REQ-F-053, APPA-REQ-F-054, APPA-REQ-F-055, APPA-REQ-F-056, APPA-REQ-F-057_
  - _After: APPA-C09-T1, APPA-C09-T2, APPA-C09-T3, APPA-C09-T4_

## APPA-C10 Validate names and address (draft)

**Order of replacement:** 25 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062_
- [ ] APPA-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062_
  - _Rules: APPA-BR-086, APPA-BR-087, APPA-BR-088, APPA-BR-089, APPA-BR-090_
  - _After: APPA-C10-T1_
- [ ] APPA-C10-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062_
  - _Rules: APPA-BR-086, APPA-BR-087, APPA-BR-088, APPA-BR-089, APPA-BR-090_
  - _After: APPA-C10-T1, APPA-C10-T2_
- [ ] APPA-C10-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "First name": 'First Name must be supplied.'; 'First Name can have alphabets only.'
  - text "Middle name (optional)": 'Middle Name can have alphabets only.'
  - text "Last name": 'Last Name must be supplied.'; 'Last Name can have alphabets only.'
  - text "Address line 1": 'Address Line 1 must be supplied.'
  - text "Address line 2 (optional)"
  - text "City": 'City must be supplied.'; 'City can have alphabets only.'
  - select "State": 'State must be supplied.'; 'State: is not a valid state code'; with ZIP: 'Invalid zip code for state'
  - text "ZIP code": 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state'
  - display "Country"
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - text "EFT account ID": 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.'
  - radio "Primary card holder": 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.'
  - _Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062_
  - _Rules: APPA-BR-086, APPA-BR-087, APPA-BR-088, APPA-BR-089, APPA-BR-090_
  - _After: APPA-C10-T2, APPA-C10-T3_
- [ ] APPA-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C10.json: 10 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062_
  - _Criteria: APPA-C10-AC-01, APPA-C10-AC-02, APPA-C10-AC-03, APPA-C10-AC-04, APPA-C10-AC-05, APPA-C10-AC-06, APPA-C10-AC-07, APPA-C10-AC-08, APPA-C10-AC-09_
  - _Golden cases: APPA-C10-GD-01, APPA-C10-GD-02, APPA-C10-GD-03, APPA-C10-GD-04, APPA-C10-GD-05, APPA-C10-GD-06, APPA-C10-GD-07, APPA-C10-GD-08, APPA-C10-GD-09, APPA-C10-GD-10_
  - _After: APPA-C10-T1, APPA-C10-T2, APPA-C10-T3, APPA-C10-T4_
- [ ] APPA-C10-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-058, APPA-REQ-F-059, APPA-REQ-F-060, APPA-REQ-F-061, APPA-REQ-F-062_
  - _After: APPA-C10-T1, APPA-C10-T2, APPA-C10-T3, APPA-C10-T4_

## APPA-C11 Validate yes/no indicators (draft)

**Order of replacement:** 26 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-063, APPA-REQ-F-064_
- [ ] APPA-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-063, APPA-REQ-F-064_
  - _Rules: APPA-BR-091, APPA-BR-092_
  - _After: APPA-C11-T1_
- [ ] APPA-C11-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-063, APPA-REQ-F-064_
  - _Rules: APPA-BR-091, APPA-BR-092_
  - _After: APPA-C11-T1, APPA-C11-T2_
- [ ] APPA-C11-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - radio "Account active": 'Account Status must be supplied.'; 'Account Status must be Y or N.'
  - radio "Primary card holder": 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.'
  - _Requirements: APPA-REQ-F-063, APPA-REQ-F-064_
  - _Rules: APPA-BR-091, APPA-BR-092_
  - _After: APPA-C11-T2, APPA-C11-T3_
- [ ] APPA-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C11.json: 1 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-063, APPA-REQ-F-064_
  - _Criteria: APPA-C11-AC-01, APPA-C11-AC-02, APPA-C11-AC-03, APPA-C11-AC-04_
  - _Golden cases: APPA-C11-GD-01_
  - _After: APPA-C11-T1, APPA-C11-T2, APPA-C11-T3, APPA-C11-T4_
- [ ] APPA-C11-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-063, APPA-REQ-F-064_
  - _After: APPA-C11-T1, APPA-C11-T2, APPA-C11-T3, APPA-C11-T4_

## APPA-C12 Validate required numeric entries (draft)

**Order of replacement:** 27 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069_
- [ ] APPA-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069_
  - _Rules: APPA-BR-094, APPA-BR-095, APPA-BR-096, APPA-BR-097_
  - _After: APPA-C12-T1_
- [ ] APPA-C12-T3 [api] Build the services behind the screens
  - APPA-BR-093: FICO score input: normalise blank or '*' to empty, clearing any previously proposed score, so the required-numeric check reports it; otherwise bind the entered text for the numeric and 300–850 range checks.
  - _Requirements: APPA-REQ-F-065_
  - _Rules: APPA-BR-093_
  - _After: APPA-C12-T1, APPA-C12-T2_
- [ ] APPA-C12-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "SSN": Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'
  - number "FICO score": 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850'
  - text "ZIP code": 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state'
  - text "EFT account ID": 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.'
  - _Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069_
  - _Rules: APPA-BR-093, APPA-BR-094, APPA-BR-095, APPA-BR-096, APPA-BR-097_
  - _After: APPA-C12-T2, APPA-C12-T3_
- [ ] APPA-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C12.json: 6 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069_
  - _Criteria: APPA-C12-AC-01, APPA-C12-AC-02, APPA-C12-AC-03, APPA-C12-AC-04, APPA-C12-AC-05, APPA-C12-AC-06, APPA-C12-AC-07, APPA-C12-AC-08, APPA-C12-AC-09_
  - _Golden cases: APPA-C12-GD-01, APPA-C12-GD-02, APPA-C12-GD-03, APPA-C12-GD-04, APPA-C12-GD-05, APPA-C12-GD-06_
  - _After: APPA-C12-T1, APPA-C12-T2, APPA-C12-T3, APPA-C12-T4_
- [ ] APPA-C12-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-065, APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069_
  - _After: APPA-C12-T1, APPA-C12-T2, APPA-C12-T3, APPA-C12-T4_

## APPA-C14 Validate phone numbers (draft)

**Order of replacement:** 28 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C14-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
- [ ] APPA-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Rules: APPA-BR-103, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111, APPA-BR-112, APPA-BR-113_
  - _After: APPA-C14-T1_
- [ ] APPA-C14-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Rules: APPA-BR-103, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111, APPA-BR-112, APPA-BR-113_
  - _After: APPA-C14-T1, APPA-C14-T2_
- [ ] APPA-C14-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Rules: APPA-BR-103, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111, APPA-BR-112, APPA-BR-113_
  - _After: APPA-C14-T2, APPA-C14-T3_
- [ ] APPA-C14-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C14.json: 13 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Criteria: APPA-C14-AC-01, APPA-C14-AC-02, APPA-C14-AC-03, APPA-C14-AC-04, APPA-C14-AC-05, APPA-C14-AC-06, APPA-C14-AC-07, APPA-C14-AC-08, APPA-C14-AC-09, APPA-C14-AC-10, APPA-C14-AC-11_
  - _Golden cases: APPA-C14-GD-01, APPA-C14-GD-02, APPA-C14-GD-03, APPA-C14-GD-04, APPA-C14-GD-05, APPA-C14-GD-06, APPA-C14-GD-07, APPA-C14-GD-08, APPA-C14-GD-09, APPA-C14-GD-10, APPA-C14-GD-11, APPA-C14-GD-12, APPA-C14-GD-13_
  - _After: APPA-C14-T1, APPA-C14-T2, APPA-C14-T3, APPA-C14-T4_
- [ ] APPA-C14-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _After: APPA-C14-T1, APPA-C14-T2, APPA-C14-T3, APPA-C14-T4_

## APPA-C15 Report validation errors (draft)

**Order of replacement:** 29 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C15-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-086, APPA-REQ-F-087_
- [ ] APPA-C15-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-086_
  - _Rules: APPA-BR-104, APPA-BR-114, APPA-BR-115, APPA-BR-116_
  - _After: APPA-C15-T1_
- [ ] APPA-C15-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-087_
  - _Rules: APPA-BR-117_
  - _After: APPA-C15-T1_
- [ ] APPA-C15-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-086, APPA-REQ-F-087_
  - _Rules: APPA-BR-104, APPA-BR-114, APPA-BR-115, APPA-BR-116, APPA-BR-117_
  - _After: APPA-C15-T1, APPA-C15-T2, APPA-C15-T3_
- [ ] APPA-C15-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - message "Fix these before saving"
  - date "Open Date": 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Expiry Date": 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Reissue Date": 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - _Requirements: APPA-REQ-F-086, APPA-REQ-F-087_
  - _Rules: APPA-BR-104, APPA-BR-114, APPA-BR-115, APPA-BR-116, APPA-BR-117_
  - _After: APPA-C15-T2, APPA-C15-T3, APPA-C15-T4_
- [ ] APPA-C15-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C15.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-086, APPA-REQ-F-087_
  - _Criteria: APPA-C15-AC-01, APPA-C15-AC-02, APPA-C15-AC-03, APPA-C15-AC-04_
  - _Golden cases: APPA-C15-GD-01, APPA-C15-GD-02_
  - _After: APPA-C15-T1, APPA-C15-T2, APPA-C15-T3, APPA-C15-T4, APPA-C15-T5_
- [ ] APPA-C15-T7 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-086, APPA-REQ-F-087_
  - _After: APPA-C15-T1, APPA-C15-T2, APPA-C15-T3, APPA-C15-T4, APPA-C15-T5_

## APPA-C18 Validate customer profile changes (draft)

**Order of replacement:** 30 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C18-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
- [ ] APPA-C18-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106_
  - _Rules: APPA-BR-127, APPA-BR-128, APPA-BR-129, APPA-BR-130, APPA-BR-131, APPA-BR-132, APPA-BR-133, APPA-BR-134, APPA-BR-135, APPA-BR-136_
  - _After: APPA-C18-T1_
- [ ] APPA-C18-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106_
  - _Rules: APPA-BR-127, APPA-BR-128, APPA-BR-129, APPA-BR-130, APPA-BR-131, APPA-BR-132, APPA-BR-133, APPA-BR-134, APPA-BR-135, APPA-BR-136_
  - _After: APPA-C18-T1, APPA-C18-T2_
- [ ] APPA-C18-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - message "Fix these before saving"
  - text "SSN": Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - number "FICO score": 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850'
  - select "State": 'State must be supplied.'; 'State: is not a valid state code'; with ZIP: 'Invalid zip code for state'
  - text "ZIP code": 'Zip must be supplied.', 'Zip must be all numeric.', 'Zip must not be zero.'; with State: 'Invalid zip code for state'
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
  - _Rules: APPA-BR-127, APPA-BR-128, APPA-BR-129, APPA-BR-130, APPA-BR-131, APPA-BR-132, APPA-BR-133, APPA-BR-134, APPA-BR-135, APPA-BR-136, APPA-BR-137_
  - _After: APPA-C18-T2, APPA-C18-T3_
- [ ] APPA-C18-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C18.json: 15 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
  - _Criteria: APPA-C18-AC-01, APPA-C18-AC-02, APPA-C18-AC-03, APPA-C18-AC-04, APPA-C18-AC-05, APPA-C18-AC-06, APPA-C18-AC-07, APPA-C18-AC-08, APPA-C18-AC-09, APPA-C18-AC-10, APPA-C18-AC-11, APPA-C18-AC-12, APPA-C18-AC-13, APPA-C18-AC-14, APPA-C18-AC-15, APPA-C18-AC-16, APPA-C18-AC-17, APPA-C18-AC-18_
  - _Golden cases: APPA-C18-GD-01, APPA-C18-GD-02, APPA-C18-GD-03, APPA-C18-GD-04, APPA-C18-GD-05, APPA-C18-GD-06, APPA-C18-GD-07, APPA-C18-GD-08, APPA-C18-GD-09, APPA-C18-GD-10, APPA-C18-GD-11, APPA-C18-GD-12, APPA-C18-GD-13, APPA-C18-GD-14, APPA-C18-GD-15_
  - _After: APPA-C18-T1, APPA-C18-T2, APPA-C18-T3, APPA-C18-T4_
- [ ] APPA-C18-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-096, APPA-REQ-F-097, APPA-REQ-F-098, APPA-REQ-F-099, APPA-REQ-F-100, APPA-REQ-F-101, APPA-REQ-F-102, APPA-REQ-F-103, APPA-REQ-F-104, APPA-REQ-F-105, APPA-REQ-F-106, APPA-REQ-F-107_
  - _After: APPA-C18-T1, APPA-C18-T2, APPA-C18-T3, APPA-C18-T4_

## APPA-C20 Control the account update dialogue and its keys (draft)

**Order of replacement:** 31 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] APPA-C20-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120_
- [ ] APPA-C20-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117_
  - _Rules: APPA-BR-149, APPA-BR-150_
  - _After: APPA-C20-T1_
- [ ] APPA-C20-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-120_
  - _Rules: APPA-BR-153_
  - _After: APPA-C20-T1_
- [ ] APPA-C20-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-120_
  - _Rules: APPA-BR-149, APPA-BR-150, APPA-BR-153_
  - _After: APPA-C20-T1, APPA-C20-T2, APPA-C20-T3_
- [ ] APPA-C20-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - button "Discard changes"
  - message "Save result"
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120_
  - _Rules: APPA-BR-149, APPA-BR-150, APPA-BR-151, APPA-BR-152, APPA-BR-153_
  - _After: APPA-C20-T2, APPA-C20-T3, APPA-C20-T4_
- [ ] APPA-C20-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C20.json: 13 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-116, APPA-REQ-F-117, APPA-REQ-F-118, APPA-REQ-F-119, APPA-REQ-F-120_
  - _Criteria: APPA-C20-AC-01, APPA-C20-AC-02, APPA-C20-AC-03, APPA-C20-AC-04, APPA-C20-AC-05_
  - _Golden cases: APPA-C20-GD-01, APPA-C20-GD-02, APPA-C20-GD-03, APPA-C20-GD-04, APPA-C20-GD-05, APPA-C20-GD-06, APPA-C20-GD-07, APPA-C20-GD-08, APPA-C20-GD-09, APPA-C20-GD-10, APPA-C20-GD-11, APPA-C20-GD-12, APPA-C20-GD-13_
  - _After: APPA-C20-T1, APPA-C20-T2, APPA-C20-T3, APPA-C20-T4, APPA-C20-T5_

## CAPAM-C12 Navigate and select from the pending authorization list (draft)

**Order of replacement:** 32 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] CAPAM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104_
- [ ] CAPAM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-102, CAPAM-REQ-F-104_
  - _Rules: CAPAM-BR-110, CAPAM-BR-112, CAPAM-BR-113_
  - _After: CAPAM-C12-T1_
- [ ] CAPAM-C12-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CAPAM-REQ-F-102, CAPAM-REQ-F-104_
  - _Rules: CAPAM-BR-110, CAPAM-BR-112, CAPAM-BR-113_
  - _After: CAPAM-C12-T1, CAPAM-C12-T2_
- [ ] CAPAM-C12-T4 [ui-modernization] Build the screen Pending authorizations (S-PENDING-AUTHS)
  - To the prototype: ui-reference/index.html#/S-PENDING-AUTHS.
  - form "Find an account"
  - button "View details": No selection letter is typed; the action exists only on rows that hold an authorization (legacy 'Invalid selection. Valid value is S').
  - link "Back to main navigation"
  - message "Page message": Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...' with focus on Account ID.
  - _Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104_
  - _Rules: CAPAM-BR-106, CAPAM-BR-107, CAPAM-BR-108, CAPAM-BR-109, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-112, CAPAM-BR-113_
  - _After: CAPAM-C12-T2, CAPAM-C12-T3_
- [ ] CAPAM-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C12.json: 12 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104_
  - _Criteria: CAPAM-C12-AC-01, CAPAM-C12-AC-02, CAPAM-C12-AC-03, CAPAM-C12-AC-04, CAPAM-C12-AC-05, CAPAM-C12-AC-06, CAPAM-C12-AC-07, CAPAM-C12-AC-08, CAPAM-C12-AC-09_
  - _Golden cases: CAPAM-C12-GD-01, CAPAM-C12-GD-02, CAPAM-C12-GD-03, CAPAM-C12-GD-04, CAPAM-C12-GD-05, CAPAM-C12-GD-06, CAPAM-C12-GD-07, CAPAM-C12-GD-08, CAPAM-C12-GD-09, CAPAM-C12-GD-10, CAPAM-C12-GD-11, CAPAM-C12-GD-12_
  - _After: CAPAM-C12-T1, CAPAM-C12-T2, CAPAM-C12-T3, CAPAM-C12-T4_
- [ ] CAPAM-C12-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104_
  - _After: CAPAM-C12-T1, CAPAM-C12-T2, CAPAM-C12-T3, CAPAM-C12-T4_

## CAPAM-C13 View authorization details and mark fraud (draft)

**Order of replacement:** 33 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] CAPAM-C13-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110_
- [ ] CAPAM-C13-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106_
  - _Rules: CAPAM-BR-114, CAPAM-BR-115_
  - _After: CAPAM-C13-T1_
- [ ] CAPAM-C13-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106_
  - _Rules: CAPAM-BR-114, CAPAM-BR-115_
  - _After: CAPAM-C13-T1, CAPAM-C13-T2_
- [ ] CAPAM-C13-T4 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - display "Response"
  - display "Fraud status"
  - button "Mark as fraud / Remove fraud mark"
  - button "Refresh"
  - link "Back to pending authorizations"
  - message "Page message": Only the shortcuts shown act; any other key reloads the selected authorization and says 'Invalid key pressed. Please see below...'.
  - _Requirements: CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110_
  - _Rules: CAPAM-BR-115, CAPAM-BR-116, CAPAM-BR-117, CAPAM-BR-118, CAPAM-BR-119, CAPAM-BR-120_
  - _After: CAPAM-C13-T2, CAPAM-C13-T3_
- [ ] CAPAM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C13.json: 8 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110_
  - _Criteria: CAPAM-C13-AC-01, CAPAM-C13-AC-02, CAPAM-C13-AC-03, CAPAM-C13-AC-04, CAPAM-C13-AC-05, CAPAM-C13-AC-06, CAPAM-C13-AC-07, CAPAM-C13-AC-08, CAPAM-C13-AC-09_
  - _Golden cases: CAPAM-C13-GD-01, CAPAM-C13-GD-02, CAPAM-C13-GD-03, CAPAM-C13-GD-04, CAPAM-C13-GD-05, CAPAM-C13-GD-06, CAPAM-C13-GD-07, CAPAM-C13-GD-08_
  - _After: CAPAM-C13-T1, CAPAM-C13-T2, CAPAM-C13-T3, CAPAM-C13-T4_
- [ ] CAPAM-C13-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110_
  - _After: CAPAM-C13-T1, CAPAM-C13-T2, CAPAM-C13-T3, CAPAM-C13-T4_

## CCRM-C02 Page through the credit card list (draft)

**Order of replacement:** 34 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] CCRM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022, CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029_
- [ ] CCRM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-019_
  - _Rules: CCRM-BR-020_
  - _After: CCRM-C02-T1_
- [ ] CCRM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-020_
  - _Rules: CCRM-BR-021_
  - _After: CCRM-C02-T1_
- [ ] CCRM-C02-T4 [api] Build the services behind the screens
  - CCRM-BR-024: Going back is a reverse keyset query (card number less than the current page's first card, filters applied, descending, limit 7), shown in ascending order; the smallest card number returned becomes the new page's first-card anchor.
  - CCRM-BR-025: After going back, the paging state must record that a next page exists and set its start anchor to the first card of the page just left, so Next returns to it.
  - CCRM-BR-029: Keep a 'last page already shown' flag in the list's view state; clear it on any action other than Next, so the 'NO MORE PAGES TO DISPLAY' message appears only on a repeated Next at the end.
  - _Requirements: CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-027_
  - _Rules: CCRM-BR-024, CCRM-BR-025, CCRM-BR-029_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3_
- [ ] CCRM-C02-T5 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - table "Cards": Previous is disabled on the first page ('NO PREVIOUS PAGES TO DISPLAY'); Next is disabled on the last ('NO MORE PAGES TO DISPLAY').
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-021, CCRM-REQ-F-026, CCRM-REQ-F-028, CCRM-REQ-F-022, CCRM-REQ-F-025, CCRM-REQ-F-029_
  - _Rules: CCRM-BR-019, CCRM-BR-022, CCRM-BR-023, CCRM-BR-026, CCRM-BR-027, CCRM-BR-028, CCRM-BR-030, CCRM-BR-031_
  - _After: CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4_
- [ ] CCRM-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C02.json: 10 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022, CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029_
  - _Criteria: CCRM-C02-AC-01, CCRM-C02-AC-02, CCRM-C02-AC-03, CCRM-C02-AC-04, CCRM-C02-AC-05, CCRM-C02-AC-06, CCRM-C02-AC-07, CCRM-C02-AC-08, CCRM-C02-AC-09, CCRM-C02-AC-10, CCRM-C02-AC-11, CCRM-C02-AC-12, CCRM-C02-AC-13_
  - _Golden cases: CCRM-C02-GD-01, CCRM-C02-GD-02, CCRM-C02-GD-03, CCRM-C02-GD-04, CCRM-C02-GD-05, CCRM-C02-GD-06, CCRM-C02-GD-07, CCRM-C02-GD-08, CCRM-C02-GD-09, CCRM-C02-GD-10_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5_
- [ ] CCRM-C02-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-018, CCRM-REQ-F-019, CCRM-REQ-F-020, CCRM-REQ-F-021, CCRM-REQ-F-022, CCRM-REQ-F-023, CCRM-REQ-F-024, CCRM-REQ-F-025, CCRM-REQ-F-026, CCRM-REQ-F-027, CCRM-REQ-F-028, CCRM-REQ-F-029_
  - _After: CCRM-C02-T1, CCRM-C02-T2, CCRM-C02-T3, CCRM-C02-T4, CCRM-C02-T5_

## CCRM-C03 Select a card from the list to view or update (draft)

**Order of replacement:** 35 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] CCRM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
- [ ] CCRM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Rules: CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036_
  - _After: CCRM-C03-T1_
- [ ] CCRM-C03-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Rules: CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036_
  - _After: CCRM-C03-T1, CCRM-C03-T2_
- [ ] CCRM-C03-T4 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - button "View": No action code is typed, so 'PLEASE SELECT ONLY ONE RECORD TO VIEW OR UPDATE' and 'INVALID ACTION CODE' cannot arise; row actions are offered only while the filters are valid.
  - button "Edit"
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Rules: CCRM-BR-032, CCRM-BR-033, CCRM-BR-034, CCRM-BR-035, CCRM-BR-036_
  - _After: CCRM-C03-T2, CCRM-C03-T3_
- [ ] CCRM-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C03.json: 11 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _Criteria: CCRM-C03-AC-01, CCRM-C03-AC-02, CCRM-C03-AC-03, CCRM-C03-AC-04, CCRM-C03-AC-05, CCRM-C03-AC-06_
  - _Golden cases: CCRM-C03-GD-01, CCRM-C03-GD-02, CCRM-C03-GD-03, CCRM-C03-GD-04, CCRM-C03-GD-05, CCRM-C03-GD-06, CCRM-C03-GD-07, CCRM-C03-GD-08, CCRM-C03-GD-09, CCRM-C03-GD-10, CCRM-C03-GD-11_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4_
- [ ] CCRM-C03-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-030, CCRM-REQ-F-031, CCRM-REQ-F-032, CCRM-REQ-F-033, CCRM-REQ-F-034_
  - _After: CCRM-C03-T1, CCRM-C03-T2, CCRM-C03-T3, CCRM-C03-T4_

## CCRM-C04 Enter and leave the credit card list (draft)

**Order of replacement:** 36 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] CCRM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
- [ ] CCRM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CCRM-BR-039, CCRM-BR-040.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _Rules: CCRM-BR-037, CCRM-BR-038, CCRM-BR-039, CCRM-BR-040_
  - _After: CCRM-C04-T1_
- [ ] CCRM-C04-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _Rules: CCRM-BR-037, CCRM-BR-038, CCRM-BR-039, CCRM-BR-040_
  - _After: CCRM-C04-T1, CCRM-C04-T2_
- [ ] CCRM-C04-T4 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - page "Cards"
  - link "Back to main navigation"
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-037_
  - _Rules: CCRM-BR-037, CCRM-BR-039, CCRM-BR-040_
  - _After: CCRM-C04-T2, CCRM-C04-T3_
- [ ] CCRM-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C04.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _Criteria: CCRM-C04-AC-01, CCRM-C04-AC-02, CCRM-C04-AC-03_
  - _Golden cases: CCRM-C04-GD-01, CCRM-C04-GD-02, CCRM-C04-GD-03_
  - _After: CCRM-C04-T1, CCRM-C04-T2, CCRM-C04-T3, CCRM-C04-T4_
- [ ] CCRM-C04-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-035, CCRM-REQ-F-036, CCRM-REQ-F-037_
  - _After: CCRM-C04-T1, CCRM-C04-T2, CCRM-C04-T3, CCRM-C04-T4_

## CCRM-C05 View a credit card's details (draft)

**Order of replacement:** 37 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
- [ ] CCRM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-056, CCRM-REQ-F-057_
  - _Rules: CCRM-BR-046, CCRM-BR-047, CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059_
  - _After: CCRM-C05-T1_
- [ ] CCRM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-058, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054_
  - _Rules: CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044, CCRM-BR-054, CCRM-BR-055, CCRM-BR-060_
  - _After: CCRM-C05-T1_
- [ ] CCRM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
  - _Rules: CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044, CCRM-BR-046, CCRM-BR-047, CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3_
- [ ] CCRM-C05-T5 [ui-modernization] Build the screen Card details (S-CARD-VIEW)
  - To the prototype: ui-reference/index.html#/S-CARD-VIEW.
  - page "Card details"
  - form "Find a card"
  - text "Account number": Required: 'Account number not provided' ('No input received' when neither field is filled). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field in error is outlined and focused.
  - text "Card number": Required: 'Card number not provided'. Digits only: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
  - button "Find card"
  - message "No card found": 'Did not find cards for this search condition' — check both numbers and search again.
  - message "Page message"
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-050, CCRM-REQ-F-055, CCRM-REQ-F-057_
  - _Rules: CCRM-BR-041, CCRM-BR-044, CCRM-BR-045, CCRM-BR-046, CCRM-BR-047, CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-052, CCRM-BR-056, CCRM-BR-058, CCRM-BR-059_
  - _After: CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4_
- [ ] CCRM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 30 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C05.json: 35 cases, 26 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
  - _Criteria: CCRM-C05-AC-01, CCRM-C05-AC-02, CCRM-C05-AC-03, CCRM-C05-AC-04, CCRM-C05-AC-05, CCRM-C05-AC-06, CCRM-C05-AC-07, CCRM-C05-AC-08, CCRM-C05-AC-09, CCRM-C05-AC-10, CCRM-C05-AC-11, CCRM-C05-AC-12, CCRM-C05-AC-13, CCRM-C05-AC-14, CCRM-C05-AC-15, CCRM-C05-AC-16, CCRM-C05-AC-17, CCRM-C05-AC-18, CCRM-C05-AC-19, CCRM-C05-AC-20, CCRM-C05-AC-21, CCRM-C05-AC-22, CCRM-C05-AC-23, CCRM-C05-AC-24, CCRM-C05-AC-25, CCRM-C05-AC-26, CCRM-C05-AC-27, CCRM-C05-AC-28, CCRM-C05-AC-29, CCRM-C05-AC-30_
  - _Golden cases: CCRM-C05-GD-01, CCRM-C05-GD-02, CCRM-C05-GD-03, CCRM-C05-GD-04, CCRM-C05-GD-05, CCRM-C05-GD-06, CCRM-C05-GD-07, CCRM-C05-GD-08, CCRM-C05-GD-09, CCRM-C05-GD-10, CCRM-C05-GD-11, CCRM-C05-GD-12, CCRM-C05-GD-13, CCRM-C05-GD-14, CCRM-C05-GD-15, CCRM-C05-GD-16, CCRM-C05-GD-17, CCRM-C05-GD-18, CCRM-C05-GD-19, CCRM-C05-GD-20, CCRM-C05-GD-21, CCRM-C05-GD-22, CCRM-C05-GD-23, CCRM-C05-GD-24, CCRM-C05-GD-25, CCRM-C05-GD-26, CCRM-C05-GD-27, CCRM-C05-GD-28, CCRM-C05-GD-29, CCRM-C05-GD-30, CCRM-C05-GD-31, CCRM-C05-GD-32, CCRM-C05-GD-33, CCRM-C05-GD-34, CCRM-C05-GD-35_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5_
- [ ] CCRM-C05-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5_

## CCRM-C06 View card details (draft)

**Order of replacement:** 38 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-N-001, CCRM-REQ-F-068_
- [ ] CCRM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-066_
  - _Rules: CCRM-BR-061, CCRM-BR-062, CCRM-BR-063, CCRM-BR-064, CCRM-BR-068_
  - _After: CCRM-C06-T1_
- [ ] CCRM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065_
  - _Rules: CCRM-BR-065, CCRM-BR-066, CCRM-BR-067_
  - _After: CCRM-C06-T1_
- [ ] CCRM-C06-T4 [api] Build the services behind the screens
  - CCRM-BR-070: After each response the card details view stays open and waits for the next submit; a stateless request/response page (or a client-side view) gives this without any server-held conversation.
  - _Requirements: CCRM-REQ-N-001_
  - _Rules: CCRM-BR-070_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3_
- [ ] CCRM-C06-T5 [ui-modernization] Build the screen Card details (S-CARD-VIEW)
  - To the prototype: ui-reference/index.html#/S-CARD-VIEW.
  - text "Account number": Required: 'Account number not provided' ('No input received' when neither field is filled). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'. The field in error is outlined and focused.
  - display "Name on card"
  - link "Back to cards"
  - message "Page message"
  - _Requirements: CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-F-068_
  - _Rules: CCRM-BR-067, CCRM-BR-068, CCRM-BR-069, CCRM-BR-071_
  - _After: CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4_
- [ ] CCRM-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C06.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-N-001, CCRM-REQ-F-068_
  - _Criteria: CCRM-C06-AC-01, CCRM-C06-AC-02, CCRM-C06-AC-03, CCRM-C06-AC-04, CCRM-C06-AC-05, CCRM-C06-AC-06, CCRM-C06-AC-07, CCRM-C06-AC-08, CCRM-C06-AC-09, CCRM-C06-AC-10, CCRM-C06-AC-11, CCRM-C06-AC-12, CCRM-C06-AC-13, CCRM-C06-AC-14, CCRM-C06-AC-15_
  - _Golden cases: CCRM-C06-GD-01, CCRM-C06-GD-02, CCRM-C06-GD-03, CCRM-C06-GD-04, CCRM-C06-GD-05, CCRM-C06-GD-06, CCRM-C06-GD-07, CCRM-C06-GD-08, CCRM-C06-GD-09, CCRM-C06-GD-10_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5_
- [ ] CCRM-C06-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-059, CCRM-REQ-F-060, CCRM-REQ-F-061, CCRM-REQ-F-062, CCRM-REQ-F-063, CCRM-REQ-F-064, CCRM-REQ-F-065, CCRM-REQ-F-066, CCRM-REQ-F-067, CCRM-REQ-N-001, CCRM-REQ-F-068_
  - _After: CCRM-C06-T1, CCRM-C06-T2, CCRM-C06-T3, CCRM-C06-T4, CCRM-C06-T5_

## CCRM-C07 Find a card to update (draft)

**Order of replacement:** 39 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088_
- [ ] CCRM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087_
  - _Rules: CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-088, CCRM-BR-089, CCRM-BR-091, CCRM-BR-092, CCRM-BR-093, CCRM-BR-094, CCRM-BR-095_
  - _After: CCRM-C07-T1_
- [ ] CCRM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-088, CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075_
  - _Rules: CCRM-BR-072, CCRM-BR-073, CCRM-BR-074, CCRM-BR-078, CCRM-BR-079, CCRM-BR-080, CCRM-BR-096_
  - _After: CCRM-C07-T1_
- [ ] CCRM-C07-T4 [api] Build the services behind the screens
  - CCRM-BR-076: Model the card update as an explicit state machine (search, details shown, errors, validated, saved, lock failed, save failed); a submit that is not exit, reload or a fresh entry is routed to input validation, which picks the next state.
  - CCRM-BR-077: Same routing as above: one submit handler that validates the form for the current state and returns the next state and screen; no separate entry point is needed.
  - CCRM-BR-081: Normalise the card number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 16-digit check.
  - CCRM-BR-082: Normalise the account number input: blank or '*' becomes 'not supplied' (null) before validation; any other value is passed to the 11-digit check.
  - CCRM-BR-090: Once validated, keep the card number in the update's server-side or form state so the later fetch, edit and save steps use the same card.
  - _Requirements: CCRM-REQ-F-072, CCRM-REQ-F-076, CCRM-REQ-F-083_
  - _Rules: CCRM-BR-076, CCRM-BR-077, CCRM-BR-081, CCRM-BR-082, CCRM-BR-090_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3_
- [ ] CCRM-C07-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - page "Edit card"
  - form "Find the card"
  - text "Account number": Required: 'Account number not provided' ('No input received' when both are blank). Digits only: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
  - text "Card number": Required: 'Card number not provided'. Exactly 16 digits: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
  - button "Find card"
  - message "No card found": 'Did not find cards for this search condition' — check both numbers.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-071, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-084, CCRM-REQ-F-086, CCRM-REQ-F-087_
  - _Rules: CCRM-BR-072, CCRM-BR-075, CCRM-BR-083, CCRM-BR-084, CCRM-BR-085, CCRM-BR-086, CCRM-BR-087, CCRM-BR-088, CCRM-BR-089, CCRM-BR-091, CCRM-BR-092, CCRM-BR-094, CCRM-BR-095_
  - _After: CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4_
- [ ] CCRM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 34 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C07.json: 33 cases, 25 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088_
  - _Criteria: CCRM-C07-AC-01, CCRM-C07-AC-02, CCRM-C07-AC-03, CCRM-C07-AC-04, CCRM-C07-AC-05, CCRM-C07-AC-06, CCRM-C07-AC-07, CCRM-C07-AC-08, CCRM-C07-AC-09, CCRM-C07-AC-10, CCRM-C07-AC-11, CCRM-C07-AC-12, CCRM-C07-AC-13, CCRM-C07-AC-14, CCRM-C07-AC-15, CCRM-C07-AC-16, CCRM-C07-AC-17, CCRM-C07-AC-18, CCRM-C07-AC-19, CCRM-C07-AC-20, CCRM-C07-AC-21, CCRM-C07-AC-22, CCRM-C07-AC-23, CCRM-C07-AC-24, CCRM-C07-AC-25, CCRM-C07-AC-26, CCRM-C07-AC-27, CCRM-C07-AC-28, CCRM-C07-AC-29, CCRM-C07-AC-30, CCRM-C07-AC-31, CCRM-C07-AC-32, CCRM-C07-AC-33, CCRM-C07-AC-34_
  - _Golden cases: CCRM-C07-GD-01, CCRM-C07-GD-02, CCRM-C07-GD-03, CCRM-C07-GD-04, CCRM-C07-GD-05, CCRM-C07-GD-06, CCRM-C07-GD-07, CCRM-C07-GD-08, CCRM-C07-GD-09, CCRM-C07-GD-10, CCRM-C07-GD-11, CCRM-C07-GD-12, CCRM-C07-GD-13, CCRM-C07-GD-14, CCRM-C07-GD-15, CCRM-C07-GD-16, CCRM-C07-GD-17, CCRM-C07-GD-18, CCRM-C07-GD-19, CCRM-C07-GD-20, CCRM-C07-GD-21, CCRM-C07-GD-22, CCRM-C07-GD-23, CCRM-C07-GD-24, CCRM-C07-GD-25, CCRM-C07-GD-26, CCRM-C07-GD-27, CCRM-C07-GD-28, CCRM-C07-GD-29, CCRM-C07-GD-30, CCRM-C07-GD-31, CCRM-C07-GD-32, CCRM-C07-GD-33_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5_
- [ ] CCRM-C07-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-069, CCRM-REQ-F-070, CCRM-REQ-F-071, CCRM-REQ-F-072, CCRM-REQ-F-073, CCRM-REQ-F-074, CCRM-REQ-F-075, CCRM-REQ-F-076, CCRM-REQ-F-077, CCRM-REQ-F-078, CCRM-REQ-F-079, CCRM-REQ-F-080, CCRM-REQ-F-081, CCRM-REQ-F-082, CCRM-REQ-F-083, CCRM-REQ-F-084, CCRM-REQ-F-085, CCRM-REQ-F-086, CCRM-REQ-F-087, CCRM-REQ-F-088_
  - _After: CCRM-C07-T1, CCRM-C07-T2, CCRM-C07-T3, CCRM-C07-T4, CCRM-C07-T5_

## CCRM-C08 Change card details (draft)

**Order of replacement:** 40 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
- [ ] CCRM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097_
  - _Rules: CCRM-BR-107, CCRM-BR-108, CCRM-BR-109, CCRM-BR-110_
  - _After: CCRM-C08-T1_
- [ ] CCRM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-093, CCRM-REQ-F-098_
  - _Rules: CCRM-BR-098, CCRM-BR-099, CCRM-BR-100, CCRM-BR-106, CCRM-BR-111_
  - _After: CCRM-C08-T1_
- [ ] CCRM-C08-T4 [api] Build the services behind the screens
  - CCRM-BR-097: At fetch, capture a snapshot of the card's name (upper-cased), expiry date, status and CVV (or a version number) in the update's state, for change detection and the optimistic concurrency check at save.
  - CCRM-BR-101: Normalise expiry month input: blank or '*' becomes null before validation; otherwise take the entered month.
  - CCRM-BR-102: Normalise embossed name input: blank or '*' becomes null before validation; otherwise take the entered name.
  - CCRM-BR-103: One form-binding step maps blank or '*' to null for name, status, month and year, and carries the expiry day from the stored card, never from user input.
  - CCRM-BR-104: Normalise expiry year input: blank or '*' becomes null before validation; otherwise take the entered year.
  - CCRM-BR-105: Normalise active status input: blank or '*' becomes null before validation; otherwise take the entered value.
  - CCRM-BR-112: In the validated-awaiting-confirmation and saved states the form is read-only, so skip field validation and treat the held values as valid.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-092, CCRM-REQ-F-099_
  - _Rules: CCRM-BR-097, CCRM-BR-101, CCRM-BR-102, CCRM-BR-103, CCRM-BR-104, CCRM-BR-105, CCRM-BR-112_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3_
- [ ] CCRM-C08-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Find card"
  - form "Card details"
  - text "Name on card": Required: 'Card name not provided'. Letters and spaces only: 'Card name can only contain alphabets and spaces'.
  - radio "Card active": Choose Yes or No ('Card Active Status must be Y or N').
  - message "Errors to fix": 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098_
  - _Rules: CCRM-BR-097, CCRM-BR-108, CCRM-BR-109, CCRM-BR-110, CCRM-BR-111_
  - _After: CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4_
- [ ] CCRM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 25 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C08.json: 24 cases, 12 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _Criteria: CCRM-C08-AC-01, CCRM-C08-AC-02, CCRM-C08-AC-03, CCRM-C08-AC-04, CCRM-C08-AC-05, CCRM-C08-AC-06, CCRM-C08-AC-07, CCRM-C08-AC-08, CCRM-C08-AC-09, CCRM-C08-AC-10, CCRM-C08-AC-11, CCRM-C08-AC-12, CCRM-C08-AC-13, CCRM-C08-AC-14, CCRM-C08-AC-15, CCRM-C08-AC-16, CCRM-C08-AC-17, CCRM-C08-AC-18, CCRM-C08-AC-19, CCRM-C08-AC-20, CCRM-C08-AC-21, CCRM-C08-AC-22, CCRM-C08-AC-23, CCRM-C08-AC-24, CCRM-C08-AC-25_
  - _Golden cases: CCRM-C08-GD-01, CCRM-C08-GD-02, CCRM-C08-GD-03, CCRM-C08-GD-04, CCRM-C08-GD-05, CCRM-C08-GD-06, CCRM-C08-GD-07, CCRM-C08-GD-08, CCRM-C08-GD-09, CCRM-C08-GD-10, CCRM-C08-GD-11, CCRM-C08-GD-12, CCRM-C08-GD-13, CCRM-C08-GD-14, CCRM-C08-GD-15, CCRM-C08-GD-16, CCRM-C08-GD-17, CCRM-C08-GD-18, CCRM-C08-GD-19, CCRM-C08-GD-20, CCRM-C08-GD-21, CCRM-C08-GD-22, CCRM-C08-GD-23, CCRM-C08-GD-24_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_
- [ ] CCRM-C08-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_

## CCRM-C09 Save confirmed card changes (draft)

**Order of replacement:** 41 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
- [ ] CCRM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CCRM-BR-116.
  - _Requirements: CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-114, CCRM-BR-115, CCRM-BR-116_
  - _After: CCRM-C09-T1_
- [ ] CCRM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-100, CCRM-REQ-F-107_
  - _Rules: CCRM-BR-113, CCRM-BR-117, CCRM-BR-118, CCRM-BR-119, CCRM-BR-120_
  - _After: CCRM-C09-T1_
- [ ] CCRM-C09-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
  - _Rules: CCRM-BR-113, CCRM-BR-114, CCRM-BR-115, CCRM-BR-116, CCRM-BR-117, CCRM-BR-118, CCRM-BR-119, CCRM-BR-120_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3_
- [ ] CCRM-C09-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - dialog "Confirm card changes"
  - message "Save result"
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-104_
  - _Rules: CCRM-BR-113, CCRM-BR-114, CCRM-BR-117_
  - _After: CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4_
- [ ] CCRM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C09.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
  - _Criteria: CCRM-C09-AC-01, CCRM-C09-AC-02, CCRM-C09-AC-03, CCRM-C09-AC-04, CCRM-C09-AC-05, CCRM-C09-AC-06, CCRM-C09-AC-07, CCRM-C09-AC-08, CCRM-C09-AC-09, CCRM-C09-AC-10, CCRM-C09-AC-11_
  - _Golden cases: CCRM-C09-GD-01, CCRM-C09-GD-02, CCRM-C09-GD-03, CCRM-C09-GD-04, CCRM-C09-GD-05, CCRM-C09-GD-06, CCRM-C09-GD-07, CCRM-C09-GD-08, CCRM-C09-GD-09, CCRM-C09-GD-10, CCRM-C09-GD-11, CCRM-C09-GD-12, CCRM-C09-GD-13_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4, CCRM-C09-T5_
- [ ] CCRM-C09-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4, CCRM-C09-T5_

## CCRM-C10 Fetch a card for editing (draft)

**Order of replacement:** 42 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
- [ ] CCRM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109_
  - _Rules: CCRM-BR-121_
  - _After: CCRM-C10-T1_
- [ ] CCRM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-110_
  - _Rules: CCRM-BR-122_
  - _After: CCRM-C10-T1_
- [ ] CCRM-C10-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
  - _Rules: CCRM-BR-121, CCRM-BR-122_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3_
- [ ] CCRM-C10-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Find card"
  - button "Cancel changes"
  - _Requirements: CCRM-REQ-F-109_
  - _Rules: CCRM-BR-121_
  - _After: CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4_
- [ ] CCRM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C10.json: 3 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
  - _Criteria: CCRM-C10-AC-01, CCRM-C10-AC-02, CCRM-C10-AC-03_
  - _Golden cases: CCRM-C10-GD-01, CCRM-C10-GD-02, CCRM-C10-GD-03_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4, CCRM-C10-T5_
- [ ] CCRM-C10-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-108, CCRM-REQ-F-109, CCRM-REQ-F-110_
  - _After: CCRM-C10-T1, CCRM-C10-T2, CCRM-C10-T3, CCRM-C10-T4, CCRM-C10-T5_

## CCRM-C11 Validate card changes (draft)

**Order of replacement:** 43 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117_
- [ ] CCRM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117_
  - _Rules: CCRM-BR-123, CCRM-BR-124, CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131_
  - _After: CCRM-C11-T1_
- [ ] CCRM-C11-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117_
  - _Rules: CCRM-BR-123, CCRM-BR-124, CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131_
  - _After: CCRM-C11-T1, CCRM-C11-T2_
- [ ] CCRM-C11-T4 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - form "Card details"
  - select "Expiry month": 'Card expiry month must be between 1 and 12'.
  - number "Expiry year": 1950 to 2099: 'Invalid card expiry year'.
  - message "Errors to fix": 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first.
  - button "Save changes"
  - _Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117_
  - _Rules: CCRM-BR-123, CCRM-BR-124, CCRM-BR-125, CCRM-BR-126, CCRM-BR-127, CCRM-BR-128, CCRM-BR-129, CCRM-BR-130, CCRM-BR-131_
  - _After: CCRM-C11-T2, CCRM-C11-T3_
- [ ] CCRM-C11-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C11.json: 21 cases, 17 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117_
  - _Criteria: CCRM-C11-AC-01, CCRM-C11-AC-02, CCRM-C11-AC-03, CCRM-C11-AC-04, CCRM-C11-AC-05, CCRM-C11-AC-06, CCRM-C11-AC-07, CCRM-C11-AC-08, CCRM-C11-AC-09, CCRM-C11-AC-10, CCRM-C11-AC-11, CCRM-C11-AC-12, CCRM-C11-AC-13, CCRM-C11-AC-14_
  - _Golden cases: CCRM-C11-GD-01, CCRM-C11-GD-02, CCRM-C11-GD-03, CCRM-C11-GD-04, CCRM-C11-GD-05, CCRM-C11-GD-06, CCRM-C11-GD-07, CCRM-C11-GD-08, CCRM-C11-GD-09, CCRM-C11-GD-10, CCRM-C11-GD-11, CCRM-C11-GD-12, CCRM-C11-GD-13, CCRM-C11-GD-14, CCRM-C11-GD-15, CCRM-C11-GD-16, CCRM-C11-GD-17, CCRM-C11-GD-18, CCRM-C11-GD-19, CCRM-C11-GD-20, CCRM-C11-GD-21_
  - _After: CCRM-C11-T1, CCRM-C11-T2, CCRM-C11-T3, CCRM-C11-T4_
- [ ] CCRM-C11-T6 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-111, CCRM-REQ-F-112, CCRM-REQ-F-113, CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117_
  - _After: CCRM-C11-T1, CCRM-C11-T2, CCRM-C11-T3, CCRM-C11-T4_

## CCRM-C12 Save confirmed card changes (draft)

**Order of replacement:** 44 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C12-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119, CCRM-REQ-F-120, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
- [ ] CCRM-C12-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-121, CCRM-REQ-F-122_
  - _Rules: CCRM-BR-131, CCRM-BR-135_
  - _After: CCRM-C12-T1_
- [ ] CCRM-C12-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-119, CCRM-REQ-F-124, CCRM-REQ-F-123_
  - _Rules: CCRM-BR-133, CCRM-BR-136, CCRM-BR-137_
  - _After: CCRM-C12-T1_
- [ ] CCRM-C12-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-119, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
  - _Rules: CCRM-BR-131, CCRM-BR-133, CCRM-BR-135, CCRM-BR-136, CCRM-BR-137_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3_
- [ ] CCRM-C12-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - dialog "Confirm card changes"
  - message "Save result"
  - _Requirements: CCRM-REQ-F-123, CCRM-REQ-F-124, CCRM-REQ-F-118, CCRM-REQ-F-120_
  - _Rules: CCRM-BR-132, CCRM-BR-134, CCRM-BR-136, CCRM-BR-137_
  - _After: CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4_
- [ ] CCRM-C12-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C12.json: 12 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119, CCRM-REQ-F-120, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
  - _Criteria: CCRM-C12-AC-01, CCRM-C12-AC-02, CCRM-C12-AC-03, CCRM-C12-AC-04, CCRM-C12-AC-05, CCRM-C12-AC-06_
  - _Golden cases: CCRM-C12-GD-01, CCRM-C12-GD-02, CCRM-C12-GD-03, CCRM-C12-GD-04, CCRM-C12-GD-05, CCRM-C12-GD-06, CCRM-C12-GD-07, CCRM-C12-GD-08, CCRM-C12-GD-09, CCRM-C12-GD-10, CCRM-C12-GD-11, CCRM-C12-GD-12_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4, CCRM-C12-T5_
- [ ] CCRM-C12-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-118, CCRM-REQ-F-119, CCRM-REQ-F-120, CCRM-REQ-F-121, CCRM-REQ-F-122, CCRM-REQ-F-123, CCRM-REQ-F-124_
  - _After: CCRM-C12-T1, CCRM-C12-T2, CCRM-C12-T3, CCRM-C12-T4, CCRM-C12-T5_

## CCRM-C13 Navigate and leave the card update screen (draft)

**Order of replacement:** 45 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] CCRM-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129_
- [ ] CCRM-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-127_
  - _Rules: CCRM-BR-140, CCRM-BR-141_
  - _After: CCRM-C13-T1_
- [ ] CCRM-C13-T3 [api] Build the services behind the screens
  - CCRM-BR-142: When navigation returns from Edit card to Cards, do not pass the edited account and card numbers back as a filter or selection: the Cards screen reloads with no account or card selected (the legacy zeroes both values in the hand-back).
  - _Requirements: CCRM-REQ-F-129_
  - _Rules: CCRM-BR-142_
  - _After: CCRM-C13-T1, CCRM-C13-T2_
- [ ] CCRM-C13-T4 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - button "Cancel changes"
  - link "Back to cards"
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-129, CCRM-REQ-F-128_
  - _Rules: CCRM-BR-132, CCRM-BR-138, CCRM-BR-139, CCRM-BR-140, CCRM-BR-142_
  - _After: CCRM-C13-T2, CCRM-C13-T3_
- [ ] CCRM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C13.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129_
  - _Criteria: CCRM-C13-AC-01, CCRM-C13-AC-02, CCRM-C13-AC-03, CCRM-C13-AC-04, CCRM-C13-AC-05, CCRM-C13-AC-06_
  - _Golden cases: CCRM-C13-GD-01, CCRM-C13-GD-02, CCRM-C13-GD-03_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_
- [ ] CCRM-C13-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-125, CCRM-REQ-F-126, CCRM-REQ-F-127, CCRM-REQ-F-128, CCRM-REQ-F-129_
  - _After: CCRM-C13-T1, CCRM-C13-T2, CCRM-C13-T3, CCRM-C13-T4_

## OTEI-C05 Identify the account and card for a new transaction (draft)

**Order of replacement:** 46 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y, CVACT03Y.

- [ ] OTEI-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050_
- [ ] OTEI-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049_
  - _Rules: OTEI-BR-042, OTEI-BR-043, OTEI-BR-044, OTEI-BR-045, OTEI-BR-047, OTEI-BR-048, OTEI-BR-049_
  - _After: OTEI-C05-T1_
- [ ] OTEI-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-046, OTEI-REQ-F-050_
  - _Rules: OTEI-BR-046, OTEI-BR-050_
  - _After: OTEI-C05-T1_
- [ ] OTEI-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050_
  - _Rules: OTEI-BR-042, OTEI-BR-043, OTEI-BR-044, OTEI-BR-045, OTEI-BR-046, OTEI-BR-047, OTEI-BR-048, OTEI-BR-049, OTEI-BR-050_
  - _After: OTEI-C05-T1, OTEI-C05-T2, OTEI-C05-T3_
- [ ] OTEI-C05-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - text "Account ID": 'Account or Card Number must be entered...'; 'Account ID must be Numeric...'; 'Account ID NOT found...'.
  - text "Card number": 'Card Number must be Numeric...'; 'Card Number NOT found...'.
  - _Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-045, OTEI-REQ-F-047, OTEI-REQ-F-049_
  - _Rules: OTEI-BR-042, OTEI-BR-043, OTEI-BR-045, OTEI-BR-047, OTEI-BR-049_
  - _After: OTEI-C05-T2, OTEI-C05-T3, OTEI-C05-T4_
- [ ] OTEI-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C05.json: 19 cases, 12 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050_
  - _Criteria: OTEI-C05-AC-01, OTEI-C05-AC-02, OTEI-C05-AC-03, OTEI-C05-AC-04, OTEI-C05-AC-05, OTEI-C05-AC-06, OTEI-C05-AC-07, OTEI-C05-AC-08, OTEI-C05-AC-09, OTEI-C05-AC-10_
  - _Golden cases: OTEI-C05-GD-01, OTEI-C05-GD-02, OTEI-C05-GD-03, OTEI-C05-GD-04, OTEI-C05-GD-05, OTEI-C05-GD-06, OTEI-C05-GD-07, OTEI-C05-GD-08, OTEI-C05-GD-09, OTEI-C05-GD-10, OTEI-C05-GD-11, OTEI-C05-GD-12, OTEI-C05-GD-13, OTEI-C05-GD-14, OTEI-C05-GD-15, OTEI-C05-GD-16, OTEI-C05-GD-17, OTEI-C05-GD-18, OTEI-C05-GD-19_
  - _After: OTEI-C05-T1, OTEI-C05-T2, OTEI-C05-T3, OTEI-C05-T4, OTEI-C05-T5_
- [ ] OTEI-C05-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-042, OTEI-REQ-F-043, OTEI-REQ-F-044, OTEI-REQ-F-045, OTEI-REQ-F-046, OTEI-REQ-F-047, OTEI-REQ-F-048, OTEI-REQ-F-049, OTEI-REQ-F-050_
  - _After: OTEI-C05-T1, OTEI-C05-T2, OTEI-C05-T3, OTEI-C05-T4, OTEI-C05-T5_

## TTRDM-C03 Update or delete a transaction type from the list (draft)

**Order of replacement:** 47 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051, TTRDM-REQ-F-052_
- [ ] TTRDM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-049, TTRDM-REQ-F-050_
  - _Rules: TTRDM-BR-042, TTRDM-BR-043, TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052, TTRDM-BR-053, TTRDM-BR-057, TTRDM-BR-058_
  - _After: TTRDM-C03-T1_
- [ ] TTRDM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-052, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-051_
  - _Rules: TTRDM-BR-054, TTRDM-BR-055, TTRDM-BR-056, TTRDM-BR-059, TTRDM-BR-060_
  - _After: TTRDM-C03-T1_
- [ ] TTRDM-C03-T4 [api] Build the services behind the screens
  - TTRDM-BR-040: The list's submit request carries the two filters and, for each listed row, its type code, action and edited description; the service trims descriptions and treats '*' or blank as absent before any check.
  - TTRDM-BR-041: Same input normalisation as the list submit: one shared function trims each row's description and maps '*' or all spaces to 'not supplied', so every check sees the same value.
  - TTRDM-BR-044: Selection checking is a small pure function over the submitted rows: it counts 'D', 'U', blank and other actions and returns the topmost 'D' or 'U' row as the selected row; it runs only when the filters are unchanged.
  - TTRDM-BR-045: Keep the selected row's type code (not its screen position) in the pending-action state returned to the client, and compare it on the next submit; a different row means the selection changed and any confirmation is not honoured.
  - _Requirements: TTRDM-REQ-F-034, TTRDM-REQ-F-037, TTRDM-REQ-F-038_
  - _Rules: TTRDM-BR-040, TTRDM-BR-041, TTRDM-BR-044, TTRDM-BR-045_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3_
- [ ] TTRDM-C03-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - button "Edit description": One row at a time (legacy 'Action code selected is invalid', 'Please select only 1 action').
  - text "Description": Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.'
  - button "Save description": The save is honoured only while an update is pending and nothing changed since the prompt.
  - dialog "Save description?"
  - dialog "Delete transaction type?": Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked.
  - _Requirements: TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-049, TTRDM-REQ-F-050_
  - _Rules: TTRDM-BR-046, TTRDM-BR-047, TTRDM-BR-048, TTRDM-BR-049, TTRDM-BR-050, TTRDM-BR-051, TTRDM-BR-052, TTRDM-BR-053, TTRDM-BR-057, TTRDM-BR-058_
  - _After: TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4_
- [ ] TTRDM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 29 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C03.json: 32 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-034, TTRDM-REQ-F-035, TTRDM-REQ-F-036, TTRDM-REQ-F-037, TTRDM-REQ-F-038, TTRDM-REQ-F-039, TTRDM-REQ-F-040, TTRDM-REQ-F-041, TTRDM-REQ-F-042, TTRDM-REQ-F-043, TTRDM-REQ-F-044, TTRDM-REQ-F-045, TTRDM-REQ-F-046, TTRDM-REQ-F-047, TTRDM-REQ-F-048, TTRDM-REQ-F-049, TTRDM-REQ-F-050, TTRDM-REQ-F-051, TTRDM-REQ-F-052_
  - _Criteria: TTRDM-C03-AC-01, TTRDM-C03-AC-02, TTRDM-C03-AC-03, TTRDM-C03-AC-04, TTRDM-C03-AC-05, TTRDM-C03-AC-06, TTRDM-C03-AC-07, TTRDM-C03-AC-08, TTRDM-C03-AC-09, TTRDM-C03-AC-10, TTRDM-C03-AC-11, TTRDM-C03-AC-12, TTRDM-C03-AC-13, TTRDM-C03-AC-14, TTRDM-C03-AC-15, TTRDM-C03-AC-16, TTRDM-C03-AC-17, TTRDM-C03-AC-18, TTRDM-C03-AC-19, TTRDM-C03-AC-20, TTRDM-C03-AC-21, TTRDM-C03-AC-22, TTRDM-C03-AC-23, TTRDM-C03-AC-24, TTRDM-C03-AC-25, TTRDM-C03-AC-26, TTRDM-C03-AC-27, TTRDM-C03-AC-28, TTRDM-C03-AC-29_
  - _Golden cases: TTRDM-C03-GD-01, TTRDM-C03-GD-02, TTRDM-C03-GD-03, TTRDM-C03-GD-04, TTRDM-C03-GD-05, TTRDM-C03-GD-06, TTRDM-C03-GD-07, TTRDM-C03-GD-08, TTRDM-C03-GD-09, TTRDM-C03-GD-10, TTRDM-C03-GD-11, TTRDM-C03-GD-12, TTRDM-C03-GD-13, TTRDM-C03-GD-14, TTRDM-C03-GD-15, TTRDM-C03-GD-16, TTRDM-C03-GD-17, TTRDM-C03-GD-18, TTRDM-C03-GD-19, TTRDM-C03-GD-20, TTRDM-C03-GD-21, TTRDM-C03-GD-22, TTRDM-C03-GD-23, TTRDM-C03-GD-24, TTRDM-C03-GD-25, TTRDM-C03-GD-26, TTRDM-C03-GD-27, TTRDM-C03-GD-28, TTRDM-C03-GD-29, TTRDM-C03-GD-30, TTRDM-C03-GD-31, TTRDM-C03-GD-32_
  - _After: TTRDM-C03-T1, TTRDM-C03-T2, TTRDM-C03-T3, TTRDM-C03-T4, TTRDM-C03-T5_

## TTRDM-C05 Update a transaction type description from the list (draft)

**Order of replacement:** 48 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067_
- [ ] TTRDM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063_
  - _Rules: TTRDM-BR-070, TTRDM-BR-071_
  - _After: TTRDM-C05-T1_
- [ ] TTRDM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067, TTRDM-REQ-F-064_
  - _Rules: TTRDM-BR-072, TTRDM-BR-073, TTRDM-BR-074, TTRDM-BR-075_
  - _After: TTRDM-C05-T1_
- [ ] TTRDM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067_
  - _Rules: TTRDM-BR-070, TTRDM-BR-071, TTRDM-BR-072, TTRDM-BR-073, TTRDM-BR-074, TTRDM-BR-075_
  - _After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3_
- [ ] TTRDM-C05-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - button "Save description": The save is honoured only while an update is pending and nothing changed since the prompt.
  - message "Page message"
  - _Requirements: TTRDM-REQ-F-063_
  - _Rules: TTRDM-BR-071_
  - _After: TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4_
- [ ] TTRDM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C05.json: 11 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-062, TTRDM-REQ-F-063, TTRDM-REQ-F-064, TTRDM-REQ-F-065, TTRDM-REQ-F-066, TTRDM-REQ-F-067_
  - _Criteria: TTRDM-C05-AC-01, TTRDM-C05-AC-02, TTRDM-C05-AC-03, TTRDM-C05-AC-04, TTRDM-C05-AC-05, TTRDM-C05-AC-06, TTRDM-C05-AC-07_
  - _Golden cases: TTRDM-C05-GD-01, TTRDM-C05-GD-02, TTRDM-C05-GD-03, TTRDM-C05-GD-04, TTRDM-C05-GD-05, TTRDM-C05-GD-06, TTRDM-C05-GD-07, TTRDM-C05-GD-08, TTRDM-C05-GD-09, TTRDM-C05-GD-10, TTRDM-C05-GD-11_
  - _After: TTRDM-C05-T1, TTRDM-C05-T2, TTRDM-C05-T3, TTRDM-C05-T4, TTRDM-C05-T5_

## TTRDM-C06 Delete a transaction type from the list (draft)

**Order of replacement:** 49 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] TTRDM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSDB2RPY, CSDB2RWY, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-069, TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074_
- [ ] TTRDM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-070, TTRDM-REQ-F-071_
  - _Rules: TTRDM-BR-076, TTRDM-BR-078, TTRDM-BR-079_
  - _After: TTRDM-C06-T1_
- [ ] TTRDM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-073, TTRDM-REQ-F-074, TTRDM-REQ-F-069_
  - _Rules: TTRDM-BR-077, TTRDM-BR-081, TTRDM-BR-082_
  - _After: TTRDM-C06-T1_
- [ ] TTRDM-C06-T4 [api] Build the services behind the screens
  - TTRDM-BR-080: After a successful delete the service returns a cleared list state (no page anchor, page number, next-page flag or selection), so the client's next request loads the first page.
  - _Requirements: TTRDM-REQ-F-072_
  - _Rules: TTRDM-BR-080_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3_
- [ ] TTRDM-C06-T5 [ui-modernization] Build the screen Transaction types (S-TRAN-TYPE-LIST)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-LIST.
  - button "Delete"
  - dialog "Delete transaction type?": Delete is carried out only while a delete is pending and the filters and row are unchanged since it was asked.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-073_
  - _Rules: TTRDM-BR-076, TTRDM-BR-078, TTRDM-BR-079, TTRDM-BR-081_
  - _After: TTRDM-C06-T2, TTRDM-C06-T3, TTRDM-C06-T4_
- [ ] TTRDM-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C06.json: 12 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-068, TTRDM-REQ-F-069, TTRDM-REQ-F-070, TTRDM-REQ-F-071, TTRDM-REQ-F-072, TTRDM-REQ-F-073, TTRDM-REQ-F-074_
  - _Criteria: TTRDM-C06-AC-01, TTRDM-C06-AC-02, TTRDM-C06-AC-03, TTRDM-C06-AC-04, TTRDM-C06-AC-05, TTRDM-C06-AC-06, TTRDM-C06-AC-07, TTRDM-C06-AC-08_
  - _Golden cases: TTRDM-C06-GD-01, TTRDM-C06-GD-02, TTRDM-C06-GD-03, TTRDM-C06-GD-04, TTRDM-C06-GD-05, TTRDM-C06-GD-06, TTRDM-C06-GD-07, TTRDM-C06-GD-08, TTRDM-C06-GD-09, TTRDM-C06-GD-10, TTRDM-C06-GD-11, TTRDM-C06-GD-12_
  - _After: TTRDM-C06-T1, TTRDM-C06-T2, TTRDM-C06-T3, TTRDM-C06-T4, TTRDM-C06-T5_

## TTRDM-C08 Edit, confirm and cancel transaction type changes on the maintenance screen (draft)

**Order of replacement:** 50 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106, TTRDM-REQ-F-107_
- [ ] TTRDM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-094, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100_
  - _Rules: TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-106, TTRDM-BR-107, TTRDM-BR-108, TTRDM-BR-109, TTRDM-BR-110, TTRDM-BR-111, TTRDM-BR-112, TTRDM-BR-113_
  - _After: TTRDM-C08-T1_
- [ ] TTRDM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106, TTRDM-REQ-F-107_
  - _Rules: TTRDM-BR-115, TTRDM-BR-116, TTRDM-BR-117, TTRDM-BR-118, TTRDM-BR-119, TTRDM-BR-120_
  - _After: TTRDM-C08-T1_
- [ ] TTRDM-C08-T4 [api] Build the services behind the screens
  - TTRDM-BR-102: Model the maintenance screen as an explicit state machine (search, shown, not found, new entry, changes not OK, awaiting confirmation, saved, save failed, delete pending, deleted, delete failed); the default submit action normalises and validates the entered values and returns the next state with the values to display.
  - TTRDM-BR-103: Same handler as the default submit: exit, delete, add/save and cancel are their own endpoints or actions, and every other submission goes through one validate-and-transition operation.
  - _Requirements: TTRDM-REQ-F-093_
  - _Rules: TTRDM-BR-102, TTRDM-BR-103_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2, TTRDM-C08-T3_
- [ ] TTRDM-C08-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - page "Transaction type"
  - text "Description": Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.'
  - button "Save"
  - _Requirements: TTRDM-REQ-F-094, TTRDM-REQ-F-096, TTRDM-REQ-F-101_
  - _Rules: TTRDM-BR-104, TTRDM-BR-105, TTRDM-BR-107, TTRDM-BR-114_
  - _After: TTRDM-C08-T2, TTRDM-C08-T3, TTRDM-C08-T4_
- [ ] TTRDM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C08.json: 23 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-093, TTRDM-REQ-F-094, TTRDM-REQ-F-095, TTRDM-REQ-F-096, TTRDM-REQ-F-097, TTRDM-REQ-F-098, TTRDM-REQ-F-099, TTRDM-REQ-F-100, TTRDM-REQ-F-101, TTRDM-REQ-F-102, TTRDM-REQ-F-103, TTRDM-REQ-F-104, TTRDM-REQ-F-105, TTRDM-REQ-F-106, TTRDM-REQ-F-107_
  - _Criteria: TTRDM-C08-AC-01, TTRDM-C08-AC-02, TTRDM-C08-AC-03, TTRDM-C08-AC-04, TTRDM-C08-AC-05, TTRDM-C08-AC-06, TTRDM-C08-AC-07, TTRDM-C08-AC-08, TTRDM-C08-AC-09, TTRDM-C08-AC-10, TTRDM-C08-AC-11, TTRDM-C08-AC-12, TTRDM-C08-AC-13, TTRDM-C08-AC-14, TTRDM-C08-AC-15, TTRDM-C08-AC-16, TTRDM-C08-AC-17, TTRDM-C08-AC-18, TTRDM-C08-AC-19_
  - _Golden cases: TTRDM-C08-GD-01, TTRDM-C08-GD-02, TTRDM-C08-GD-03, TTRDM-C08-GD-04, TTRDM-C08-GD-05, TTRDM-C08-GD-06, TTRDM-C08-GD-07, TTRDM-C08-GD-08, TTRDM-C08-GD-09, TTRDM-C08-GD-10, TTRDM-C08-GD-11, TTRDM-C08-GD-12, TTRDM-C08-GD-13, TTRDM-C08-GD-14, TTRDM-C08-GD-15, TTRDM-C08-GD-16, TTRDM-C08-GD-17, TTRDM-C08-GD-18, TTRDM-C08-GD-19, TTRDM-C08-GD-20, TTRDM-C08-GD-21, TTRDM-C08-GD-22, TTRDM-C08-GD-23_
  - _After: TTRDM-C08-T1, TTRDM-C08-T2, TTRDM-C08-T3, TTRDM-C08-T4, TTRDM-C08-T5_

## TTRDM-C10 Change or add a transaction type description (draft)

**Order of replacement:** 51 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118, TTRDM-REQ-F-119, TTRDM-REQ-F-120_
- [ ] TTRDM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118_
  - _Rules: TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129, TTRDM-BR-130, TTRDM-BR-131, TTRDM-BR-132_
  - _After: TTRDM-C10-T1_
- [ ] TTRDM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-119, TTRDM-REQ-F-120_
  - _Rules: TTRDM-BR-133, TTRDM-BR-134_
  - _After: TTRDM-C10-T1_
- [ ] TTRDM-C10-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118, TTRDM-REQ-F-119, TTRDM-REQ-F-120_
  - _Rules: TTRDM-BR-125, TTRDM-BR-126, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129, TTRDM-BR-130, TTRDM-BR-131, TTRDM-BR-132, TTRDM-BR-133, TTRDM-BR-134_
  - _After: TTRDM-C10-T1, TTRDM-C10-T2, TTRDM-C10-T3_
- [ ] TTRDM-C10-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - text "Description": Required: 'Transaction Desc must be supplied.' Letters, digits and spaces only: 'Transaction Desc can have numbers or alphabets only.' Unchanged: 'No change detected with respect to database values.'
  - button "Save"
  - _Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-114, TTRDM-REQ-F-115_
  - _Rules: TTRDM-BR-125, TTRDM-BR-127, TTRDM-BR-128, TTRDM-BR-129_
  - _After: TTRDM-C10-T2, TTRDM-C10-T3, TTRDM-C10-T4_
- [ ] TTRDM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C10.json: 11 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-112, TTRDM-REQ-F-113, TTRDM-REQ-F-114, TTRDM-REQ-F-115, TTRDM-REQ-F-116, TTRDM-REQ-F-117, TTRDM-REQ-F-118, TTRDM-REQ-F-119, TTRDM-REQ-F-120_
  - _Criteria: TTRDM-C10-AC-01, TTRDM-C10-AC-02, TTRDM-C10-AC-03, TTRDM-C10-AC-04, TTRDM-C10-AC-05, TTRDM-C10-AC-06, TTRDM-C10-AC-07, TTRDM-C10-AC-08, TTRDM-C10-AC-09, TTRDM-C10-AC-10_
  - _Golden cases: TTRDM-C10-GD-01, TTRDM-C10-GD-02, TTRDM-C10-GD-03, TTRDM-C10-GD-04, TTRDM-C10-GD-05, TTRDM-C10-GD-06, TTRDM-C10-GD-07, TTRDM-C10-GD-08, TTRDM-C10-GD-09, TTRDM-C10-GD-10, TTRDM-C10-GD-11_
  - _After: TTRDM-C10-T1, TTRDM-C10-T2, TTRDM-C10-T3, TTRDM-C10-T4, TTRDM-C10-T5_

## TTRDM-C11 Delete a transaction type (draft)

**Order of replacement:** 52 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.

- [ ] TTRDM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, TRANSACTION_TYPE, TRANSACTION_TYPE_CATEGORY (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125_
- [ ] TTRDM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123_
  - _Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137_
  - _After: TTRDM-C11-T1_
- [ ] TTRDM-C11-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-124, TTRDM-REQ-F-125_
  - _Rules: TTRDM-BR-138, TTRDM-BR-139_
  - _After: TTRDM-C11-T1_
- [ ] TTRDM-C11-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125_
  - _Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-137, TTRDM-BR-138, TTRDM-BR-139_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3_
- [ ] TTRDM-C11-T5 [ui-modernization] Build the screen Transaction type (S-TRAN-TYPE-EDIT)
  - To the prototype: ui-reference/index.html#/S-TRAN-TYPE-EDIT.
  - button "Delete"
  - dialog "Delete transaction type?"
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-124_
  - _Rules: TTRDM-BR-135, TTRDM-BR-136, TTRDM-BR-138_
  - _After: TTRDM-C11-T2, TTRDM-C11-T3, TTRDM-C11-T4_
- [ ] TTRDM-C11-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C11.json: 6 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-121, TTRDM-REQ-F-122, TTRDM-REQ-F-123, TTRDM-REQ-F-124, TTRDM-REQ-F-125_
  - _Criteria: TTRDM-C11-AC-01, TTRDM-C11-AC-02, TTRDM-C11-AC-03, TTRDM-C11-AC-04, TTRDM-C11-AC-05_
  - _Golden cases: TTRDM-C11-GD-01, TTRDM-C11-GD-02, TTRDM-C11-GD-03, TTRDM-C11-GD-04, TTRDM-C11-GD-05, TTRDM-C11-GD-06_
  - _After: TTRDM-C11-T1, TTRDM-C11-T2, TTRDM-C11-T3, TTRDM-C11-T4, TTRDM-C11-T5_

## UP-C03 List the card cross-reference (draft)

**Order of replacement:** 53 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Find the account to update: they share CVACT03Y.

- [ ] UP-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015_
- [ ] UP-C03-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-015, UP-REQ-F-013, UP-REQ-F-014_
  - _Rules: UP-BR-014, UP-BR-015, UP-BR-016_
  - _After: UP-C03-T1_
- [ ] UP-C03-T3 [api] Build the scheduled job
  - UP-BR-012: An on-demand or scheduled read-only report over the card cross-reference store that does not block other readers; messages and rows go to the job's report output.
  - UP-BR-013: A full sequential scan of the cross-reference ordered by card number (an ordered query or keyed range read), with no filter and no updates.
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012_
  - _Rules: UP-BR-012, UP-BR-013_
  - _After: UP-C03-T1, UP-C03-T2_
- [ ] UP-C03-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C03.json: 4 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015_
  - _Criteria: UP-C03-AC-01, UP-C03-AC-02, UP-C03-AC-03, UP-C03-AC-04, UP-C03-AC-05, UP-C03-AC-06_
  - _Golden cases: UP-C03-GD-01, UP-C03-GD-02, UP-C03-GD-03, UP-C03-GD-04_
  - _After: UP-C03-T1, UP-C03-T2, UP-C03-T3_
- [ ] UP-C03-T5 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015_
  - _After: UP-C03-T1, UP-C03-T2, UP-C03-T3_

## UP-C04 List the customer master (draft)

**Order of replacement:** 54 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data, reporting only; medium risk. Follows Find the account to update: they share CVCUS01Y.

- [ ] UP-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVCUS01Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-016, UP-REQ-F-017, UP-REQ-F-018_
- [ ] UP-C04-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-018, UP-REQ-F-017_
  - _Rules: UP-BR-018, UP-BR-019, UP-BR-020_
  - _After: UP-C04-T1_
- [ ] UP-C04-T3 [api] Build the scheduled job
  - UP-BR-017: An on-demand or scheduled read-only report over the customer store that does not block other readers; messages and rows go to the job's report output.
  - _Requirements: UP-REQ-F-016_
  - _Rules: UP-BR-017_
  - _After: UP-C04-T1, UP-C04-T2_
- [ ] UP-C04-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C04.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-016, UP-REQ-F-017, UP-REQ-F-018_
  - _Criteria: UP-C04-AC-01, UP-C04-AC-02, UP-C04-AC-03, UP-C04-AC-04, UP-C04-AC-05, UP-C04-AC-06, UP-C04-AC-07_
  - _Golden cases: UP-C04-GD-01, UP-C04-GD-02, UP-C04-GD-03_
  - _After: UP-C04-T1, UP-C04-T2, UP-C04-T3_
- [ ] UP-C04-T5 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-016, UP-REQ-F-017, UP-REQ-F-018_
  - _After: UP-C04-T1, UP-C04-T2, UP-C04-T3_

## UP-C05 Verify daily transactions against card and account (draft)

**Order of replacement:** 55 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Find the account to update: they share CVACT01Y, CVACT03Y, CVCUS01Y.

- [ ] UP-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA06Y (see data-contracts.md).
  - Working records it passes or builds: CVACT02Y, CVCUS01Y, CVTRA05Y.
  - _Requirements: UP-REQ-F-019, UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023, UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031_
- [ ] UP-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: UP-BR-022.
  - _Requirements: UP-REQ-F-024, UP-REQ-F-026, UP-REQ-F-020_
  - _Rules: UP-BR-022, UP-BR-026, UP-BR-028_
  - _After: UP-C05-T1_
- [ ] UP-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031, UP-REQ-F-021, UP-REQ-F-023_
  - _Rules: UP-BR-023, UP-BR-025, UP-BR-031, UP-BR-032, UP-BR-033, UP-BR-034_
  - _After: UP-C05-T1_
- [ ] UP-C05-T4 [api] Build the service
  - UP-BR-021: A batch step (or service call per batch) that streams the day's incoming transactions one at a time until none remain, logging start and end markers.
  - UP-BR-024: A keyed lookup of the card number in the card cross-reference to get its account and customer.
  - UP-BR-027: A keyed lookup of the cross-referenced account number in the account store.
  - UP-BR-029: After the last transaction, release all data sources, log the end marker and finish with a success status.
  - UP-BR-030: The legacy loop re-checks the last transaction at end of input, so its lookup messages appear twice; the new step should check each transaction once, and any equivalence test against legacy output must allow for this duplicate.
  - _Requirements: UP-REQ-F-019, UP-REQ-F-022, UP-REQ-F-025, UP-REQ-F-027_
  - _Rules: UP-BR-021, UP-BR-024, UP-BR-027, UP-BR-029, UP-BR-030_
  - _After: UP-C05-T1, UP-C05-T2, UP-C05-T3_
- [ ] UP-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C05.json: 10 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-019, UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023, UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031_
  - _Criteria: UP-C05-AC-01, UP-C05-AC-02, UP-C05-AC-03, UP-C05-AC-04, UP-C05-AC-05, UP-C05-AC-06, UP-C05-AC-07, UP-C05-AC-08, UP-C05-AC-09, UP-C05-AC-10, UP-C05-AC-11, UP-C05-AC-12, UP-C05-AC-13, UP-C05-AC-14_
  - _Golden cases: UP-C05-GD-01, UP-C05-GD-02, UP-C05-GD-03, UP-C05-GD-04, UP-C05-GD-05, UP-C05-GD-06, UP-C05-GD-07, UP-C05-GD-08, UP-C05-GD-09, UP-C05-GD-10_
  - _After: UP-C05-T1, UP-C05-T2, UP-C05-T3, UP-C05-T4_
- [ ] UP-C05-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-019, UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023, UP-REQ-F-024, UP-REQ-F-025, UP-REQ-F-026, UP-REQ-F-027, UP-REQ-F-028, UP-REQ-F-029, UP-REQ-F-030, UP-REQ-F-031_
  - _After: UP-C05-T1, UP-C05-T2, UP-C05-T3, UP-C05-T4_

## CAPAM-C04 Control purge run parameters and checkpoints (draft)

**Order of replacement:** 56 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Navigate and select from the pending authorization list: they share CIPAUDTY, CIPAUSMY.

- [ ] CAPAM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
  - _Requirements: CAPAM-REQ-F-029, CAPAM-REQ-F-030, CAPAM-REQ-F-031, CAPAM-REQ-N-002, CAPAM-REQ-F-032, CAPAM-REQ-F-033, CAPAM-REQ-F-034, CAPAM-REQ-F-035_
- [ ] CAPAM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-030, CAPAM-REQ-F-031_
  - _Rules: CAPAM-BR-031, CAPAM-BR-032_
  - _After: CAPAM-C04-T1_
- [ ] CAPAM-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-032, CAPAM-REQ-F-033, CAPAM-REQ-F-034_
  - _Rules: CAPAM-BR-034, CAPAM-BR-035_
  - _After: CAPAM-C04-T1_
- [ ] CAPAM-C04-T4 [api] Build the scheduled job
  - CAPAM-BR-030: Read the run parameters from the job's parameters or configuration at start-up, take today's date as the run date, and log both.
  - CAPAM-BR-033: Periodic commits of the purge's progress with a recorded restart position (the last account processed), taken after more summaries than the checkpoint frequency and at the end of the run.
  - CAPAM-BR-036: The scheduled job's parameters set checkpoint frequency 1, checkpoint-message frequency 1 and debug 'Y'. Keep them as job configuration, not code.
  - _Requirements: CAPAM-REQ-F-029, CAPAM-REQ-N-002, CAPAM-REQ-F-035_
  - _Rules: CAPAM-BR-030, CAPAM-BR-033, CAPAM-BR-036_
  - _After: CAPAM-C04-T1, CAPAM-C04-T2, CAPAM-C04-T3_
- [ ] CAPAM-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C04.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-029, CAPAM-REQ-F-030, CAPAM-REQ-F-031, CAPAM-REQ-N-002, CAPAM-REQ-F-032, CAPAM-REQ-F-033, CAPAM-REQ-F-034, CAPAM-REQ-F-035_
  - _Criteria: CAPAM-C04-AC-01, CAPAM-C04-AC-02, CAPAM-C04-AC-03, CAPAM-C04-AC-04, CAPAM-C04-AC-05, CAPAM-C04-AC-06, CAPAM-C04-AC-07, CAPAM-C04-AC-08, CAPAM-C04-AC-09, CAPAM-C04-AC-10, CAPAM-C04-AC-11_
  - _Golden cases: CAPAM-C04-GD-01, CAPAM-C04-GD-02, CAPAM-C04-GD-03, CAPAM-C04-GD-04, CAPAM-C04-GD-05, CAPAM-C04-GD-06_
  - _After: CAPAM-C04-T1, CAPAM-C04-T2, CAPAM-C04-T3, CAPAM-C04-T4_

## CAPAM-C19 Unload pending authorization summaries and details to extract files (draft)

**Order of replacement:** 57 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Navigate and select from the pending authorization list: they share CIPAUDTY, CIPAUSMY.

- [ ] CAPAM-C19-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171, CAPAM-REQ-F-172, CAPAM-REQ-F-173, CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010_
- [ ] CAPAM-C19-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171_
  - _Rules: CAPAM-BR-182, CAPAM-BR-183, CAPAM-BR-184_
  - _After: CAPAM-C19-T1_
- [ ] CAPAM-C19-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010_
  - _Rules: CAPAM-BR-187, CAPAM-BR-188, CAPAM-BR-189_
  - _After: CAPAM-C19-T1_
- [ ] CAPAM-C19-T4 [api] Build the scheduled job
  - CAPAM-BR-181: A scheduled extract job: open both outputs once, stream all summaries in key order until there are no more, close both outputs and end successfully. One ordered query or cursor replaces the database walk.
  - CAPAM-BR-185: Each detail extract record is the authorization plus its parent account number, so the load job can find its summary. The legacy layout is fixed 206 bytes (packed 11-digit account number, then the 200-byte authorization). Keep that layout only if the legacy load or other consumers must read the file; otherwise use a self-describing format that carries the account ID.
  - CAPAM-BR-186: Reaching the end of a summary's authorizations is the normal way to move to the next summary, not an error. Log it at information level ('CHILD SEG FLAG GE : Y') if the run log should match the legacy one.
  - _Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-172, CAPAM-REQ-F-173_
  - _Rules: CAPAM-BR-181, CAPAM-BR-185, CAPAM-BR-186_
  - _After: CAPAM-C19-T1, CAPAM-C19-T2, CAPAM-C19-T3_
- [ ] CAPAM-C19-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C19.json: 11 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171, CAPAM-REQ-F-172, CAPAM-REQ-F-173, CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010_
  - _Criteria: CAPAM-C19-AC-01, CAPAM-C19-AC-02, CAPAM-C19-AC-03, CAPAM-C19-AC-04, CAPAM-C19-AC-05, CAPAM-C19-AC-06, CAPAM-C19-AC-07, CAPAM-C19-AC-08, CAPAM-C19-AC-09, CAPAM-C19-AC-10, CAPAM-C19-AC-11_
  - _Golden cases: CAPAM-C19-GD-01, CAPAM-C19-GD-02, CAPAM-C19-GD-03, CAPAM-C19-GD-04, CAPAM-C19-GD-05, CAPAM-C19-GD-06, CAPAM-C19-GD-07, CAPAM-C19-GD-08, CAPAM-C19-GD-09, CAPAM-C19-GD-10, CAPAM-C19-GD-11_
  - _After: CAPAM-C19-T1, CAPAM-C19-T2, CAPAM-C19-T3, CAPAM-C19-T4_
- [ ] CAPAM-C19-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-168, CAPAM-REQ-F-169, CAPAM-REQ-F-170, CAPAM-REQ-F-171, CAPAM-REQ-F-172, CAPAM-REQ-F-173, CAPAM-REQ-N-008, CAPAM-REQ-N-009, CAPAM-REQ-N-010_
  - _After: CAPAM-C19-T1, CAPAM-C19-T2, CAPAM-C19-T3, CAPAM-C19-T4_

## TTRDM-C01 Batch maintenance of transaction types (draft)

**Order of replacement:** 58 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Update or delete a transaction type from the list: they share TRANSACTION_TYPE.

- [ ] TTRDM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): TRANSACTION_TYPE (see data-contracts.md).
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
- [ ] TTRDM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-009_
  - _Rules: TTRDM-BR-001, TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-004, TTRDM-BR-006, TTRDM-BR-007, TTRDM-BR-008, TTRDM-BR-010_
  - _After: TTRDM-C01-T1_
- [ ] TTRDM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-005, TTRDM-REQ-F-008, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
  - _Rules: TTRDM-BR-005, TTRDM-BR-009, TTRDM-BR-011, TTRDM-BR-012_
  - _After: TTRDM-C01-T1_
- [ ] TTRDM-C01-T4 [api] Build the scheduled job
  - Build the scheduled job: COBTUPDT in the legacy source.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
  - _Rules: TTRDM-BR-001, TTRDM-BR-002, TTRDM-BR-003, TTRDM-BR-004, TTRDM-BR-005, TTRDM-BR-006, TTRDM-BR-007, TTRDM-BR-008, TTRDM-BR-009, TTRDM-BR-010, TTRDM-BR-011, TTRDM-BR-012_
  - _After: TTRDM-C01-T1, TTRDM-C01-T2, TTRDM-C01-T3_
- [ ] TTRDM-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C01.json: 19 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-001, TTRDM-REQ-F-002, TTRDM-REQ-F-003, TTRDM-REQ-F-004, TTRDM-REQ-F-005, TTRDM-REQ-F-006, TTRDM-REQ-F-007, TTRDM-REQ-F-008, TTRDM-REQ-F-009, TTRDM-REQ-F-010, TTRDM-REQ-N-001_
  - _Criteria: TTRDM-C01-AC-01, TTRDM-C01-AC-02, TTRDM-C01-AC-03, TTRDM-C01-AC-04, TTRDM-C01-AC-05, TTRDM-C01-AC-06, TTRDM-C01-AC-07, TTRDM-C01-AC-08, TTRDM-C01-AC-09, TTRDM-C01-AC-10, TTRDM-C01-AC-11, TTRDM-C01-AC-12, TTRDM-C01-AC-13, TTRDM-C01-AC-14_
  - _Golden cases: TTRDM-C01-GD-01, TTRDM-C01-GD-02, TTRDM-C01-GD-03, TTRDM-C01-GD-04, TTRDM-C01-GD-05, TTRDM-C01-GD-06, TTRDM-C01-GD-07, TTRDM-C01-GD-08, TTRDM-C01-GD-09, TTRDM-C01-GD-10, TTRDM-C01-GD-11, TTRDM-C01-GD-12, TTRDM-C01-GD-13, TTRDM-C01-GD-14, TTRDM-C01-GD-15, TTRDM-C01-GD-16, TTRDM-C01-GD-17, TTRDM-C01-GD-18, TTRDM-C01-GD-19_
  - _After: TTRDM-C01-T1, TTRDM-C01-T2, TTRDM-C01-T3, TTRDM-C01-T4_

## MDLBM-C01 Reload the account master from the account flat file (draft)

**Order of replacement:** 59 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] MDLBM-C01-T1 [api] Build the scheduled job
  - MDLBM-BR-001: A scheduled reload job first empties or recreates the account table, keyed on the 11-character account number. If no previous table or data exists, the job carries on without treating that as an error.
  - MDLBM-BR-002: Bulk-insert every record of the account source file into the emptied account table, without blocking other readers of the source file.
  - _Requirements: MDLBM-REQ-F-001, MDLBM-REQ-F-002_
  - _Rules: MDLBM-BR-001, MDLBM-BR-002_
- [ ] MDLBM-C01-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-001, MDLBM-REQ-F-002_
  - _Criteria: MDLBM-C01-AC-01, MDLBM-C01-AC-02_
  - _After: MDLBM-C01-T1_

## MDLBM-C02 Reload the card master and its account index (draft)

**Order of replacement:** 60 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] MDLBM-C02-T1 [api] Build the scheduled job
  - MDLBM-BR-003: A scheduled job puts card access in the online application into maintenance (or takes a lock) and empties or recreates the card table, keyed on the 16-character card number. It then bulk-loads every record from the card source file and re-enables online card access.
  - MDLBM-BR-004: Give the card table a non-unique secondary index on account ID, built or refreshed after the load, so that cards can be listed by account.
  - _Requirements: MDLBM-REQ-F-003, MDLBM-REQ-F-004_
  - _Rules: MDLBM-BR-003, MDLBM-BR-004_
- [ ] MDLBM-C02-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-003, MDLBM-REQ-F-004_
  - _Criteria: MDLBM-C02-AC-01, MDLBM-C02-AC-02_
  - _After: MDLBM-C02-T1_
- [ ] MDLBM-C02-T3 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-003, MDLBM-REQ-F-004_
  - _After: MDLBM-C02-T1_

## MDLBM-C03 Reload the customer master from the customer flat file (draft)

**Order of replacement:** 61 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk.

- [ ] MDLBM-C03-T1 [api] Build the scheduled job
  - MDLBM-BR-005: A scheduled reload job empties or recreates the customer table, keyed on the 9-character customer ID, and bulk-inserts every record from the customer source file.
  - MDLBM-BR-006: Before the load, the job switches online customer access to maintenance (or takes an exclusive lock). It switches access back on after the load, and the online application must handle the unavailable state.
  - _Requirements: MDLBM-REQ-F-005, MDLBM-REQ-F-006_
  - _Rules: MDLBM-BR-005, MDLBM-BR-006_
- [ ] MDLBM-C03-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-005, MDLBM-REQ-F-006_
  - _Criteria: MDLBM-C03-AC-01, MDLBM-C03-AC-02, MDLBM-C03-AC-03_
  - _After: MDLBM-C03-T1_
- [ ] MDLBM-C03-T3 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-005, MDLBM-REQ-F-006_
  - _After: MDLBM-C03-T1_

## MDLBM-C04 Index the card cross-reference by account (draft)

**Order of replacement:** 62 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] MDLBM-C04-T1 [api] Within MDLBM-C12 Load card cross-reference into keyed store: build the scheduled job
  - Build this inside MDLBM-C12 Load card cross-reference into keyed store, not as a step of its own: this capability only moves or prepares data for it.
  - MDLBM-BR-007: Give the card cross-reference table a non-unique secondary index on account number, maintained automatically by the database as rows change.
  - _Requirements: MDLBM-REQ-F-007_
  - _Rules: MDLBM-BR-007_
- [ ] MDLBM-C04-T2 [test-generation] Within MDLBM-C12 Load card cross-reference into keyed store: write a test for every acceptance criterion
  - Build this inside MDLBM-C12 Load card cross-reference into keyed store, not as a step of its own: this capability only moves or prepares data for it.
  - 1 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-007_
  - _Criteria: MDLBM-C04-AC-01_
  - _After: MDLBM-C04-T1_
- [ ] MDLBM-C04-T3 [compliance] Within MDLBM-C12 Load card cross-reference into keyed store: review the handling of card data
  - Build this inside MDLBM-C12 Load card cross-reference into keyed store, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-007_
  - _After: MDLBM-C04-T1_

## MDLBM-C12 Load card cross-reference into keyed store (draft)

**Order of replacement:** 63 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] MDLBM-C12-T1 [api] Build the scheduled job
  - MDLBM-BR-061: A scheduled reload job drops or truncates the cross-reference table and its account index, carrying on if they are absent, and recreates the table keyed on the 16-character card number.
  - MDLBM-BR-062: Bulk-insert every record of the cross-reference source file into the new table, using shared (non-exclusive) reads of the source.
  - _Requirements: MDLBM-REQ-F-042, MDLBM-REQ-F-043, MDLBM-REQ-F-044, MDLBM-REQ-F-045, MDLBM-REQ-N-004_
  - _Rules: MDLBM-BR-061, MDLBM-BR-062_
- [ ] MDLBM-C12-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-042, MDLBM-REQ-F-043, MDLBM-REQ-F-044, MDLBM-REQ-F-045, MDLBM-REQ-N-004_
  - _Criteria: MDLBM-C12-AC-01, MDLBM-C12-AC-02, MDLBM-C12-AC-03, MDLBM-C12-AC-04_
  - _After: MDLBM-C12-T1_
- [ ] MDLBM-C12-T3 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-042, MDLBM-REQ-F-043, MDLBM-REQ-F-044, MDLBM-REQ-F-045, MDLBM-REQ-N-004_
  - _After: MDLBM-C12-T1_

## CAPAM-C20 Run the pending authorization database unload job (draft)

**Order of replacement:** 64 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk.

- [ ] CAPAM-C20-T1 [business-rules] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: implement error handling and messages
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-176, CAPAM-REQ-N-011_
  - _Rules: CAPAM-BR-192_
- [ ] CAPAM-C20-T2 [api] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: build the scheduled job
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - CAPAM-BR-190: The scheduled unload job replaces the previous root and child extracts. It should write to new names and swap them in on success rather than deleting first, and it must not fail when no previous extracts exist.
  - CAPAM-BR-191: The job runs the unload of #19 with read-only access to the live store while online work continues. It writes summaries (100-byte records) and authorizations with their account number (206-byte records) to the two new extracts.
  - _Requirements: CAPAM-REQ-F-174, CAPAM-REQ-F-175_
  - _Rules: CAPAM-BR-190, CAPAM-BR-191_
  - _After: CAPAM-C20-T1_
- [ ] CAPAM-C20-T3 [test-generation] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: write a test for every acceptance criterion, and run the golden dataset
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C20.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-174, CAPAM-REQ-F-175, CAPAM-REQ-F-176, CAPAM-REQ-N-011_
  - _Criteria: CAPAM-C20-AC-01, CAPAM-C20-AC-02, CAPAM-C20-AC-03, CAPAM-C20-AC-04_
  - _Golden cases: CAPAM-C20-GD-01, CAPAM-C20-GD-02_
  - _After: CAPAM-C20-T1, CAPAM-C20-T2_
- [ ] CAPAM-C20-T4 [compliance] Within CAPAM-C19 Unload pending authorization summaries and details to extract files: review the handling of card data
  - Build this inside CAPAM-C19 Unload pending authorization summaries and details to extract files, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-174, CAPAM-REQ-F-175, CAPAM-REQ-F-176, CAPAM-REQ-N-011_
  - _After: CAPAM-C20-T1, CAPAM-C20-T2_

## CAPAM-C21 Run the pending authorization GSAM unload job (draft)

**Order of replacement:** 65 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk.

- [ ] CAPAM-C21-T1 [api] Within CAPAM-C17 Extract pending authorizations to summary and detail files: build the scheduled job
  - Build this inside CAPAM-C17 Extract pending authorizations to summary and detail files, not as a step of its own: this capability only moves or prepares data for it.
  - CAPAM-BR-193: The scheduled job runs the extract of #17 with read-only access to the live store, writing summaries to the root recovery file and authorizations to the child recovery file. The file locations are job parameters.
  - CAPAM-BR-194: The job checks at the start that both recovery files exist and fails if they do not. It holds an exclusive lock on them for the whole run and never deletes or rotates them, even when the run fails.
  - _Requirements: CAPAM-REQ-F-177, CAPAM-REQ-N-012_
  - _Rules: CAPAM-BR-193, CAPAM-BR-194_
- [ ] CAPAM-C21-T2 [test-generation] Within CAPAM-C17 Extract pending authorizations to summary and detail files: write a test for every acceptance criterion
  - Build this inside CAPAM-C17 Extract pending authorizations to summary and detail files, not as a step of its own: this capability only moves or prepares data for it.
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: CAPAM-REQ-F-177, CAPAM-REQ-N-012_
  - _Criteria: CAPAM-C21-AC-01, CAPAM-C21-AC-02_
  - _After: CAPAM-C21-T1_
- [ ] CAPAM-C21-T3 [compliance] Within CAPAM-C17 Extract pending authorizations to summary and detail files: review the handling of card data
  - Build this inside CAPAM-C17 Extract pending authorizations to summary and detail files, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-177, CAPAM-REQ-N-012_
  - _After: CAPAM-C21-T1_

## DTPIP-C08 Combine and reload the transaction master (draft)

**Order of replacement:** 66 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] DTPIP-C08-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTPIP-REQ-F-045, DTPIP-REQ-F-047_
  - _Rules: DTPIP-BR-050, DTPIP-BR-052_
- [ ] DTPIP-C08-T2 [api] Build the scheduled job
  - DTPIP-BR-049: A scheduled step that takes the latest backup of posted transactions and the latest system-generated (interest) transactions and merges them in transaction ID order. In a database this is an insert of the system transactions into the transaction table keyed by transaction ID.
  - DTPIP-BR-051: Load every combined transaction into the transaction store keyed by transaction ID, as one transactional bulk load.
  - DTPIP-BR-053: A one-off initial load (data migration) of the transaction store from the initial daily transaction data, keyed by transaction ID.
  - DTPIP-BR-054: A non-unique secondary index on the transaction's processed timestamp, kept up to date by the database rather than rebuilt after each load.
  - _Requirements: DTPIP-REQ-F-044, DTPIP-REQ-F-046, DTPIP-REQ-F-048, DTPIP-REQ-F-049_
  - _Rules: DTPIP-BR-049, DTPIP-BR-051, DTPIP-BR-053, DTPIP-BR-054_
  - _After: DTPIP-C08-T1_
- [ ] DTPIP-C08-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C08.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-044, DTPIP-REQ-F-045, DTPIP-REQ-F-046, DTPIP-REQ-F-047, DTPIP-REQ-F-048, DTPIP-REQ-F-049_
  - _Criteria: DTPIP-C08-AC-01, DTPIP-C08-AC-02, DTPIP-C08-AC-03, DTPIP-C08-AC-04, DTPIP-C08-AC-05, DTPIP-C08-AC-06_
  - _Golden cases: DTPIP-C08-GD-01, DTPIP-C08-GD-02_
  - _After: DTPIP-C08-T1, DTPIP-C08-T2_
- [ ] DTPIP-C08-T4 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-044, DTPIP-REQ-F-045, DTPIP-REQ-F-046, DTPIP-REQ-F-047, DTPIP-REQ-F-048, DTPIP-REQ-F-049_
  - _After: DTPIP-C08-T1, DTPIP-C08-T2_

## DTRB-C02 Select the period's transactions sorted by card (draft)

**Order of replacement:** 67 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk.

- [ ] DTRB-C02-T1 [business-rules] Within DTRB-C04 Print transaction details with page, account and grand totals: implement the business rules
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - Keep each business rule exactly as specified.
  - _Requirements: DTRB-REQ-F-004_
  - _Rules: DTRB-BR-004_
- [ ] DTRB-C02-T2 [business-rules] Within DTRB-C04 Print transaction details with page, account and grand totals: implement error handling and messages
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTRB-REQ-F-006, DTRB-REQ-F-007_
  - _Rules: DTRB-BR-006_
- [ ] DTRB-C02-T3 [api] Within DTRB-C04 Print transaction details with page, account and grand totals: build the scheduled job
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - DTRB-BR-005: The report needs its input in ascending card number order. A query against the latest backup, filtered on processing date and ordered by card number, is enough. The selected transactions keep the same fields as the backup, and no separate stored copy is needed unless it is wanted for re-runs.
  - DTRB-BR-007: The report step runs only after the selection succeeds, as the next step of the same scheduled job. It needs keyed lookups to the card-to-account cross-reference, the transaction types and the transaction categories, and it reads the reporting start and end dates from the date parameter.
  - DTRB-BR-008: Store each run's report as a new, retained report version in a fixed-width printable layout of 133-character lines. Publish it only when the run succeeds and discard it when the run fails, so readers never see a partial report.
  - _Requirements: DTRB-REQ-F-005, DTRB-REQ-F-008, DTRB-REQ-F-009_
  - _Rules: DTRB-BR-005, DTRB-BR-007, DTRB-BR-008_
  - _After: DTRB-C02-T1, DTRB-C02-T2_
- [ ] DTRB-C02-T4 [test-generation] Within DTRB-C04 Print transaction details with page, account and grand totals: write a test for every acceptance criterion, and run the golden dataset
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C02.json: 5 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTRB-REQ-F-004, DTRB-REQ-F-005, DTRB-REQ-F-006, DTRB-REQ-F-007, DTRB-REQ-F-008, DTRB-REQ-F-009_
  - _Criteria: DTRB-C02-AC-01, DTRB-C02-AC-02, DTRB-C02-AC-03, DTRB-C02-AC-04, DTRB-C02-AC-05, DTRB-C02-AC-06, DTRB-C02-AC-07, DTRB-C02-AC-08, DTRB-C02-AC-09_
  - _Golden cases: DTRB-C02-GD-01, DTRB-C02-GD-02, DTRB-C02-GD-03, DTRB-C02-GD-04, DTRB-C02-GD-05_
  - _After: DTRB-C02-T1, DTRB-C02-T2, DTRB-C02-T3_
- [ ] DTRB-C02-T5 [compliance] Within DTRB-C04 Print transaction details with page, account and grand totals: review the handling of card data
  - Build this inside DTRB-C04 Print transaction details with page, account and grand totals, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTRB-REQ-F-004, DTRB-REQ-F-005, DTRB-REQ-F-006, DTRB-REQ-F-007, DTRB-REQ-F-008, DTRB-REQ-F-009_
  - _After: DTRB-C02-T1, DTRB-C02-T2, DTRB-C02-T3_

## TTRDM-C14 Set up reference data backup generations (draft)

**Order of replacement:** 68 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] TTRDM-C14-T1 [api] Build the scheduled job
  - TTRDM-BR-151: A step in the scheduled backup job copies the current disclosure group reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
  - TTRDM-BR-152: A step in the scheduled backup job copies the current transaction category reference data into a new, registered backup version. The step runs only if every earlier step succeeded and is skipped otherwise.
  - TTRDM-BR-153: The job sets up versioned backup storage for transaction types that keeps up to 5 versions, then copies the current transaction type reference data into a new version. The copy runs only if setting up the storage succeeded and is skipped otherwise.
  - _Requirements: TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139_
  - _Rules: TTRDM-BR-151, TTRDM-BR-152, TTRDM-BR-153_
- [ ] TTRDM-C14-T2 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C14.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139_
  - _Criteria: TTRDM-C14-AC-01, TTRDM-C14-AC-02, TTRDM-C14-AC-03, TTRDM-C14-AC-04, TTRDM-C14-AC-05, TTRDM-C14-AC-06_
  - _Golden cases: TTRDM-C14-GD-01, TTRDM-C14-GD-02, TTRDM-C14-GD-03_
  - _After: TTRDM-C14-T1_

## TTRDM-C15 Run batch transaction type maintenance (draft)

**Order of replacement:** 69 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] TTRDM-C15-T1 [api] Build the scheduled job
  - TTRDM-BR-154: A scheduled or on-demand batch job reads the request file and applies each request to the transaction type table in the application's database. It opens the request file read-only and shared, so other jobs can still read it.
  - TTRDM-BR-155: The job needs a parser for the request file layout: an action code in position 1 (A, D, U or *), a 2-digit numeric type code in positions 2-3, and a description in positions 4-53. The layout can be replaced by a structured import format, as long as each request still carries the same three fields.
  - _Requirements: TTRDM-REQ-F-140, TTRDM-REQ-F-141_
  - _Rules: TTRDM-BR-154, TTRDM-BR-155_
- [ ] TTRDM-C15-T2 [test-generation] Write a test for every acceptance criterion
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: TTRDM-REQ-F-140, TTRDM-REQ-F-141_
  - _Criteria: TTRDM-C15-AC-01, TTRDM-C15-AC-02, TTRDM-C15-AC-03, TTRDM-C15-AC-04_
  - _After: TTRDM-C15-T1_

## TTRDM-C16 Extract transaction types and categories to reference files (draft)

**Order of replacement:** 70 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] TTRDM-C16-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TTRDM-REQ-F-145, TTRDM-REQ-F-147_
  - _Rules: TTRDM-BR-159, TTRDM-BR-161_
- [ ] TTRDM-C16-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TTRDM-REQ-F-149_
  - _Rules: TTRDM-BR-160, TTRDM-BR-163_
- [ ] TTRDM-C16-T3 [api] Build the scheduled job
  - TTRDM-BR-156: The first step of the scheduled extract job copies the current transaction type reference file into versioned backup storage that keeps the last 5 versions.
  - TTRDM-BR-157: Once the transaction type backup succeeds, the job copies the current transaction category reference file into its own versioned backup storage that keeps the last 5 versions.
  - TTRDM-BR-158: Only once both backups have succeeded does the job remove the previous transaction type and category reference files, so the new extracts can take their place. An atomic replace that keeps the old file until the new one is ready serves the same purpose.
  - TTRDM-BR-160: The transaction type extract writes fixed-width 60-character records (2-character type code, 50-character description, '00000000'). It writes to a temporary location and publishes the file only when the step completes, removing it if the step fails.
  - TTRDM-BR-162: The transaction category extract writes fixed-width 60-character records (2-character type code, 4-character category code, 50-character description, '0000') in the layout the downstream load expects.
  - _Requirements: TTRDM-REQ-F-142, TTRDM-REQ-F-143, TTRDM-REQ-F-144, TTRDM-REQ-F-146, TTRDM-REQ-F-148_
  - _Rules: TTRDM-BR-156, TTRDM-BR-157, TTRDM-BR-158, TTRDM-BR-160, TTRDM-BR-162_
  - _After: TTRDM-C16-T1, TTRDM-C16-T2_
- [ ] TTRDM-C16-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C16.json: 10 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TTRDM-REQ-F-142, TTRDM-REQ-F-143, TTRDM-REQ-F-144, TTRDM-REQ-F-145, TTRDM-REQ-F-146, TTRDM-REQ-F-147, TTRDM-REQ-F-148, TTRDM-REQ-F-149_
  - _Criteria: TTRDM-C16-AC-01, TTRDM-C16-AC-02, TTRDM-C16-AC-03, TTRDM-C16-AC-04, TTRDM-C16-AC-05, TTRDM-C16-AC-06, TTRDM-C16-AC-07, TTRDM-C16-AC-08, TTRDM-C16-AC-09, TTRDM-C16-AC-10, TTRDM-C16-AC-11_
  - _Golden cases: TTRDM-C16-GD-01, TTRDM-C16-GD-02, TTRDM-C16-GD-03, TTRDM-C16-GD-04, TTRDM-C16-GD-05, TTRDM-C16-GD-06, TTRDM-C16-GD-07, TTRDM-C16-GD-08, TTRDM-C16-GD-09, TTRDM-C16-GD-10_
  - _After: TTRDM-C16-T1, TTRDM-C16-T2, TTRDM-C16-T3_

## TTRDM-C17 Load transaction types and categories into keyed files (draft)

**Order of replacement:** 71 of 152, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] TTRDM-C17-T1 [api] Build the scheduled job
  - TTRDM-BR-164: Before loading, the job clears or recreates the transaction type lookup, keyed on the 2-character type code. It treats a missing lookup as normal rather than as an error.
  - TTRDM-BR-165: A bulk load copies every record of the transaction type reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes, for example inside one transaction or by swapping in a new table.
  - TTRDM-BR-166: Before loading, the job clears or recreates the transaction category lookup, keyed on the type code plus category code (the first 6 characters). It treats a missing lookup as normal rather than as an error.
  - TTRDM-BR-167: A bulk load copies every record of the transaction category reference file into the keyed lookup. It reads the file without locking others out and blocks other use of the lookup until the load finishes.
  - _Requirements: TTRDM-REQ-F-150, TTRDM-REQ-F-151, TTRDM-REQ-F-152, TTRDM-REQ-F-153_
  - _Rules: TTRDM-BR-164, TTRDM-BR-165, TTRDM-BR-166, TTRDM-BR-167_
- [ ] TTRDM-C17-T2 [test-generation] Write a test for every acceptance criterion
  - 5 acceptance criteria, each a test named by its ID.
  - _Requirements: TTRDM-REQ-F-150, TTRDM-REQ-F-151, TTRDM-REQ-F-152, TTRDM-REQ-F-153_
  - _Criteria: TTRDM-C17-AC-01, TTRDM-C17-AC-02, TTRDM-C17-AC-03, TTRDM-C17-AC-04, TTRDM-C17-AC-05_
  - _After: TTRDM-C17-T1_

## ADER-C01 Extract account master into account extract file (draft)

**Order of replacement:** 72 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] ADER-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-003, ADER-REQ-F-004, ADER-REQ-F-005, ADER-REQ-F-006, ADER-REQ-F-007, ADER-REQ-F-008, ADER-REQ-F-009, ADER-REQ-F-010_
- [ ] ADER-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ADER-BR-008, ADER-BR-009.
  - _Requirements: ADER-REQ-F-003, ADER-REQ-F-008, ADER-REQ-F-009_
  - _Rules: ADER-BR-003, ADER-BR-008, ADER-BR-009_
  - _After: ADER-C01-T1_
- [ ] ADER-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ADER-REQ-F-005, ADER-REQ-F-010_
  - _Rules: ADER-BR-005, ADER-BR-010_
  - _After: ADER-C01-T1_
- [ ] ADER-C01-T4 [api] Build the scheduled job
  - ADER-BR-001: Each run replaces the previous extract outputs: clear or supersede the earlier extract before writing the new one, so consumers never see a mix of old and new data.
  - ADER-BR-002: A scheduled batch job that reads all accounts read-only (without blocking online use) and writes three outputs: the account extract, the balance array extract and the status/balance extract. Write them atomically, e.g. to staging and publish on success, so a failed run leaves no partial outputs.
  - ADER-BR-004: Iterate over all accounts in key order and finish normally when none remain; release the account source at the end.
  - ADER-BR-006: Map each account's attributes field for field into the extract record, with no recalculation or rounding.
  - ADER-BR-007: Format the reissue date as YYYYMMDD in the extract with an ordinary date formatter. No separate date-conversion service is needed; keep the field 10 characters wide if consumers expect that layout.
  - ADER-BR-008: Agreed behaviour: when the account's current-cycle debit is zero, the extract's current-cycle debit is the constant 2525.00. Put it in a named, documented constant so it can be found and confirmed.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-004, ADER-REQ-F-006, ADER-REQ-F-007_
  - _Rules: ADER-BR-001, ADER-BR-002, ADER-BR-004, ADER-BR-006, ADER-BR-007_
  - _After: ADER-C01-T1, ADER-C01-T2, ADER-C01-T3_
- [ ] ADER-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ADER-C01.json: 7 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-003, ADER-REQ-F-004, ADER-REQ-F-005, ADER-REQ-F-006, ADER-REQ-F-007, ADER-REQ-F-008, ADER-REQ-F-009, ADER-REQ-F-010_
  - _Criteria: ADER-C01-AC-01, ADER-C01-AC-02, ADER-C01-AC-03, ADER-C01-AC-04, ADER-C01-AC-05, ADER-C01-AC-06, ADER-C01-AC-07, ADER-C01-AC-08, ADER-C01-AC-09, ADER-C01-AC-10, ADER-C01-AC-11, ADER-C01-AC-12, ADER-C01-AC-13_
  - _Golden cases: ADER-C01-GD-01, ADER-C01-GD-02, ADER-C01-GD-03, ADER-C01-GD-04, ADER-C01-GD-05, ADER-C01-GD-06, ADER-C01-GD-07_
  - _After: ADER-C01-T1, ADER-C01-T2, ADER-C01-T3, ADER-C01-T4_
- [ ] ADER-C01-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-001, ADER-REQ-F-002, ADER-REQ-F-003, ADER-REQ-F-004, ADER-REQ-F-005, ADER-REQ-F-006, ADER-REQ-F-007, ADER-REQ-F-008, ADER-REQ-F-009, ADER-REQ-F-010_
  - _After: ADER-C01-T1, ADER-C01-T2, ADER-C01-T3, ADER-C01-T4_

## ADER-C02 Build account balance array record (draft)

**Order of replacement:** 73 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CODATECN, CVACT01Y.

- [ ] ADER-C02-T1 [data] Within ADER-C01 Extract account master into account extract file: model the data the capability reads and writes
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ADER-REQ-F-011_
- [ ] ADER-C02-T2 [api] Within ADER-C01 Extract account master into account extract file: build the scheduled job
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - ADER-BR-011: Write one array-form record per account in the extract run: slots 1 and 2 hold the account ID and current balance with debits 1005.00 and 1525.00, and slot 3 holds balance -1025.00 and debit -2500.00. These fixed values are agreed behaviour; keep them as named constants.
  - _Requirements: ADER-REQ-F-011_
  - _Rules: ADER-BR-011_
  - _After: ADER-C02-T1_
- [ ] ADER-C02-T3 [test-generation] Within ADER-C01 Extract account master into account extract file: write a test for every acceptance criterion
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: ADER-REQ-F-011_
  - _Criteria: ADER-C02-AC-01, ADER-C02-AC-02_
  - _After: ADER-C02-T1, ADER-C02-T2_
- [ ] ADER-C02-T4 [compliance] Within ADER-C01 Extract account master into account extract file: review the handling of money
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-011_
  - _After: ADER-C02-T1, ADER-C02-T2_

## ADER-C03 Write variable-length account status and balance records (draft)

**Order of replacement:** 74 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CODATECN, CVACT01Y.

- [ ] ADER-C03-T1 [data] Within ADER-C01 Extract account master into account extract file: model the data the capability reads and writes
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - Working records it passes or builds: CODATECN.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014, ADER-REQ-F-015_
- [ ] ADER-C03-T2 [business-rules] Within ADER-C01 Extract account master into account extract file: implement error handling and messages
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ADER-REQ-F-015_
  - _Rules: ADER-BR-015_
  - _After: ADER-C03-T1_
- [ ] ADER-C03-T3 [api] Within ADER-C01 Extract account master into account extract file: build the scheduled job
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - ADER-BR-012: Keep the account's original reissue date available during extraction so the balance record can take its 4-digit year from it, separately from the reformatted date in the main extract.
  - ADER-BR-013: Write a 12-character status record per account (account ID and active status) to the variable-length output, which allows records of different lengths.
  - ADER-BR-014: After the status record, write a 39-character balance record per account (account ID, current balance, credit limit, reissue year) to the same output, so each account's two records stay adjacent and in order.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014_
  - _Rules: ADER-BR-012, ADER-BR-013, ADER-BR-014_
  - _After: ADER-C03-T1, ADER-C03-T2_
- [ ] ADER-C03-T4 [test-generation] Within ADER-C01 Extract account master into account extract file: write a test for every acceptance criterion
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - 4 acceptance criteria, each a test named by its ID.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014, ADER-REQ-F-015_
  - _Criteria: ADER-C03-AC-01, ADER-C03-AC-02, ADER-C03-AC-03, ADER-C03-AC-04_
  - _After: ADER-C03-T1, ADER-C03-T2, ADER-C03-T3_
- [ ] ADER-C03-T5 [compliance] Within ADER-C01 Extract account master into account extract file: review the handling of money
  - Build this inside ADER-C01 Extract account master into account extract file, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-012, ADER-REQ-F-013, ADER-REQ-F-014, ADER-REQ-F-015_
  - _After: ADER-C03-T1, ADER-C03-T2, ADER-C03-T3_

## APPA-C01 Find the account to update (draft)

**Order of replacement:** 75 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
- [ ] APPA-C01-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-005_
  - _Rules: APPA-BR-001, APPA-BR-002, APPA-BR-003, APPA-BR-006_
  - _After: APPA-C01-T1_
- [ ] APPA-C01-T3 [api] Build the services behind the screens
  - APPA-BR-004: The search request needs one account-number input; a blank value or the placeholder '*' is normalised to 'no account number' before validation, any other value becomes the lookup key.
  - APPA-BR-005: While the update is in its 'awaiting account' state the request model binds only the account number; the search form shows no editable detail fields, and any other submitted fields are dropped server-side.
  - _Requirements: APPA-REQ-F-003, APPA-REQ-F-004_
  - _Rules: APPA-BR-004, APPA-BR-005_
  - _After: APPA-C01-T1, APPA-C01-T2_
- [ ] APPA-C01-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Find account"
  - search "Account number": Blank: 'No input received'; not 11 digits or zero: 'Account Number if supplied must be a 11 digit Non-Zero Number'
  - message "Status"
  - form "Account and customer details"
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
  - _Rules: APPA-BR-001, APPA-BR-002, APPA-BR-003, APPA-BR-004, APPA-BR-005, APPA-BR-006_
  - _After: APPA-C01-T2, APPA-C01-T3_
- [ ] APPA-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C01.json: 5 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
  - _Criteria: APPA-C01-AC-01, APPA-C01-AC-02, APPA-C01-AC-03, APPA-C01-AC-04, APPA-C01-AC-05, APPA-C01-AC-06, APPA-C01-AC-07_
  - _Golden cases: APPA-C01-GD-01, APPA-C01-GD-02, APPA-C01-GD-03, APPA-C01-GD-04, APPA-C01-GD-05_
  - _After: APPA-C01-T1, APPA-C01-T2, APPA-C01-T3, APPA-C01-T4_
- [ ] APPA-C01-T6 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-001, APPA-REQ-F-002, APPA-REQ-F-003, APPA-REQ-F-004, APPA-REQ-F-005_
  - _After: APPA-C01-T1, APPA-C01-T2, APPA-C01-T3, APPA-C01-T4_

## APPA-C02 Keep fetched details as the change baseline (draft)

**Order of replacement:** 76 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
- [ ] APPA-C02-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-008_
  - _Rules: APPA-BR-009_
  - _After: APPA-C02-T1_
- [ ] APPA-C02-T3 [api] Build the services behind the screens
  - APPA-BR-007: Keep a snapshot of the account and customer as read (or their version stamps) in the update session; it is the baseline for change detection and the optimistic-concurrency check at save time. Dates can be held as dates and presented as year/month/day parts.
  - APPA-BR-008: Expose the selected account context (account number, customer number, customer names, account status, card number) in shared navigation state or as route parameters so the next screen opens on the same account without re-searching.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007_
  - _Rules: APPA-BR-007, APPA-BR-008_
  - _After: APPA-C02-T1, APPA-C02-T2_
- [ ] APPA-C02-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Fetch account"
  - button "Save changes": Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
  - _Rules: APPA-BR-007, APPA-BR-008, APPA-BR-009_
  - _After: APPA-C02-T2, APPA-C02-T3_
- [ ] APPA-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C02.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
  - _Criteria: APPA-C02-AC-01, APPA-C02-AC-02, APPA-C02-AC-03, APPA-C02-AC-04, APPA-C02-AC-05, APPA-C02-AC-06_
  - _Golden cases: APPA-C02-GD-01, APPA-C02-GD-02, APPA-C02-GD-03_
  - _After: APPA-C02-T1, APPA-C02-T2, APPA-C02-T3, APPA-C02-T4_
- [ ] APPA-C02-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-006, APPA-REQ-F-007, APPA-REQ-F-008_
  - _After: APPA-C02-T1, APPA-C02-T2, APPA-C02-T3, APPA-C02-T4_

## APPA-C03 Enter changes to account and customer details (draft)

**Order of replacement:** 77 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021_
- [ ] APPA-C03-T2 [api] Build the services behind the screens
  - APPA-BR-010: Date of birth input binds year, month and day separately (or a date picker producing them); blank or '*' in a part maps to an empty part before validation.
  - APPA-BR-011: Account group input: normalise blank or '*' to empty; otherwise bind the entered group as the proposed value.
  - APPA-BR-012: Secondary phone binds as area code, exchange and line parts; each blank or '*' part maps to empty.
  - APPA-BR-013: One shared phone-input normaliser for both primary and secondary phones, applied per part (area code, exchange, line).
  - APPA-BR-014: Primary phone binds as area code, prefix and line number parts; a blank or '*' part clears that part of the proposed value rather than keeping an earlier entry.
  - APPA-BR-015: Country code input: normalise blank or '*' to empty; the field is read-only on the edit form (see capability #7), so in practice it carries the value shown.
  - APPA-BR-016: ZIP code input: normalise blank or '*' to empty; otherwise bind the entered text as the proposed ZIP for later numeric and state-match checks.
  - APPA-BR-017: State code input: normalise blank or '*' to empty; otherwise bind the entered code as the proposed state.
  - APPA-BR-018: Model city as its own field on the customer (it is stored as the third address line today); normalise blank or '*' to empty.
  - APPA-BR-019: Address line 2 input: normalise blank or '*' to empty; otherwise bind the entered text.
  - APPA-BR-020: Address line 1 input: normalise blank or '*' to empty, so the required-field check can reject it.
  - APPA-BR-021: First, middle and last name inputs: normalise blank or '*' to empty independently for each name.
  - APPA-BR-022: SSN binds as three parts; a blank or '*' part clears that part of the proposed value. Treat the SSN as sensitive data (masked display, restricted logging).
  - APPA-BR-023: Funds transfer (EFT) account input: normalise blank or '*' to empty; otherwise bind the entered code.
  - APPA-BR-024: Primary card holder indicator input: normalise blank or '*' to empty; a Y/N control can make the empty case explicit.
  - APPA-BR-025: Government-issued ID input: normalise blank or '*' to empty; otherwise bind the entered ID.
  - APPA-BR-026: Account status input: normalise blank or '*' to empty, leaving the Y/N check to report it.
  - APPA-BR-027: Expiry date binds as year, month and day parts; each blank or '*' part maps to empty.
  - APPA-BR-028: Reissue date binds as year, month and day parts; each blank or '*' part maps to empty.
  - APPA-BR-029: Open date binds as year, month and day parts; each blank or '*' part maps to empty.
  - APPA-BR-030: Current balance input: blank or '*' means no amount supplied.
  - APPA-BR-031: Current cycle credit input: blank or '*' means no amount supplied.
  - APPA-BR-032: Current cycle debit input: blank or '*' means no amount supplied.
  - APPA-BR-033: Credit limit input: blank or '*' means no amount supplied.
  - APPA-BR-034: Cash credit limit input: blank or '*' means no amount supplied and clears any previously proposed cash credit limit.
  - APPA-BR-035: Hold each amount as both the raw text and an optional decimal; set the decimal only when a currency parser accepts the text, so an invalid entry can be redisplayed as typed.
  - APPA-BR-036: Current cycle credit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
  - APPA-BR-037: Current cycle debit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
  - APPA-BR-038: Credit limit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
  - APPA-BR-039: Cash credit limit: keep raw text plus a decimal parsed only from a valid currency amount (shared money-input type).
  - APPA-BR-040: Customer number is read-only on the form and taken from the fetched account context, never from client input; the server ignores any submitted customer number.
  - _Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021_
  - _Rules: APPA-BR-010, APPA-BR-011, APPA-BR-012, APPA-BR-013, APPA-BR-014, APPA-BR-015, APPA-BR-016, APPA-BR-017, APPA-BR-018, APPA-BR-019, APPA-BR-020, APPA-BR-021, APPA-BR-022, APPA-BR-023, APPA-BR-024, APPA-BR-025, APPA-BR-026, APPA-BR-027, APPA-BR-028, APPA-BR-029, APPA-BR-030, APPA-BR-031, APPA-BR-032, APPA-BR-033, APPA-BR-034, APPA-BR-035, APPA-BR-036, APPA-BR-037, APPA-BR-038, APPA-BR-039, APPA-BR-040_
  - _After: APPA-C03-T1_
- [ ] APPA-C03-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - radio "Account active": 'Account Status must be supplied.'; 'Account Status must be Y or N.'
  - date "Open Date": 'Open Date : Year must be supplied.', 'Open Date must be 4 digit number.', 'Open Date : Century is not valid.' (years 1900-2099), 'Open Date : Month must be supplied.', 'Open Date: Month must be a number between 1 and 12.', 'Open Date : Day must be supplied.', 'Open Date:day must be a number between 1 and 31.', 'Open Date:Cannot have 31 days in this month.', 'Open Date:Cannot have 30 days in this month.', 'Open Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Expiry Date": 'Expiry Date : Year must be supplied.', 'Expiry Date must be 4 digit number.', 'Expiry Date : Century is not valid.' (years 1900-2099), 'Expiry Date : Month must be supplied.', 'Expiry Date: Month must be a number between 1 and 12.', 'Expiry Date : Day must be supplied.', 'Expiry Date:day must be a number between 1 and 31.', 'Expiry Date:Cannot have 31 days in this month.', 'Expiry Date:Cannot have 30 days in this month.', 'Expiry Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - date "Reissue Date": 'Reissue Date : Year must be supplied.', 'Reissue Date must be 4 digit number.', 'Reissue Date : Century is not valid.' (years 1900-2099), 'Reissue Date : Month must be supplied.', 'Reissue Date: Month must be a number between 1 and 12.', 'Reissue Date : Day must be supplied.', 'Reissue Date:day must be a number between 1 and 31.', 'Reissue Date:Cannot have 31 days in this month.', 'Reissue Date:Cannot have 30 days in this month.', 'Reissue Date:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused
  - money "Credit Limit": Required: 'Credit Limit must be supplied.'; not an amount: 'Credit Limit is not valid'. Negative values and any size are accepted
  - money "Cash Credit Limit": Required: 'Cash Credit Limit must be supplied.'; not an amount: 'Cash Credit Limit is not valid'. Negative values and any size are accepted
  - money "Current Balance": Required: 'Current Balance must be supplied.'; not an amount: 'Current Balance is not valid'. Negative values and any size are accepted
  - money "Current Cycle Credit": Required: 'Current Cycle Credit must be supplied.'; not an amount: 'Current Cycle Credit is not valid'. Negative values and any size are accepted
  - money "Current Cycle Debit": Required: 'Current Cycle Debit must be supplied.'; not an amount: 'Current Cycle Debit is not valid'. Negative values and any size are accepted
  - display "Customer ID"
  - text "First name": 'First Name must be supplied.'; 'First Name can have alphabets only.'
  - text "Middle name (optional)": 'Middle Name can have alphabets only.'
  - text "Last name": 'Last Name must be supplied.'; 'Last Name can have alphabets only.'
  - text "SSN": Each part: '<part> must be supplied.', '<part> must be all numeric.', '<part> must not be zero.'; 'SSN: First 3 chars: should not be 000, 666, or between 900 and 999'
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - text "Government-issued ID"
  - text "Address line 1": 'Address Line 1 must be supplied.'
  - text "Address line 2 (optional)"
  - display "Country"
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - text "EFT account ID": 'EFT Account Id must be supplied.', 'EFT Account Id must be all numeric.', 'EFT Account Id must not be zero.'
  - radio "Primary card holder": 'Primary Card Holder must be supplied.'; 'Primary Card Holder must be Y or N.'
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - _Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021_
  - _Rules: APPA-BR-010, APPA-BR-011, APPA-BR-012, APPA-BR-013, APPA-BR-014, APPA-BR-015, APPA-BR-016, APPA-BR-017, APPA-BR-018, APPA-BR-019, APPA-BR-020, APPA-BR-021, APPA-BR-022, APPA-BR-023, APPA-BR-024, APPA-BR-025, APPA-BR-026, APPA-BR-027, APPA-BR-028, APPA-BR-029, APPA-BR-030, APPA-BR-031, APPA-BR-032, APPA-BR-033, APPA-BR-034, APPA-BR-035, APPA-BR-036, APPA-BR-037, APPA-BR-038, APPA-BR-039, APPA-BR-040_
  - _After: APPA-C03-T2_
- [ ] APPA-C03-T4 [test-generation] Write a test for every acceptance criterion
  - 35 acceptance criteria, each a test named by its ID.
  - _Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021_
  - _Criteria: APPA-C03-AC-01, APPA-C03-AC-02, APPA-C03-AC-03, APPA-C03-AC-04, APPA-C03-AC-05, APPA-C03-AC-06, APPA-C03-AC-07, APPA-C03-AC-08, APPA-C03-AC-09, APPA-C03-AC-10, APPA-C03-AC-11, APPA-C03-AC-12, APPA-C03-AC-13, APPA-C03-AC-14, APPA-C03-AC-15, APPA-C03-AC-16, APPA-C03-AC-17, APPA-C03-AC-18, APPA-C03-AC-19, APPA-C03-AC-20, APPA-C03-AC-21, APPA-C03-AC-22, APPA-C03-AC-23, APPA-C03-AC-24, APPA-C03-AC-25, APPA-C03-AC-26, APPA-C03-AC-27, APPA-C03-AC-28, APPA-C03-AC-29, APPA-C03-AC-30, APPA-C03-AC-31, APPA-C03-AC-32, APPA-C03-AC-33, APPA-C03-AC-34, APPA-C03-AC-35_
  - _After: APPA-C03-T1, APPA-C03-T2, APPA-C03-T3_
- [ ] APPA-C03-T5 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-009, APPA-REQ-F-010, APPA-REQ-F-011, APPA-REQ-F-012, APPA-REQ-F-013, APPA-REQ-F-014, APPA-REQ-F-015, APPA-REQ-F-016, APPA-REQ-F-017, APPA-REQ-F-018, APPA-REQ-F-019, APPA-REQ-F-020, APPA-REQ-F-021_
  - _After: APPA-C03-T1, APPA-C03-T2, APPA-C03-T3_

## APPA-C04 Validate entered changes before saving (draft)

**Order of replacement:** 78 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029_
- [ ] APPA-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028_
  - _Rules: APPA-BR-041, APPA-BR-042, APPA-BR-043, APPA-BR-044, APPA-BR-045, APPA-BR-046, APPA-BR-047, APPA-BR-048, APPA-BR-049, APPA-BR-050, APPA-BR-051_
  - _After: APPA-C04-T1_
- [ ] APPA-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-029_
  - _Rules: APPA-BR-052_
  - _After: APPA-C04-T1_
- [ ] APPA-C04-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029_
  - _Rules: APPA-BR-041, APPA-BR-042, APPA-BR-043, APPA-BR-044, APPA-BR-045, APPA-BR-046, APPA-BR-047, APPA-BR-048, APPA-BR-049, APPA-BR-050, APPA-BR-051, APPA-BR-052_
  - _After: APPA-C04-T1, APPA-C04-T2, APPA-C04-T3_
- [ ] APPA-C04-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - message "Status"
  - message "Fix these before saving"
  - date "Date of Birth": 'Date of Birth : Year must be supplied.', 'Date of Birth must be 4 digit number.', 'Date of Birth : Century is not valid.' (years 1900-2099), 'Date of Birth : Month must be supplied.', 'Date of Birth: Month must be a number between 1 and 12.', 'Date of Birth : Day must be supplied.', 'Date of Birth:day must be a number between 1 and 31.', 'Date of Birth:Cannot have 31 days in this month.', 'Date of Birth:Cannot have 30 days in this month.', 'Date of Birth:Not a leap year.Cannot have 29 days in this month.'; a date the calendar service rejects is refused; today or later: 'Date of Birth:cannot be in the future '
  - number "FICO score": 'FICO Score must be supplied.', 'FICO Score must be all numeric.', 'FICO Score must not be zero.'; outside 300-850: 'FICO Score: should be between 300 and 850'
  - text "Address line 1": 'Address Line 1 must be supplied.'
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - _Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029_
  - _Rules: APPA-BR-041, APPA-BR-042, APPA-BR-043, APPA-BR-044, APPA-BR-045, APPA-BR-046, APPA-BR-047, APPA-BR-048, APPA-BR-049, APPA-BR-050, APPA-BR-051, APPA-BR-052_
  - _After: APPA-C04-T2, APPA-C04-T3, APPA-C04-T4_
- [ ] APPA-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C04.json: 19 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029_
  - _Criteria: APPA-C04-AC-01, APPA-C04-AC-02, APPA-C04-AC-03, APPA-C04-AC-04, APPA-C04-AC-05, APPA-C04-AC-06, APPA-C04-AC-07, APPA-C04-AC-08, APPA-C04-AC-09, APPA-C04-AC-10, APPA-C04-AC-11, APPA-C04-AC-12, APPA-C04-AC-13, APPA-C04-AC-14, APPA-C04-AC-15_
  - _Golden cases: APPA-C04-GD-01, APPA-C04-GD-02, APPA-C04-GD-03, APPA-C04-GD-04, APPA-C04-GD-05, APPA-C04-GD-06, APPA-C04-GD-07, APPA-C04-GD-08, APPA-C04-GD-09, APPA-C04-GD-10, APPA-C04-GD-11, APPA-C04-GD-12, APPA-C04-GD-13, APPA-C04-GD-14, APPA-C04-GD-15, APPA-C04-GD-16, APPA-C04-GD-17, APPA-C04-GD-18, APPA-C04-GD-19_
  - _After: APPA-C04-T1, APPA-C04-T2, APPA-C04-T3, APPA-C04-T4, APPA-C04-T5_
- [ ] APPA-C04-T7 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-022, APPA-REQ-F-023, APPA-REQ-F-024, APPA-REQ-F-025, APPA-REQ-F-026, APPA-REQ-F-027, APPA-REQ-F-028, APPA-REQ-F-029_
  - _After: APPA-C04-T1, APPA-C04-T2, APPA-C04-T3, APPA-C04-T4, APPA-C04-T5_

## APPA-C05 Move through the account update dialogue (draft)

**Order of replacement:** 79 of 152, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
- [ ] APPA-C05-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _Rules: APPA-BR-058, APPA-BR-059, APPA-BR-060_
  - _After: APPA-C05-T1_
- [ ] APPA-C05-T3 [api] Build the services behind the screens
  - APPA-BR-053: Model the update as an explicit state machine (awaiting account, details shown, changes in error, validated awaiting confirmation, saved, save failed); a submit in any open state runs input binding and checks, computes the next state and re-renders the form. After a completed or failed save the next action starts a fresh search.
  - APPA-BR-054: One submit handler per update session: bind input, validate, decide the next state, return the redrawn form; Back/Exit bypasses it.
  - APPA-BR-055: The default route for a submit is input capture followed by account and customer data checks; only exit and save/cancel actions take other routes.
  - APPA-BR-056: Offer only the actions valid in the current state: Submit always, Back/Exit always, Save only while changes await confirmation, Cancel only once details are fetched; the server treats any other action as Submit.
  - APPA-BR-057: Server-side guard: an action not permitted in the current state (e.g. Save before validation) is handled as Submit rather than rejected.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031_
  - _Rules: APPA-BR-053, APPA-BR-054, APPA-BR-055, APPA-BR-056, APPA-BR-057_
  - _After: APPA-C05-T1, APPA-C05-T2_
- [ ] APPA-C05-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Account and customer details"
  - link "Back to account"
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _Rules: APPA-BR-053, APPA-BR-054, APPA-BR-055, APPA-BR-056, APPA-BR-057, APPA-BR-058, APPA-BR-059, APPA-BR-060_
  - _After: APPA-C05-T2, APPA-C05-T3_
- [ ] APPA-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C05.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _Criteria: APPA-C05-AC-01, APPA-C05-AC-02, APPA-C05-AC-03, APPA-C05-AC-04, APPA-C05-AC-05, APPA-C05-AC-06, APPA-C05-AC-07, APPA-C05-AC-08, APPA-C05-AC-09_
  - _Golden cases: APPA-C05-GD-01, APPA-C05-GD-02, APPA-C05-GD-03, APPA-C05-GD-04, APPA-C05-GD-05, APPA-C05-GD-06, APPA-C05-GD-07, APPA-C05-GD-08, APPA-C05-GD-09_
  - _After: APPA-C05-T1, APPA-C05-T2, APPA-C05-T3, APPA-C05-T4_
- [ ] APPA-C05-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-030, APPA-REQ-F-031, APPA-REQ-F-032, APPA-REQ-F-033, APPA-REQ-F-034_
  - _After: APPA-C05-T1, APPA-C05-T2, APPA-C05-T3, APPA-C05-T4_

## APPA-C07 Edit account and customer details (draft)

**Order of replacement:** 80 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
- [ ] APPA-C07-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Rules: APPA-BR-068, APPA-BR-069_
  - _After: APPA-C07-T1_
- [ ] APPA-C07-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Rules: APPA-BR-068, APPA-BR-069_
  - _After: APPA-C07-T1, APPA-C07-T2_
- [ ] APPA-C07-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - form "Account and customer details"
  - display "Customer ID"
  - display "Country"
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Rules: APPA-BR-068, APPA-BR-069_
  - _After: APPA-C07-T2, APPA-C07-T3_
- [ ] APPA-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C07.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _Criteria: APPA-C07-AC-01, APPA-C07-AC-02, APPA-C07-AC-03, APPA-C07-AC-04_
  - _Golden cases: APPA-C07-GD-01, APPA-C07-GD-02, APPA-C07-GD-03, APPA-C07-GD-04_
  - _After: APPA-C07-T1, APPA-C07-T2, APPA-C07-T3, APPA-C07-T4_
- [ ] APPA-C07-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-040, APPA-REQ-F-041_
  - _After: APPA-C07-T1, APPA-C07-T2, APPA-C07-T3, APPA-C07-T4_

## APPA-C08 Detect changes and decide whether to validate (draft)

**Order of replacement:** 81 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
- [ ] APPA-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-045_
  - _Rules: APPA-BR-070, APPA-BR-071, APPA-BR-073_
  - _After: APPA-C08-T1_
- [ ] APPA-C08-T3 [api] Build the services behind the screens
  - APPA-BR-072: Gate validation on the update state: in 'validated awaiting confirmation' or 'saved' skip the validator and return the form with no field errors.
  - _Requirements: APPA-REQ-F-044_
  - _Rules: APPA-BR-072_
  - _After: APPA-C08-T1, APPA-C08-T2_
- [ ] APPA-C08-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Review changes": Nothing changed: 'No change detected with respect to values fetched.'
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
  - _Rules: APPA-BR-070, APPA-BR-071, APPA-BR-072, APPA-BR-073_
  - _After: APPA-C08-T2, APPA-C08-T3_
- [ ] APPA-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C08.json: 8 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
  - _Criteria: APPA-C08-AC-01, APPA-C08-AC-02, APPA-C08-AC-03, APPA-C08-AC-04, APPA-C08-AC-05_
  - _Golden cases: APPA-C08-GD-01, APPA-C08-GD-02, APPA-C08-GD-03, APPA-C08-GD-04, APPA-C08-GD-05, APPA-C08-GD-06, APPA-C08-GD-07, APPA-C08-GD-08_
  - _After: APPA-C08-T1, APPA-C08-T2, APPA-C08-T3, APPA-C08-T4_
- [ ] APPA-C08-T6 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-042, APPA-REQ-F-043, APPA-REQ-F-044, APPA-REQ-F-045_
  - _After: APPA-C08-T1, APPA-C08-T2, APPA-C08-T3, APPA-C08-T4_

## APPA-C13 Validate account amounts (draft)

**Order of replacement:** 82 of 152, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C13-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
- [ ] APPA-C13-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _Rules: APPA-BR-100, APPA-BR-101, APPA-BR-102_
  - _After: APPA-C13-T1_
- [ ] APPA-C13-T3 [api] Build the services behind the screens
  - APPA-BR-098: Keep each amount field's raw text so it can be shown back as typed. Parse it with a currency-aware parser into a signed decimal with two decimal places, and use only the parsed value for validation and storage.
  - APPA-BR-099: Before validating, turn an empty or '*' amount input into 'not supplied' (null), so the required-field check can tell it apart from a zero amount.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071_
  - _Rules: APPA-BR-098, APPA-BR-099_
  - _After: APPA-C13-T1, APPA-C13-T2_
- [ ] APPA-C13-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - money "Credit Limit": Required: 'Credit Limit must be supplied.'; not an amount: 'Credit Limit is not valid'. Negative values and any size are accepted
  - money "Cash Credit Limit": Required: 'Cash Credit Limit must be supplied.'; not an amount: 'Cash Credit Limit is not valid'. Negative values and any size are accepted
  - money "Current Balance": Required: 'Current Balance must be supplied.'; not an amount: 'Current Balance is not valid'. Negative values and any size are accepted
  - money "Current Cycle Credit": Required: 'Current Cycle Credit must be supplied.'; not an amount: 'Current Cycle Credit is not valid'. Negative values and any size are accepted
  - money "Current Cycle Debit": Required: 'Current Cycle Debit must be supplied.'; not an amount: 'Current Cycle Debit is not valid'. Negative values and any size are accepted
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _Rules: APPA-BR-098, APPA-BR-099, APPA-BR-100, APPA-BR-101, APPA-BR-102_
  - _After: APPA-C13-T2, APPA-C13-T3_
- [ ] APPA-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C13.json: 5 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _Criteria: APPA-C13-AC-01, APPA-C13-AC-02, APPA-C13-AC-03, APPA-C13-AC-04, APPA-C13-AC-05, APPA-C13-AC-06, APPA-C13-AC-07, APPA-C13-AC-08_
  - _Golden cases: APPA-C13-GD-01, APPA-C13-GD-02, APPA-C13-GD-03, APPA-C13-GD-04, APPA-C13-GD-05_
  - _After: APPA-C13-T1, APPA-C13-T2, APPA-C13-T3, APPA-C13-T4_
- [ ] APPA-C13-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-070, APPA-REQ-F-071, APPA-REQ-F-072, APPA-REQ-F-073, APPA-REQ-F-074_
  - _After: APPA-C13-T1, APPA-C13-T2, APPA-C13-T3, APPA-C13-T4_

## APPA-C16 Save confirmed account and customer changes (draft)

**Order of replacement:** 83 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C16-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-088, APPA-REQ-F-089_
- [ ] APPA-C16-T2 [api] Build the services behind the screens
  - APPA-BR-118: Save in one transaction with optimistic concurrency: compare a version (or the values as fetched) for both the account and the customer before writing. Write dates as ISO 'YYYY-MM-DD', built from the validated year, month and day parts.
  - APPA-BR-119: Map the validated form fields onto the account and customer entities without changing them, apart from the date and phone formatting. Put each phone number's three parts together as '(AAA)BBB-CCCC' when it is saved.
  - APPA-BR-120: Store phone numbers in the single canonical form '(AAA)PPP-LLLL', and split it back into its three parts when the edit form is loaded, so formatting round-trips cleanly.
  - _Requirements: APPA-REQ-F-088, APPA-REQ-F-089_
  - _Rules: APPA-BR-118, APPA-BR-119, APPA-BR-120_
  - _After: APPA-C16-T1_
- [ ] APPA-C16-T3 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - button "Save changes": Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values
  - _Requirements: APPA-REQ-F-088, APPA-REQ-F-089_
  - _Rules: APPA-BR-118, APPA-BR-119, APPA-BR-120_
  - _After: APPA-C16-T2_
- [ ] APPA-C16-T4 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: APPA-REQ-F-088, APPA-REQ-F-089_
  - _Criteria: APPA-C16-AC-01, APPA-C16-AC-02_
  - _After: APPA-C16-T1, APPA-C16-T2, APPA-C16-T3_
- [ ] APPA-C16-T5 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-088, APPA-REQ-F-089_
  - _After: APPA-C16-T1, APPA-C16-T2, APPA-C16-T3_

## APPA-C17 Fetch account and customer for update (draft)

**Order of replacement:** 84 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C17-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
- [ ] APPA-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094_
  - _Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125_
  - _After: APPA-C17-T1_
- [ ] APPA-C17-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-095_
  - _Rules: APPA-BR-126_
  - _After: APPA-C17-T1_
- [ ] APPA-C17-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125, APPA-BR-126_
  - _After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3_
- [ ] APPA-C17-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - button "Fetch account"
  - message "Lookup error"
  - button "Discard changes"
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _Rules: APPA-BR-121, APPA-BR-122, APPA-BR-123, APPA-BR-124, APPA-BR-125, APPA-BR-126_
  - _After: APPA-C17-T2, APPA-C17-T3, APPA-C17-T4_
- [ ] APPA-C17-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C17.json: 7 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _Criteria: APPA-C17-AC-01, APPA-C17-AC-02, APPA-C17-AC-03, APPA-C17-AC-04, APPA-C17-AC-05, APPA-C17-AC-06, APPA-C17-AC-07, APPA-C17-AC-08_
  - _Golden cases: APPA-C17-GD-01, APPA-C17-GD-02, APPA-C17-GD-03, APPA-C17-GD-04, APPA-C17-GD-05, APPA-C17-GD-06, APPA-C17-GD-07_
  - _After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3, APPA-C17-T4, APPA-C17-T5_
- [ ] APPA-C17-T7 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-090, APPA-REQ-F-091, APPA-REQ-F-092, APPA-REQ-F-093, APPA-REQ-F-094, APPA-REQ-F-095_
  - _After: APPA-C17-T1, APPA-C17-T2, APPA-C17-T3, APPA-C17-T4, APPA-C17-T5_

## APPA-C19 Confirm and save account and customer changes (draft)

**Order of replacement:** 85 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C19-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
- [ ] APPA-C19-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-113_
  - _Rules: APPA-BR-139, APPA-BR-140, APPA-BR-141, APPA-BR-145, APPA-BR-146_
  - _After: APPA-C19-T1_
- [ ] APPA-C19-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Rules: APPA-BR-142, APPA-BR-143, APPA-BR-144, APPA-BR-147, APPA-BR-148_
  - _After: APPA-C19-T1_
- [ ] APPA-C19-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Rules: APPA-BR-139, APPA-BR-140, APPA-BR-141, APPA-BR-142, APPA-BR-143, APPA-BR-144, APPA-BR-145, APPA-BR-146, APPA-BR-147, APPA-BR-148_
  - _After: APPA-C19-T1, APPA-C19-T2, APPA-C19-T3_
- [ ] APPA-C19-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - dialog "Save these changes?"
  - button "Save changes": Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values
  - message "Save result"
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Rules: APPA-BR-138, APPA-BR-139, APPA-BR-140, APPA-BR-141, APPA-BR-142, APPA-BR-143, APPA-BR-144, APPA-BR-145, APPA-BR-146, APPA-BR-147, APPA-BR-148_
  - _After: APPA-C19-T2, APPA-C19-T3, APPA-C19-T4_
- [ ] APPA-C19-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C19.json: 16 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Criteria: APPA-C19-AC-01, APPA-C19-AC-02, APPA-C19-AC-03, APPA-C19-AC-04, APPA-C19-AC-05, APPA-C19-AC-06, APPA-C19-AC-07, APPA-C19-AC-08, APPA-C19-AC-09, APPA-C19-AC-10_
  - _Golden cases: APPA-C19-GD-01, APPA-C19-GD-02, APPA-C19-GD-03, APPA-C19-GD-04, APPA-C19-GD-05, APPA-C19-GD-06, APPA-C19-GD-07, APPA-C19-GD-08, APPA-C19-GD-09, APPA-C19-GD-10, APPA-C19-GD-11, APPA-C19-GD-12, APPA-C19-GD-13, APPA-C19-GD-14, APPA-C19-GD-15, APPA-C19-GD-16_
  - _After: APPA-C19-T1, APPA-C19-T2, APPA-C19-T3, APPA-C19-T4, APPA-C19-T5_
- [ ] APPA-C19-T7 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _After: APPA-C19-T1, APPA-C19-T2, APPA-C19-T3, APPA-C19-T4, APPA-C19-T5_

## APPA-C22 Navigate the Account View screen (draft)

**Order of replacement:** 86 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C22-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132, APPA-REQ-F-133_
- [ ] APPA-C22-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-130_
  - _Rules: APPA-BR-165_
  - _After: APPA-C22-T1_
- [ ] APPA-C22-T3 [api] Build the services behind the screens
  - APPA-BR-161: Offer only Search and Back controls on the view page. Keyboard shortcuts other than Back submit the search form, so there is no other action to handle.
  - APPA-BR-162: Same as the allowed-actions rule: any unrecognised submit is handled as Search. One form handler is enough.
  - APPA-BR-163: Terminal key folding (PF13–PF24 as PF1–PF12) has no modern equivalent. Bind Back to the Back control and to a single keyboard shortcut (for example Escape).
  - APPA-BR-164: Treat a navigation to the view route from the menu, or with no session navigation state, as a fresh page load: clear any per-page state kept in the session or the route.
  - APPA-BR-168: Keep a navigation context in the user's session (return route, last page, user role). On Back, record Account View as the origin, mark the destination to open fresh and route there, leaving the user's signed-in role unchanged.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-133_
  - _Rules: APPA-BR-161, APPA-BR-162, APPA-BR-163, APPA-BR-164, APPA-BR-168_
  - _After: APPA-C22-T1, APPA-C22-T2_
- [ ] APPA-C22-T4 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - button "Show account"
  - message "Prompt"
  - message "Lookup result"
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132_
  - _Rules: APPA-BR-161, APPA-BR-162, APPA-BR-165, APPA-BR-166, APPA-BR-167_
  - _After: APPA-C22-T2, APPA-C22-T3_
- [ ] APPA-C22-T5 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - message "Session required"
  - _Requirements: APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-132, APPA-REQ-F-133_
  - _Rules: APPA-BR-163, APPA-BR-164, APPA-BR-167, APPA-BR-168_
  - _After: APPA-C22-T2, APPA-C22-T3_
- [ ] APPA-C22-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C22.json: 1 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132, APPA-REQ-F-133_
  - _Criteria: APPA-C22-AC-01, APPA-C22-AC-02, APPA-C22-AC-03, APPA-C22-AC-04, APPA-C22-AC-05, APPA-C22-AC-06, APPA-C22-AC-07, APPA-C22-AC-08, APPA-C22-AC-09, APPA-C22-AC-10_
  - _Golden cases: APPA-C22-GD-01_
  - _After: APPA-C22-T1, APPA-C22-T2, APPA-C22-T3, APPA-C22-T4, APPA-C22-T5_
- [ ] APPA-C22-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-127, APPA-REQ-F-128, APPA-REQ-F-129, APPA-REQ-F-130, APPA-REQ-F-131, APPA-REQ-F-132, APPA-REQ-F-133_
  - _After: APPA-C22-T1, APPA-C22-T2, APPA-C22-T3, APPA-C22-T4, APPA-C22-T5_

## APPA-C23 Look up and display account and customer details (draft)

**Order of replacement:** 87 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C23-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVACT02Y, CVCRD01Y.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
- [ ] APPA-C23-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-N-001_
  - _Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-178, APPA-BR-179_
  - _After: APPA-C23-T1_
- [ ] APPA-C23-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-F-142_
  - _Rules: APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-180_
  - _After: APPA-C23-T1_
- [ ] APPA-C23-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-178, APPA-BR-179, APPA-BR-180_
  - _After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3_
- [ ] APPA-C23-T5 [ui-modernization] Build the screen Account (S-ACCOUNT-VIEW)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-VIEW.
  - button "Show account"
  - message "Lookup result"
  - section "Account"
  - section "Customer"
  - display "SSN"
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _Rules: APPA-BR-169, APPA-BR-170, APPA-BR-171, APPA-BR-172, APPA-BR-173, APPA-BR-174, APPA-BR-175, APPA-BR-176, APPA-BR-177, APPA-BR-178, APPA-BR-179, APPA-BR-180_
  - _After: APPA-C23-T2, APPA-C23-T3, APPA-C23-T4_
- [ ] APPA-C23-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C23.json: 10 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _Criteria: APPA-C23-AC-01, APPA-C23-AC-02, APPA-C23-AC-03, APPA-C23-AC-04, APPA-C23-AC-05, APPA-C23-AC-06, APPA-C23-AC-07, APPA-C23-AC-08, APPA-C23-AC-09, APPA-C23-AC-10, APPA-C23-AC-11, APPA-C23-AC-12, APPA-C23-AC-13_
  - _Golden cases: APPA-C23-GD-01, APPA-C23-GD-02, APPA-C23-GD-03, APPA-C23-GD-04, APPA-C23-GD-05, APPA-C23-GD-06, APPA-C23-GD-07, APPA-C23-GD-08, APPA-C23-GD-09, APPA-C23-GD-10_
  - _After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3, APPA-C23-T4, APPA-C23-T5_
- [ ] APPA-C23-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-134, APPA-REQ-F-135, APPA-REQ-F-136, APPA-REQ-F-137, APPA-REQ-F-138, APPA-REQ-F-139, APPA-REQ-F-140, APPA-REQ-F-141, APPA-REQ-N-001, APPA-REQ-F-142_
  - _After: APPA-C23-T1, APPA-C23-T2, APPA-C23-T3, APPA-C23-T4, APPA-C23-T5_

## APPA-C24 Enter Bill Payment from an active session (draft)

**Order of replacement:** 88 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C24-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
- [ ] APPA-C24-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-N-002_
  - _Rules: APPA-BR-182_
  - _After: APPA-C24-T1_
- [ ] APPA-C24-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-143_
  - _Rules: APPA-BR-181_
  - _After: APPA-C24-T1_
- [ ] APPA-C24-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
  - _Rules: APPA-BR-181, APPA-BR-182_
  - _After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3_
- [ ] APPA-C24-T5 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - form "Account to pay"
  - _Requirements: APPA-REQ-F-143_
  - _Rules: APPA-BR-181_
  - _After: APPA-C24-T2, APPA-C24-T3, APPA-C24-T4_
- [ ] APPA-C24-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - message "Session required"
  - _Requirements: APPA-REQ-N-002_
  - _Rules: APPA-BR-182_
  - _After: APPA-C24-T2, APPA-C24-T3, APPA-C24-T4_
- [ ] APPA-C24-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C24.json: 2 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
  - _Criteria: APPA-C24-AC-01, APPA-C24-AC-02_
  - _Golden cases: APPA-C24-GD-01, APPA-C24-GD-02_
  - _After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3, APPA-C24-T4, APPA-C24-T5, APPA-C24-T6_
- [ ] APPA-C24-T8 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-143, APPA-REQ-N-002_
  - _After: APPA-C24-T1, APPA-C24-T2, APPA-C24-T3, APPA-C24-T4, APPA-C24-T5, APPA-C24-T6_

## APPA-C25 Select account and confirm a bill payment (draft)

**Order of replacement:** 89 of 152, money, security and audit. Money, security or audit, so last: it touches money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C25-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
- [ ] APPA-C25-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-147, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Rules: APPA-BR-183, APPA-BR-184, APPA-BR-186, APPA-BR-187, APPA-BR-189, APPA-BR-190, APPA-BR-191_
  - _After: APPA-C25-T1_
- [ ] APPA-C25-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-146, APPA-REQ-F-148_
  - _Rules: APPA-BR-185, APPA-BR-188_
  - _After: APPA-C25-T1_
- [ ] APPA-C25-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Rules: APPA-BR-183, APPA-BR-184, APPA-BR-185, APPA-BR-186, APPA-BR-187, APPA-BR-188, APPA-BR-189, APPA-BR-190, APPA-BR-191_
  - _After: APPA-C25-T1, APPA-C25-T2, APPA-C25-T3_
- [ ] APPA-C25-T5 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - text "Account ID": Blank: 'Acct ID can NOT be empty...'; unknown: 'Account ID NOT found...'
  - display "Current balance": Zero or less: 'You have nothing to pay...' and Pay is not offered
  - dialog "Pay the balance now?": Only Pay or Cancel can be chosen, so 'Invalid value. Valid values are (Y/N)...' cannot arise
  - button "Pay"
  - button "Cancel"
  - message "Payment result"
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Rules: APPA-BR-183, APPA-BR-184, APPA-BR-185, APPA-BR-186, APPA-BR-187, APPA-BR-188, APPA-BR-189, APPA-BR-190, APPA-BR-191_
  - _After: APPA-C25-T2, APPA-C25-T3, APPA-C25-T4_
- [ ] APPA-C25-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C25.json: 19 cases, 11 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _Criteria: APPA-C25-AC-01, APPA-C25-AC-02, APPA-C25-AC-03, APPA-C25-AC-04, APPA-C25-AC-05, APPA-C25-AC-06, APPA-C25-AC-07, APPA-C25-AC-08, APPA-C25-AC-09, APPA-C25-AC-10, APPA-C25-AC-11_
  - _Golden cases: APPA-C25-GD-01, APPA-C25-GD-02, APPA-C25-GD-03, APPA-C25-GD-04, APPA-C25-GD-05, APPA-C25-GD-06, APPA-C25-GD-07, APPA-C25-GD-08, APPA-C25-GD-09, APPA-C25-GD-10, APPA-C25-GD-11, APPA-C25-GD-12, APPA-C25-GD-13, APPA-C25-GD-14, APPA-C25-GD-15, APPA-C25-GD-16, APPA-C25-GD-17, APPA-C25-GD-18, APPA-C25-GD-19_
  - _After: APPA-C25-T1, APPA-C25-T2, APPA-C25-T3, APPA-C25-T4, APPA-C25-T5_
- [ ] APPA-C25-T7 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-144, APPA-REQ-F-145, APPA-REQ-F-146, APPA-REQ-F-147, APPA-REQ-F-148, APPA-REQ-F-149, APPA-REQ-F-150, APPA-REQ-F-151_
  - _After: APPA-C25-T1, APPA-C25-T2, APPA-C25-T3, APPA-C25-T4, APPA-C25-T5_

## APPA-C26 Post a full-balance bill payment (draft)

**Order of replacement:** 90 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C26-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
- [ ] APPA-C26-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156_
  - _Rules: APPA-BR-192, APPA-BR-193, APPA-BR-194, APPA-BR-195, APPA-BR-196, APPA-BR-197, APPA-BR-198_
  - _After: APPA-C26-T1_
- [ ] APPA-C26-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-157_
  - _Rules: APPA-BR-199_
  - _After: APPA-C26-T1_
- [ ] APPA-C26-T4 [api] Build the services behind the screens
  - APPA-BR-197: The payment needs a keyed lookup from account ID to the card number linked to that account (the card-account link looked up by account rather than by card), so the card number can be stamped on the payment transaction; an index or query on account ID in the card-account link store serves this.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _Rules: APPA-BR-192, APPA-BR-193, APPA-BR-194, APPA-BR-195, APPA-BR-196, APPA-BR-197, APPA-BR-198, APPA-BR-199_
  - _After: APPA-C26-T1, APPA-C26-T2, APPA-C26-T3_
- [ ] APPA-C26-T5 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - dialog "Pay the balance now?": Only Pay or Cancel can be chosen, so 'Invalid value. Valid values are (Y/N)...' cannot arise
  - button "Pay"
  - message "Payment result"
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _Rules: APPA-BR-192, APPA-BR-193, APPA-BR-194, APPA-BR-195, APPA-BR-196, APPA-BR-197, APPA-BR-198, APPA-BR-199_
  - _After: APPA-C26-T2, APPA-C26-T3, APPA-C26-T4_
- [ ] APPA-C26-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C26.json: 8 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _Criteria: APPA-C26-AC-01, APPA-C26-AC-02, APPA-C26-AC-03, APPA-C26-AC-04, APPA-C26-AC-05, APPA-C26-AC-06, APPA-C26-AC-07, APPA-C26-AC-08, APPA-C26-AC-09, APPA-C26-AC-10_
  - _Golden cases: APPA-C26-GD-01, APPA-C26-GD-02, APPA-C26-GD-03, APPA-C26-GD-04, APPA-C26-GD-05, APPA-C26-GD-06, APPA-C26-GD-07, APPA-C26-GD-08_
  - _After: APPA-C26-T1, APPA-C26-T2, APPA-C26-T3, APPA-C26-T4, APPA-C26-T5_
- [ ] APPA-C26-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-152, APPA-REQ-F-153, APPA-REQ-F-154, APPA-REQ-F-155, APPA-REQ-F-156, APPA-REQ-F-157_
  - _After: APPA-C26-T1, APPA-C26-T2, APPA-C26-T3, APPA-C26-T4, APPA-C26-T5_

## APPA-C27 Handle failures while posting a payment (draft)

**Order of replacement:** 91 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] APPA-C27-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
- [ ] APPA-C27-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204_
  - _After: APPA-C27-T1_
- [ ] APPA-C27-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204_
  - _After: APPA-C27-T1, APPA-C27-T2_
- [ ] APPA-C27-T4 [ui-modernization] Build the screen Pay balance (S-BILL-PAYMENT)
  - To the prototype: ui-reference/index.html#/S-BILL-PAYMENT.
  - message "Payment result"
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Rules: APPA-BR-200, APPA-BR-201, APPA-BR-202, APPA-BR-203, APPA-BR-204_
  - _After: APPA-C27-T2, APPA-C27-T3_
- [ ] APPA-C27-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C27.json: 11 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _Criteria: APPA-C27-AC-01, APPA-C27-AC-02, APPA-C27-AC-03, APPA-C27-AC-04, APPA-C27-AC-05_
  - _Golden cases: APPA-C27-GD-01, APPA-C27-GD-02, APPA-C27-GD-03, APPA-C27-GD-04, APPA-C27-GD-05, APPA-C27-GD-06, APPA-C27-GD-07, APPA-C27-GD-08, APPA-C27-GD-09, APPA-C27-GD-10, APPA-C27-GD-11_
  - _After: APPA-C27-T1, APPA-C27-T2, APPA-C27-T3, APPA-C27-T4_
- [ ] APPA-C27-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-158, APPA-REQ-F-159, APPA-REQ-F-160, APPA-REQ-F-161, APPA-REQ-F-162_
  - _After: APPA-C27-T1, APPA-C27-T2, APPA-C27-T3, APPA-C27-T4_

## MDLBM-C05 Export the complete branch data set for migration (draft)

**Order of replacement:** 92 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] MDLBM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-009, MDLBM-REQ-F-010, MDLBM-REQ-F-011, MDLBM-REQ-F-012, MDLBM-REQ-F-013, MDLBM-REQ-F-014, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
- [ ] MDLBM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-009, MDLBM-REQ-F-011, MDLBM-REQ-F-013, MDLBM-REQ-F-014_
  - _Rules: MDLBM-BR-009, MDLBM-BR-011, MDLBM-BR-013, MDLBM-BR-014_
  - _After: MDLBM-C05-T1_
- [ ] MDLBM-C05-T3 [api] Build the scheduled job
  - MDLBM-BR-008: A scheduled export job first clears or recreates its output, then reads the customer, account, cross-reference, transaction and card data without locking other users out. It writes one export file or object and logs its messages to the job log.
  - MDLBM-BR-010: Take the current date and time once when the job starts, format it as 'YYYY-MM-DD HH:MM:SS.00', and pass that one value to every record writer.
  - MDLBM-BR-012: Read each entity with an ORDER BY on its key: customer ID, account ID, card number (cross-reference), transaction ID, card number (card). Streaming or paged reads keep memory bounded.
  - MDLBM-BR-015: Map each customer row to a type 'C' export record holding the listed customer fields, behind the common header (type, timestamp, sequence, branch, region).
  - MDLBM-BR-016: Map each account row to a type 'A' export record holding the listed account fields, behind the common header.
  - MDLBM-BR-017: Map each cross-reference row to a type 'X' export record holding card number, customer ID and account ID, behind the common header.
  - MDLBM-BR-018: Map each transaction row to a type 'T' export record holding the listed transaction fields and both timestamps, behind the common header.
  - MDLBM-BR-019: Map each card row to a type 'D' export record holding card number, account ID, CVV, embossed name, expiry date and active status, behind the common header.
  - MDLBM-BR-020: Copy the account and card active status fields straight through, with no translation or defaulting.
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-010, MDLBM-REQ-F-012, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
  - _Rules: MDLBM-BR-008, MDLBM-BR-010, MDLBM-BR-012, MDLBM-BR-015, MDLBM-BR-016, MDLBM-BR-017, MDLBM-BR-018, MDLBM-BR-019, MDLBM-BR-020_
  - _After: MDLBM-C05-T1, MDLBM-C05-T2_
- [ ] MDLBM-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C05.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-009, MDLBM-REQ-F-010, MDLBM-REQ-F-011, MDLBM-REQ-F-012, MDLBM-REQ-F-013, MDLBM-REQ-F-014, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
  - _Criteria: MDLBM-C05-AC-01, MDLBM-C05-AC-02, MDLBM-C05-AC-03, MDLBM-C05-AC-04, MDLBM-C05-AC-05, MDLBM-C05-AC-06, MDLBM-C05-AC-07, MDLBM-C05-AC-08, MDLBM-C05-AC-09, MDLBM-C05-AC-10, MDLBM-C05-AC-11, MDLBM-C05-AC-12, MDLBM-C05-AC-13, MDLBM-C05-AC-14, MDLBM-C05-AC-15, MDLBM-C05-AC-16_
  - _Golden cases: MDLBM-C05-GD-01, MDLBM-C05-GD-02, MDLBM-C05-GD-03, MDLBM-C05-GD-04, MDLBM-C05-GD-05_
  - _After: MDLBM-C05-T1, MDLBM-C05-T2, MDLBM-C05-T3_
- [ ] MDLBM-C05-T5 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-008, MDLBM-REQ-F-009, MDLBM-REQ-F-010, MDLBM-REQ-F-011, MDLBM-REQ-F-012, MDLBM-REQ-F-013, MDLBM-REQ-F-014, MDLBM-REQ-F-015, MDLBM-REQ-F-016, MDLBM-REQ-F-017, MDLBM-REQ-F-018, MDLBM-REQ-F-019, MDLBM-REQ-F-020_
  - _After: MDLBM-C05-T1, MDLBM-C05-T2, MDLBM-C05-T3_

## MDLBM-C06 Stop the export on any file error (draft)

**Order of replacement:** 93 of 152, money, security and audit. Money, security or audit, so last: it touches audit; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] MDLBM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
- [ ] MDLBM-C06-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _Rules: MDLBM-BR-021, MDLBM-BR-022, MDLBM-BR-023_
  - _After: MDLBM-C06-T1_
- [ ] MDLBM-C06-T3 [api] Build the scheduled job
  - Build the scheduled job: CBEXPORT in the legacy source.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _Rules: MDLBM-BR-021, MDLBM-BR-022, MDLBM-BR-023_
  - _After: MDLBM-C06-T1, MDLBM-C06-T2_
- [ ] MDLBM-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C06.json: 5 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _Criteria: MDLBM-C06-AC-01, MDLBM-C06-AC-02, MDLBM-C06-AC-03, MDLBM-C06-AC-04_
  - _Golden cases: MDLBM-C06-GD-01, MDLBM-C06-GD-02, MDLBM-C06-GD-03, MDLBM-C06-GD-04, MDLBM-C06-GD-05_
  - _After: MDLBM-C06-T1, MDLBM-C06-T2, MDLBM-C06-T3_
- [ ] MDLBM-C06-T5 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-021, MDLBM-REQ-F-022, MDLBM-REQ-F-023_
  - _After: MDLBM-C06-T1, MDLBM-C06-T2, MDLBM-C06-T3_

## MDLBM-C07 Report export statistics (draft)

**Order of replacement:** 94 of 152, money, security and audit. Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] MDLBM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
- [ ] MDLBM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-025_
  - _Rules: MDLBM-BR-025_
  - _After: MDLBM-C07-T1_
- [ ] MDLBM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: MDLBM-REQ-F-024_
  - _Rules: MDLBM-BR-024_
  - _After: MDLBM-C07-T1_
- [ ] MDLBM-C07-T4 [api] Build the scheduled job
  - Build the scheduled job: CBEXPORT in the legacy source.
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
  - _Rules: MDLBM-BR-024, MDLBM-BR-025_
  - _After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3_
- [ ] MDLBM-C07-T5 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
  - _Criteria: MDLBM-C07-AC-01, MDLBM-C07-AC-02_
  - _After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3, MDLBM-C07-T4_
- [ ] MDLBM-C07-T6 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-024, MDLBM-REQ-F-025_
  - _After: MDLBM-C07-T1, MDLBM-C07-T2, MDLBM-C07-T3, MDLBM-C07-T4_

## MDLBM-C08 Carry sensitive customer and card data through migration in clear (draft)

**Order of replacement:** 95 of 152, money, security and audit. Money, security or audit, so last: it touches card data, personal data, security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] MDLBM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
- [ ] MDLBM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _Rules: MDLBM-BR-026, MDLBM-BR-027, MDLBM-BR-028_
  - _After: MDLBM-C08-T1_
- [ ] MDLBM-C08-T3 [api] Build the scheduled job
  - Build the scheduled job: CBEXPORT, CBIMPORT in the legacy source.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _Rules: MDLBM-BR-026, MDLBM-BR-027, MDLBM-BR-028_
  - _After: MDLBM-C08-T1, MDLBM-C08-T2_
- [ ] MDLBM-C08-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C08.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _Criteria: MDLBM-C08-AC-01, MDLBM-C08-AC-02, MDLBM-C08-AC-03_
  - _Golden cases: MDLBM-C08-GD-01, MDLBM-C08-GD-02, MDLBM-C08-GD-03_
  - _After: MDLBM-C08-T1, MDLBM-C08-T2, MDLBM-C08-T3_
- [ ] MDLBM-C08-T5 [compliance] Review the handling of card data, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-N-001, MDLBM-REQ-N-002, MDLBM-REQ-N-003_
  - _After: MDLBM-C08-T1, MDLBM-C08-T2, MDLBM-C08-T3_

## MDLBM-C09 Import the branch export into entity files by record type (draft)

**Order of replacement:** 96 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] MDLBM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032, MDLBM-REQ-F-033, MDLBM-REQ-F-034, MDLBM-REQ-F-035_
- [ ] MDLBM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-034, MDLBM-REQ-F-035, MDLBM-REQ-F-033_
  - _Rules: MDLBM-BR-030, MDLBM-BR-031, MDLBM-BR-032, MDLBM-BR-033, MDLBM-BR-034, MDLBM-BR-036, MDLBM-BR-038, MDLBM-BR-040, MDLBM-BR-042, MDLBM-BR-043, MDLBM-BR-044, MDLBM-BR-045, MDLBM-BR-046_
  - _After: MDLBM-C09-T1_
- [ ] MDLBM-C09-T3 [api] Build the scheduled job
  - MDLBM-BR-029: A scheduled import job reads the export and creates fresh customer, account, cross-reference and transaction outputs plus an error report, as staging tables or files. The outputs are created per run and discarded if the run fails.
  - MDLBM-BR-030: Stream the export in sequence-number order until it is exhausted, increment a records-read counter for each record, and dispatch on the record-type field.
  - MDLBM-BR-033: A customer mapper copies the exported customer fields one-to-one into a new customer row and leaves every other column null or empty.
  - MDLBM-BR-034: Type 'C' records go to the customer writer, and the customer counter is incremented after the write succeeds.
  - MDLBM-BR-035: An account mapper copies the exported account fields one-to-one into a new account row and leaves every other column null or empty.
  - MDLBM-BR-036: Type 'A' records go to the account writer, and the account counter is incremented after the write succeeds.
  - MDLBM-BR-037: A cross-reference mapper copies card number, customer ID and account ID one-to-one.
  - MDLBM-BR-038: Type 'X' records go to the cross-reference writer, and the cross-reference counter is incremented after the write succeeds.
  - MDLBM-BR-039: A transaction mapper copies the exported transaction fields and both timestamps one-to-one, keeping amount precision.
  - MDLBM-BR-040: Type 'T' records go to the transaction writer, and the transaction counter is incremented after the write succeeds.
  - MDLBM-BR-041: A card mapper copies card number, account ID, CVV, embossed name, expiry date and active status one-to-one.
  - MDLBM-BR-042: Type 'D' records go to the card output writer, and the card counter is incremented after the write succeeds.
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032_
  - _Rules: MDLBM-BR-029, MDLBM-BR-035, MDLBM-BR-036, MDLBM-BR-037, MDLBM-BR-038, MDLBM-BR-039, MDLBM-BR-040, MDLBM-BR-041, MDLBM-BR-042_
  - _After: MDLBM-C09-T1, MDLBM-C09-T2_
- [ ] MDLBM-C09-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C09.json: 17 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032, MDLBM-REQ-F-033, MDLBM-REQ-F-034, MDLBM-REQ-F-035_
  - _Criteria: MDLBM-C09-AC-01, MDLBM-C09-AC-02, MDLBM-C09-AC-03, MDLBM-C09-AC-04, MDLBM-C09-AC-05, MDLBM-C09-AC-06, MDLBM-C09-AC-07, MDLBM-C09-AC-08, MDLBM-C09-AC-09, MDLBM-C09-AC-10, MDLBM-C09-AC-11, MDLBM-C09-AC-12, MDLBM-C09-AC-13, MDLBM-C09-AC-14, MDLBM-C09-AC-15, MDLBM-C09-AC-16, MDLBM-C09-AC-17, MDLBM-C09-AC-18, MDLBM-C09-AC-19, MDLBM-C09-AC-20_
  - _Golden cases: MDLBM-C09-GD-01, MDLBM-C09-GD-02, MDLBM-C09-GD-03, MDLBM-C09-GD-04, MDLBM-C09-GD-05, MDLBM-C09-GD-06, MDLBM-C09-GD-07, MDLBM-C09-GD-08, MDLBM-C09-GD-09, MDLBM-C09-GD-10, MDLBM-C09-GD-11, MDLBM-C09-GD-12, MDLBM-C09-GD-13, MDLBM-C09-GD-14, MDLBM-C09-GD-15, MDLBM-C09-GD-16, MDLBM-C09-GD-17_
  - _After: MDLBM-C09-T1, MDLBM-C09-T2, MDLBM-C09-T3_
- [ ] MDLBM-C09-T5 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-026, MDLBM-REQ-F-027, MDLBM-REQ-F-028, MDLBM-REQ-F-029, MDLBM-REQ-F-030, MDLBM-REQ-F-031, MDLBM-REQ-F-032, MDLBM-REQ-F-033, MDLBM-REQ-F-034, MDLBM-REQ-F-035_
  - _After: MDLBM-C09-T1, MDLBM-C09-T2, MDLBM-C09-T3_

## MDLBM-C10 Stop the import on any file error and leave no partial files (draft)

**Order of replacement:** 97 of 152, money, security and audit. Money, security or audit, so last: it touches audit, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] MDLBM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
- [ ] MDLBM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: MDLBM-REQ-F-038_
  - _Rules: MDLBM-BR-032, MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056_
  - _After: MDLBM-C10-T1_
- [ ] MDLBM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-039_
  - _Rules: MDLBM-BR-029, MDLBM-BR-047, MDLBM-BR-048, MDLBM-BR-049, MDLBM-BR-057_
  - _After: MDLBM-C10-T1_
- [ ] MDLBM-C10-T4 [api] Build the scheduled job
  - MDLBM-BR-029: Create the import outputs inside a run-scoped staging area or transaction, and publish them only when the run succeeds. If the run fails, drop the customer, account, cross-reference, transaction and error outputs.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
  - _Rules: MDLBM-BR-029, MDLBM-BR-032, MDLBM-BR-047, MDLBM-BR-048, MDLBM-BR-049, MDLBM-BR-050, MDLBM-BR-051, MDLBM-BR-052, MDLBM-BR-053, MDLBM-BR-054, MDLBM-BR-055, MDLBM-BR-056, MDLBM-BR-057_
  - _After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3_
- [ ] MDLBM-C10-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C10.json: 8 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
  - _Criteria: MDLBM-C10-AC-01, MDLBM-C10-AC-02, MDLBM-C10-AC-03, MDLBM-C10-AC-04, MDLBM-C10-AC-05, MDLBM-C10-AC-06_
  - _Golden cases: MDLBM-C10-GD-01, MDLBM-C10-GD-02, MDLBM-C10-GD-03, MDLBM-C10-GD-04, MDLBM-C10-GD-05, MDLBM-C10-GD-06, MDLBM-C10-GD-07, MDLBM-C10-GD-08_
  - _After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3, MDLBM-C10-T4_
- [ ] MDLBM-C10-T6 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-036, MDLBM-REQ-F-037, MDLBM-REQ-F-038, MDLBM-REQ-F-039_
  - _After: MDLBM-C10-T1, MDLBM-C10-T2, MDLBM-C10-T3, MDLBM-C10-T4_

## MDLBM-C11 Report import reconciliation counts (draft)

**Order of replacement:** 98 of 152, money, security and audit. Money, security or audit, so last: it touches audit, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] MDLBM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT02Y, CVACT03Y, CVCUS01Y, CVEXPORT, CVTRA05Y (see data-contracts.md).
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
- [ ] MDLBM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: MDLBM-BR-060.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _Rules: MDLBM-BR-058, MDLBM-BR-059, MDLBM-BR-060_
  - _After: MDLBM-C11-T1_
- [ ] MDLBM-C11-T3 [api] Build the scheduled job
  - Build the scheduled job: CBIMPORT in the legacy source.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _Rules: MDLBM-BR-058, MDLBM-BR-059, MDLBM-BR-060_
  - _After: MDLBM-C11-T1, MDLBM-C11-T2_
- [ ] MDLBM-C11-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/MDLBM-C11.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _Criteria: MDLBM-C11-AC-01, MDLBM-C11-AC-02_
  - _Golden cases: MDLBM-C11-GD-01, MDLBM-C11-GD-02_
  - _After: MDLBM-C11-T1, MDLBM-C11-T2, MDLBM-C11-T3_
- [ ] MDLBM-C11-T5 [compliance] Review the handling of audit
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: MDLBM-REQ-F-040, MDLBM-REQ-F-041_
  - _After: MDLBM-C11-T1, MDLBM-C11-T2, MDLBM-C11-T3_

## ASGD-C01 Prepare card-ordered transactions for statements (draft)

**Order of replacement:** 99 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] ASGD-C01-T1 [data] Within ASGD-C03 List the card's transactions and total expenses: model the data the capability reads and writes
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007_
- [ ] ASGD-C01-T2 [api] Within ASGD-C03 List the card's transactions and total expenses: build the scheduled job
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - ASGD-BR-001: Read the run's transactions ordered by card number then transaction ID, both ascending — an ordered query or index on (card number, transaction ID) rather than a separate sort step.
  - ASGD-BR-002: Any intermediate card-ordered extract must be written atomically: kept only when the preparation step succeeds, discarded on failure; no fixed-length record layout is needed.
  - ASGD-BR-003: Transactions must be retrievable by card number plus transaction ID (a composite key or index); populate any such store only when every earlier step of the statement job succeeded, otherwise skip it.
  - ASGD-BR-004: The scheduled statement job runs its stages in sequence: gather the transactions by card, then open card, customer and account data, then generate statements; a stage starts only after the previous one completes.
  - ASGD-BR-005: Group transactions by card number (e.g. a group-by on the ordered query or a map keyed by card) with a per-card count, rather than control-break slot handling.
  - ASGD-BR-006: Ensure the last card's group and count are finalised when the transaction stream ends before moving on to the cross-reference stage.
  - ASGD-BR-007: Do not reproduce the fixed 51-card by 10-transaction table; use unbounded collections or stream per card so no card or transaction is lost or overwritten.
  - ASGD-BR-008: Fetch a card's transactions by a keyed lookup on card number (ordered by transaction ID) instead of scanning a sorted in-memory table and stopping at the first greater card number.
  - _Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007_
  - _Rules: ASGD-BR-001, ASGD-BR-002, ASGD-BR-003, ASGD-BR-004, ASGD-BR-005, ASGD-BR-006, ASGD-BR-007, ASGD-BR-008_
  - _After: ASGD-C01-T1_
- [ ] ASGD-C01-T3 [test-generation] Within ASGD-C03 List the card's transactions and total expenses: write a test for every acceptance criterion
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - 11 acceptance criteria, each a test named by its ID.
  - _Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007_
  - _Criteria: ASGD-C01-AC-01, ASGD-C01-AC-02, ASGD-C01-AC-03, ASGD-C01-AC-04, ASGD-C01-AC-05, ASGD-C01-AC-06, ASGD-C01-AC-07, ASGD-C01-AC-08, ASGD-C01-AC-09, ASGD-C01-AC-10, ASGD-C01-AC-11_
  - _After: ASGD-C01-T1, ASGD-C01-T2_
- [ ] ASGD-C01-T4 [compliance] Within ASGD-C03 List the card's transactions and total expenses: review the handling of card data, money
  - Build this inside ASGD-C03 List the card's transactions and total expenses, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASGD-REQ-F-001, ASGD-REQ-F-002, ASGD-REQ-F-003, ASGD-REQ-F-004, ASGD-REQ-F-005, ASGD-REQ-F-006, ASGD-REQ-N-001, ASGD-REQ-F-007_
  - _After: ASGD-C01-T1, ASGD-C01-T2_

## ASGD-C02 Produce one statement per card with holder and account details (draft)

**Order of replacement:** 100 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] ASGD-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
- [ ] ASGD-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASGD-REQ-F-008_
  - _Rules: ASGD-BR-009_
  - _After: ASGD-C02-T1_
- [ ] ASGD-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _Rules: ASGD-BR-010, ASGD-BR-011, ASGD-BR-012, ASGD-BR-013, ASGD-BR-014, ASGD-BR-015, ASGD-BR-016, ASGD-BR-017_
  - _After: ASGD-C02-T1_
- [ ] ASGD-C02-T4 [api] Build the scheduled job
  - Build the scheduled job: CBSTM03A in the legacy source.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _Rules: ASGD-BR-009, ASGD-BR-010, ASGD-BR-011, ASGD-BR-012, ASGD-BR-013, ASGD-BR-014, ASGD-BR-015, ASGD-BR-016, ASGD-BR-017_
  - _After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3_
- [ ] ASGD-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASGD-C02.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _Criteria: ASGD-C02-AC-01, ASGD-C02-AC-02, ASGD-C02-AC-03, ASGD-C02-AC-04, ASGD-C02-AC-05, ASGD-C02-AC-06, ASGD-C02-AC-07, ASGD-C02-AC-08, ASGD-C02-AC-09, ASGD-C02-AC-10_
  - _Golden cases: ASGD-C02-GD-01, ASGD-C02-GD-02_
  - _After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3, ASGD-C02-T4_
- [ ] ASGD-C02-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASGD-REQ-F-008, ASGD-REQ-F-009, ASGD-REQ-F-010, ASGD-REQ-F-011, ASGD-REQ-F-012, ASGD-REQ-F-013, ASGD-REQ-F-014, ASGD-REQ-F-015, ASGD-REQ-F-016_
  - _After: ASGD-C02-T1, ASGD-C02-T2, ASGD-C02-T3, ASGD-C02-T4_

## ASGD-C03 List the card's transactions and total expenses (draft)

**Order of replacement:** 101 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] ASGD-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
- [ ] ASGD-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-019_
  - _Rules: ASGD-BR-018, ASGD-BR-019, ASGD-BR-020, ASGD-BR-021_
  - _After: ASGD-C03-T1_
- [ ] ASGD-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASGD-REQ-F-018, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _Rules: ASGD-BR-018, ASGD-BR-020, ASGD-BR-022_
  - _After: ASGD-C03-T1_
- [ ] ASGD-C03-T4 [api] Build the scheduled job
  - Build the scheduled job: CBSTM03A in the legacy source.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _Rules: ASGD-BR-018, ASGD-BR-019, ASGD-BR-020, ASGD-BR-021, ASGD-BR-022_
  - _After: ASGD-C03-T1, ASGD-C03-T2, ASGD-C03-T3_
- [ ] ASGD-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASGD-C03.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _Criteria: ASGD-C03-AC-01, ASGD-C03-AC-02, ASGD-C03-AC-03, ASGD-C03-AC-04, ASGD-C03-AC-05, ASGD-C03-AC-06, ASGD-C03-AC-07_
  - _Golden cases: ASGD-C03-GD-01, ASGD-C03-GD-02, ASGD-C03-GD-03, ASGD-C03-GD-04, ASGD-C03-GD-05_
  - _After: ASGD-C03-T1, ASGD-C03-T2, ASGD-C03-T3, ASGD-C03-T4_
- [ ] ASGD-C03-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASGD-REQ-F-017, ASGD-REQ-F-018, ASGD-REQ-F-019, ASGD-REQ-F-020, ASGD-REQ-F-021_
  - _After: ASGD-C03-T1, ASGD-C03-T2, ASGD-C03-T3, ASGD-C03-T4_

## ASGD-C04 Read master data read-only and stop on file errors (draft)

**Order of replacement:** 102 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data, security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] ASGD-C04-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
  - _Requirements: ASGD-REQ-N-002, ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-024, ASGD-REQ-F-025, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
- [ ] ASGD-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: ASGD-REQ-N-002_
  - _Rules: ASGD-BR-023_
  - _After: ASGD-C04-T1_
- [ ] ASGD-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ASGD-REQ-F-024, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
  - _Rules: ASGD-BR-026, ASGD-BR-027, ASGD-BR-029, ASGD-BR-030, ASGD-BR-031, ASGD-BR-032_
  - _After: ASGD-C04-T1_
- [ ] ASGD-C04-T4 [api] Build the scheduled job
  - ASGD-BR-024: Read transactions and card cross-references through read-only, ordered queries (by key), e.g. a read-only connection or repository with no write methods.
  - ASGD-BR-025: Look up customers by customer ID and accounts by account ID with read-only keyed lookups returning a typed record, not a fixed 1,000-byte data area.
  - _Requirements: ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-025_
  - _Rules: ASGD-BR-024, ASGD-BR-025_
  - _After: ASGD-C04-T1, ASGD-C04-T2, ASGD-C04-T3_
- [ ] ASGD-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASGD-C04.json: 8 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ASGD-REQ-N-002, ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-024, ASGD-REQ-F-025, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
  - _Criteria: ASGD-C04-AC-01, ASGD-C04-AC-02, ASGD-C04-AC-03, ASGD-C04-AC-04, ASGD-C04-AC-05, ASGD-C04-AC-06, ASGD-C04-AC-07, ASGD-C04-AC-08, ASGD-C04-AC-09, ASGD-C04-AC-10, ASGD-C04-AC-11, ASGD-C04-AC-12_
  - _Golden cases: ASGD-C04-GD-01, ASGD-C04-GD-02, ASGD-C04-GD-03, ASGD-C04-GD-04, ASGD-C04-GD-05, ASGD-C04-GD-06, ASGD-C04-GD-07, ASGD-C04-GD-08_
  - _After: ASGD-C04-T1, ASGD-C04-T2, ASGD-C04-T3, ASGD-C04-T4_
- [ ] ASGD-C04-T6 [compliance] Review the handling of card data, money, personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ASGD-REQ-N-002, ASGD-REQ-F-022, ASGD-REQ-F-023, ASGD-REQ-F-024, ASGD-REQ-F-025, ASGD-REQ-F-026, ASGD-REQ-F-027, ASGD-REQ-F-028_
  - _After: ASGD-C04-T1, ASGD-C04-T2, ASGD-C04-T3, ASGD-C04-T4_

## CAPAM-C01 Decide card authorization requests (draft)

**Order of replacement:** 103 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-005, CAPAM-REQ-F-006, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001, CAPAM-REQ-F-011_
- [ ] CAPAM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001_
  - _Rules: CAPAM-BR-003, CAPAM-BR-004, CAPAM-BR-007, CAPAM-BR-008, CAPAM-BR-009, CAPAM-BR-010, CAPAM-BR-011_
  - _After: CAPAM-C01-T1_
- [ ] CAPAM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-006, CAPAM-REQ-F-011_
  - _Rules: CAPAM-BR-006, CAPAM-BR-012_
  - _After: CAPAM-C01-T1_
- [ ] CAPAM-C01-T4 [api] Build the services behind the screens
  - CAPAM-BR-001: A message consumer on the authorization request channel that takes requests one at a time and stops a processing cycle after the 500-request limit, so a new cycle or instance picks up the rest.
  - CAPAM-BR-002: A typed request contract: map the 18 comma-delimited fields into named fields and convert the amount text to a decimal amount before the decision runs.
  - CAPAM-BR-005: A keyed lookup of the account's pending-authorization summary by the account id from the card cross-reference. 'Not found' is a normal outcome, not an error.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-005_
  - _Rules: CAPAM-BR-001, CAPAM-BR-002, CAPAM-BR-005_
  - _After: CAPAM-C01-T1, CAPAM-C01-T2, CAPAM-C01-T3_
- [ ] CAPAM-C01-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C01.json: 20 cases, 11 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-005, CAPAM-REQ-F-006, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001, CAPAM-REQ-F-011_
  - _Criteria: CAPAM-C01-AC-01, CAPAM-C01-AC-02, CAPAM-C01-AC-03, CAPAM-C01-AC-04, CAPAM-C01-AC-05, CAPAM-C01-AC-06, CAPAM-C01-AC-07, CAPAM-C01-AC-08, CAPAM-C01-AC-09, CAPAM-C01-AC-10, CAPAM-C01-AC-11, CAPAM-C01-AC-12, CAPAM-C01-AC-13, CAPAM-C01-AC-14, CAPAM-C01-AC-15, CAPAM-C01-AC-16, CAPAM-C01-AC-17, CAPAM-C01-AC-18, CAPAM-C01-AC-19, CAPAM-C01-AC-20_
  - _Golden cases: CAPAM-C01-GD-01, CAPAM-C01-GD-02, CAPAM-C01-GD-03, CAPAM-C01-GD-04, CAPAM-C01-GD-05, CAPAM-C01-GD-06, CAPAM-C01-GD-07, CAPAM-C01-GD-08, CAPAM-C01-GD-09, CAPAM-C01-GD-10, CAPAM-C01-GD-11, CAPAM-C01-GD-12, CAPAM-C01-GD-13, CAPAM-C01-GD-14, CAPAM-C01-GD-15, CAPAM-C01-GD-16, CAPAM-C01-GD-17, CAPAM-C01-GD-18, CAPAM-C01-GD-19, CAPAM-C01-GD-20_
  - _After: CAPAM-C01-T1, CAPAM-C01-T2, CAPAM-C01-T3, CAPAM-C01-T4_
- [ ] CAPAM-C01-T6 [compliance] Review the handling of audit, card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-001, CAPAM-REQ-F-002, CAPAM-REQ-F-003, CAPAM-REQ-F-004, CAPAM-REQ-F-005, CAPAM-REQ-F-006, CAPAM-REQ-F-007, CAPAM-REQ-F-008, CAPAM-REQ-F-009, CAPAM-REQ-F-010, CAPAM-REQ-N-001, CAPAM-REQ-F-011_
  - _After: CAPAM-C01-T1, CAPAM-C01-T2, CAPAM-C01-T3, CAPAM-C01-T4_

## CAPAM-C02 Record pending authorizations and account totals (draft)

**Order of replacement:** 104 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015_
- [ ] CAPAM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-012_
  - _Rules: CAPAM-BR-013_
  - _After: CAPAM-C02-T1_
- [ ] CAPAM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-014_
  - _Rules: CAPAM-BR-015_
  - _After: CAPAM-C02-T1_
- [ ] CAPAM-C02-T4 [api] Build the services behind the screens
  - CAPAM-BR-014: An upsert of the summary keyed by account id, in the same transaction as the authorization detail it reflects.
  - CAPAM-BR-016: Store the authorization date and time to the millisecond and index details by account and time descending, so they read newest first. The inverted date and time key (99999 minus the date, 999999999 minus the time) is needed only where data is exchanged with the legacy store.
  - _Requirements: CAPAM-REQ-F-013, CAPAM-REQ-F-015_
  - _Rules: CAPAM-BR-014, CAPAM-BR-016_
  - _After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3_
- [ ] CAPAM-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C02.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015_
  - _Criteria: CAPAM-C02-AC-01, CAPAM-C02-AC-02, CAPAM-C02-AC-03, CAPAM-C02-AC-04, CAPAM-C02-AC-05, CAPAM-C02-AC-06, CAPAM-C02-AC-07, CAPAM-C02-AC-08_
  - _Golden cases: CAPAM-C02-GD-01, CAPAM-C02-GD-02, CAPAM-C02-GD-03, CAPAM-C02-GD-04_
  - _After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3, CAPAM-C02-T4_
- [ ] CAPAM-C02-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-012, CAPAM-REQ-F-013, CAPAM-REQ-F-014, CAPAM-REQ-F-015_
  - _After: CAPAM-C02-T1, CAPAM-C02-T2, CAPAM-C02-T3, CAPAM-C02-T4_

## CAPAM-C05 Answer account inquiries over the message queue (draft)

**Order of replacement:** 105 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y (see data-contracts.md).
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
- [ ] CAPAM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-039.
  - _Requirements: CAPAM-REQ-F-039, CAPAM-REQ-F-041, CAPAM-REQ-F-038_
  - _Rules: CAPAM-BR-039, CAPAM-BR-040, CAPAM-BR-042_
  - _After: CAPAM-C05-T1_
- [ ] CAPAM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-040_
  - _Rules: CAPAM-BR-041, CAPAM-BR-043, CAPAM-BR-044, CAPAM-BR-045_
  - _After: CAPAM-C05-T1_
- [ ] CAPAM-C05-T4 [api] Build the services behind the screens
  - CAPAM-BR-037: A message consumer on the account inquiry request queue that handles one message per transaction and commits the reply before taking the next.
  - CAPAM-BR-038: A 5-second receive timeout. With no message in that time, the consumer releases its connections and ends; it is restarted when new requests arrive.
  - CAPAM-BR-046: Publish replies to the fixed destination CARD.DEMO.REPLY.ACCT and ignore the request's reply-to field.
  - CAPAM-BR-047: The reply message contract: 1000-character text, sent within the same transaction as the request was consumed, with the request's message id and correlation id copied so the requester can match it.
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
  - _Rules: CAPAM-BR-037, CAPAM-BR-038, CAPAM-BR-046, CAPAM-BR-047_
  - _After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3_
- [ ] CAPAM-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 13 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C05.json: 10 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
  - _Criteria: CAPAM-C05-AC-01, CAPAM-C05-AC-02, CAPAM-C05-AC-03, CAPAM-C05-AC-04, CAPAM-C05-AC-05, CAPAM-C05-AC-06, CAPAM-C05-AC-07, CAPAM-C05-AC-08, CAPAM-C05-AC-09, CAPAM-C05-AC-10, CAPAM-C05-AC-11, CAPAM-C05-AC-12, CAPAM-C05-AC-13_
  - _Golden cases: CAPAM-C05-GD-01, CAPAM-C05-GD-02, CAPAM-C05-GD-03, CAPAM-C05-GD-04, CAPAM-C05-GD-05, CAPAM-C05-GD-06, CAPAM-C05-GD-07, CAPAM-C05-GD-08, CAPAM-C05-GD-09, CAPAM-C05-GD-10_
  - _After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3, CAPAM-C05-T4_
- [ ] CAPAM-C05-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038, CAPAM-REQ-F-039, CAPAM-REQ-F-040, CAPAM-REQ-F-041, CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044, CAPAM-REQ-F-045, CAPAM-REQ-N-003_
  - _After: CAPAM-C05-T1, CAPAM-C05-T2, CAPAM-C05-T3, CAPAM-C05-T4_

## CAPAM-C07 Decide a card authorization request (draft)

**Order of replacement:** 106 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
- [ ] CAPAM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-067.
  - _Requirements: CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _Rules: CAPAM-BR-064, CAPAM-BR-065, CAPAM-BR-066, CAPAM-BR-067_
  - _After: CAPAM-C07-T1_
- [ ] CAPAM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060_
  - _Rules: CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063_
  - _After: CAPAM-C07-T1_
- [ ] CAPAM-C07-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _Rules: CAPAM-BR-061, CAPAM-BR-062, CAPAM-BR-063, CAPAM-BR-064, CAPAM-BR-065, CAPAM-BR-066, CAPAM-BR-067_
  - _After: CAPAM-C07-T1, CAPAM-C07-T2, CAPAM-C07-T3_
- [ ] CAPAM-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C07.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _Criteria: CAPAM-C07-AC-01, CAPAM-C07-AC-02, CAPAM-C07-AC-03, CAPAM-C07-AC-04, CAPAM-C07-AC-05, CAPAM-C07-AC-06, CAPAM-C07-AC-07, CAPAM-C07-AC-08, CAPAM-C07-AC-09, CAPAM-C07-AC-10_
  - _Golden cases: CAPAM-C07-GD-01, CAPAM-C07-GD-02, CAPAM-C07-GD-03, CAPAM-C07-GD-04, CAPAM-C07-GD-05, CAPAM-C07-GD-06, CAPAM-C07-GD-07, CAPAM-C07-GD-08, CAPAM-C07-GD-09, CAPAM-C07-GD-10, CAPAM-C07-GD-11, CAPAM-C07-GD-12, CAPAM-C07-GD-13_
  - _After: CAPAM-C07-T1, CAPAM-C07-T2, CAPAM-C07-T3, CAPAM-C07-T4_
- [ ] CAPAM-C07-T6 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-056, CAPAM-REQ-F-057, CAPAM-REQ-F-058, CAPAM-REQ-F-059, CAPAM-REQ-F-060, CAPAM-REQ-F-061, CAPAM-REQ-F-062, CAPAM-REQ-F-063, CAPAM-REQ-F-064_
  - _After: CAPAM-C07-T1, CAPAM-C07-T2, CAPAM-C07-T3, CAPAM-C07-T4_

## CAPAM-C08 Record the pending authorization (draft)

**Order of replacement:** 107 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067_
- [ ] CAPAM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-066_
  - _Rules: CAPAM-BR-069_
  - _After: CAPAM-C08-T1_
- [ ] CAPAM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-067_
  - _Rules: CAPAM-BR-070_
  - _After: CAPAM-C08-T1_
- [ ] CAPAM-C08-T4 [api] Build the services behind the screens
  - CAPAM-BR-068: Insert an authorization detail row linked to the account's summary and keyed by account and authorization date and time (newest first), in the same transaction as the summary update.
  - _Requirements: CAPAM-REQ-F-065_
  - _Rules: CAPAM-BR-068_
  - _After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3_
- [ ] CAPAM-C08-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C08.json: 3 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067_
  - _Criteria: CAPAM-C08-AC-01, CAPAM-C08-AC-02, CAPAM-C08-AC-03, CAPAM-C08-AC-04, CAPAM-C08-AC-05_
  - _Golden cases: CAPAM-C08-GD-01, CAPAM-C08-GD-02, CAPAM-C08-GD-03_
  - _After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3, CAPAM-C08-T4_
- [ ] CAPAM-C08-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-065, CAPAM-REQ-F-066, CAPAM-REQ-F-067_
  - _After: CAPAM-C08-T1, CAPAM-C08-T2, CAPAM-C08-T3, CAPAM-C08-T4_

## CAPAM-C09 Reply to the authorization request (draft)

**Order of replacement:** 108 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
  - _Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069_
- [ ] CAPAM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-068_
  - _Rules: CAPAM-BR-071_
  - _After: CAPAM-C09-T1_
- [ ] CAPAM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-069_
  - _Rules: CAPAM-BR-073_
  - _After: CAPAM-C09-T1_
- [ ] CAPAM-C09-T4 [api] Build the services behind the screens
  - CAPAM-BR-072: Publish the reply outside the request's transaction to the request's reply-to destination, non-persistent, with a 5-second time-to-live and the request's correlation id.
  - _Requirements: CAPAM-REQ-N-006_
  - _Rules: CAPAM-BR-072_
  - _After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3_
- [ ] CAPAM-C09-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C09.json: 1 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069_
  - _Criteria: CAPAM-C09-AC-01, CAPAM-C09-AC-02, CAPAM-C09-AC-03, CAPAM-C09-AC-04_
  - _Golden cases: CAPAM-C09-GD-01_
  - _After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3, CAPAM-C09-T4_
- [ ] CAPAM-C09-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-068, CAPAM-REQ-N-006, CAPAM-REQ-F-069_
  - _After: CAPAM-C09-T1, CAPAM-C09-T2, CAPAM-C09-T3, CAPAM-C09-T4_

## CAPAM-C10 Look up an account's pending authorization summary (draft)

**Order of replacement:** 109 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-081, CAPAM-REQ-F-082, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
- [ ] CAPAM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078_
  - _Rules: CAPAM-BR-075, CAPAM-BR-076, CAPAM-BR-077, CAPAM-BR-080, CAPAM-BR-081, CAPAM-BR-082_
  - _After: CAPAM-C10-T1_
- [ ] CAPAM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-082, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _Rules: CAPAM-BR-083, CAPAM-BR-084, CAPAM-BR-086, CAPAM-BR-087, CAPAM-BR-088_
  - _After: CAPAM-C10-T1_
- [ ] CAPAM-C10-T4 [api] Build the services behind the screens
  - CAPAM-BR-078: A lookup of the card cross-reference by account number (an alternate index on account), then keyed reads of the account by the account number and of the customer by the customer number from that cross-reference.
  - CAPAM-BR-079: Keep the customer number and card number from the cross-reference in the operator's session state for later screens.
  - CAPAM-BR-085: A keyed lookup of the account's pending-authorization summary by account id. 'Not found' means show zeros, not an error.
  - _Requirements: CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-081_
  - _Rules: CAPAM-BR-078, CAPAM-BR-079, CAPAM-BR-085_
  - _After: CAPAM-C10-T1, CAPAM-C10-T2, CAPAM-C10-T3_
- [ ] CAPAM-C10-T5 [ui-modernization] Build the screen Pending authorizations (S-PENDING-AUTHS)
  - To the prototype: ui-reference/index.html#/S-PENDING-AUTHS.
  - page "Pending authorizations"
  - search "Account ID": Required: 'Please enter Acct Id...'. Digits only: 'Acct Id must be Numeric ...'. The field keeps focus so the user can correct it.
  - button "Search"
  - message "Account lookup problem": 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>'; 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>'; 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' — check the account ID and search again.
  - display "Customer name"
  - display "Customer ID"
  - display "Address"
  - display "Account status"
  - display "Phone"
  - display "Credit limit"
  - display "Cash limit"
  - display "Credit balance"
  - display "Cash balance"
  - display "Approved authorizations"
  - display "Approved amount"
  - display "Declined authorizations"
  - display "Declined amount"
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _Rules: CAPAM-BR-074, CAPAM-BR-075, CAPAM-BR-076, CAPAM-BR-077, CAPAM-BR-078, CAPAM-BR-080, CAPAM-BR-081, CAPAM-BR-082, CAPAM-BR-083, CAPAM-BR-084, CAPAM-BR-087, CAPAM-BR-088_
  - _After: CAPAM-C10-T2, CAPAM-C10-T3, CAPAM-C10-T4_
- [ ] CAPAM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 18 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C10.json: 7 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-081, CAPAM-REQ-F-082, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _Criteria: CAPAM-C10-AC-01, CAPAM-C10-AC-02, CAPAM-C10-AC-03, CAPAM-C10-AC-04, CAPAM-C10-AC-05, CAPAM-C10-AC-06, CAPAM-C10-AC-07, CAPAM-C10-AC-08, CAPAM-C10-AC-09, CAPAM-C10-AC-10, CAPAM-C10-AC-11, CAPAM-C10-AC-12, CAPAM-C10-AC-13, CAPAM-C10-AC-14, CAPAM-C10-AC-15, CAPAM-C10-AC-16, CAPAM-C10-AC-17, CAPAM-C10-AC-18_
  - _Golden cases: CAPAM-C10-GD-01, CAPAM-C10-GD-02, CAPAM-C10-GD-03, CAPAM-C10-GD-04, CAPAM-C10-GD-05, CAPAM-C10-GD-06, CAPAM-C10-GD-07_
  - _After: CAPAM-C10-T1, CAPAM-C10-T2, CAPAM-C10-T3, CAPAM-C10-T4, CAPAM-C10-T5_
- [ ] CAPAM-C10-T7 [compliance] Review the handling of card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-070, CAPAM-REQ-F-071, CAPAM-REQ-F-072, CAPAM-REQ-F-073, CAPAM-REQ-F-074, CAPAM-REQ-F-075, CAPAM-REQ-F-076, CAPAM-REQ-F-077, CAPAM-REQ-F-078, CAPAM-REQ-F-079, CAPAM-REQ-F-080, CAPAM-REQ-F-081, CAPAM-REQ-F-082, CAPAM-REQ-F-083, CAPAM-REQ-F-084_
  - _After: CAPAM-C10-T1, CAPAM-C10-T2, CAPAM-C10-T3, CAPAM-C10-T4, CAPAM-C10-T5_

## CAPAM-C11 Page through an account's pending authorizations (draft)

**Order of replacement:** 110 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] CAPAM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-086, CAPAM-REQ-F-087, CAPAM-REQ-F-088, CAPAM-REQ-F-089, CAPAM-REQ-F-090, CAPAM-REQ-F-091, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-095, CAPAM-REQ-F-096, CAPAM-REQ-F-097, CAPAM-REQ-F-098_
- [ ] CAPAM-C11-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-086, CAPAM-REQ-F-089_
  - _Rules: CAPAM-BR-090, CAPAM-BR-093_
  - _After: CAPAM-C11-T1_
- [ ] CAPAM-C11-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-091, CAPAM-REQ-F-098, CAPAM-REQ-F-087, CAPAM-REQ-F-088_
  - _Rules: CAPAM-BR-091, CAPAM-BR-092, CAPAM-BR-095, CAPAM-BR-105_
  - _After: CAPAM-C11-T1_
- [ ] CAPAM-C11-T4 [api] Build the services behind the screens
  - CAPAM-BR-094: A keyset-paginated query of the account's authorization details in key order (newest first). It fetches page size plus one to know whether a next page exists, and treats no rows as the end of the list, not an error.
  - CAPAM-BR-101: Going back re-queries from the saved first key of the target page (inclusive), so keep the first key of each page in the screen's paging state.
  - CAPAM-BR-104: Start a page from a saved authorization key with a keyed range query, at or after the key for Previous and after it for Next, scoped to the account.
  - _Requirements: CAPAM-REQ-F-090, CAPAM-REQ-F-095, CAPAM-REQ-F-097_
  - _Rules: CAPAM-BR-094, CAPAM-BR-101, CAPAM-BR-104_
  - _After: CAPAM-C11-T1, CAPAM-C11-T2, CAPAM-C11-T3_
- [ ] CAPAM-C11-T5 [ui-modernization] Build the screen Pending authorizations (S-PENDING-AUTHS)
  - To the prototype: ui-reference/index.html#/S-PENDING-AUTHS.
  - table "Pending authorizations": Previous on the first page is disabled with 'You are already at the top of the page...'; Next on the last page is disabled with 'You are already at the bottom of the page...'.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-087, CAPAM-REQ-F-089, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-096_
  - _Rules: CAPAM-BR-089, CAPAM-BR-091, CAPAM-BR-093, CAPAM-BR-096, CAPAM-BR-097, CAPAM-BR-098, CAPAM-BR-099, CAPAM-BR-100, CAPAM-BR-102, CAPAM-BR-103_
  - _After: CAPAM-C11-T2, CAPAM-C11-T3, CAPAM-C11-T4_
- [ ] CAPAM-C11-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C11.json: 12 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-086, CAPAM-REQ-F-087, CAPAM-REQ-F-088, CAPAM-REQ-F-089, CAPAM-REQ-F-090, CAPAM-REQ-F-091, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-095, CAPAM-REQ-F-096, CAPAM-REQ-F-097, CAPAM-REQ-F-098_
  - _Criteria: CAPAM-C11-AC-01, CAPAM-C11-AC-02, CAPAM-C11-AC-03, CAPAM-C11-AC-04, CAPAM-C11-AC-05, CAPAM-C11-AC-06, CAPAM-C11-AC-07, CAPAM-C11-AC-08, CAPAM-C11-AC-09, CAPAM-C11-AC-10, CAPAM-C11-AC-11, CAPAM-C11-AC-12, CAPAM-C11-AC-13, CAPAM-C11-AC-14, CAPAM-C11-AC-15, CAPAM-C11-AC-16, CAPAM-C11-AC-17_
  - _Golden cases: CAPAM-C11-GD-01, CAPAM-C11-GD-02, CAPAM-C11-GD-03, CAPAM-C11-GD-04, CAPAM-C11-GD-05, CAPAM-C11-GD-06, CAPAM-C11-GD-07, CAPAM-C11-GD-08, CAPAM-C11-GD-09, CAPAM-C11-GD-10, CAPAM-C11-GD-11, CAPAM-C11-GD-12_
  - _After: CAPAM-C11-T1, CAPAM-C11-T2, CAPAM-C11-T3, CAPAM-C11-T4, CAPAM-C11-T5_
- [ ] CAPAM-C11-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-085, CAPAM-REQ-F-086, CAPAM-REQ-F-087, CAPAM-REQ-F-088, CAPAM-REQ-F-089, CAPAM-REQ-F-090, CAPAM-REQ-F-091, CAPAM-REQ-F-092, CAPAM-REQ-F-093, CAPAM-REQ-F-094, CAPAM-REQ-F-095, CAPAM-REQ-F-096, CAPAM-REQ-F-097, CAPAM-REQ-F-098_
  - _After: CAPAM-C11-T1, CAPAM-C11-T2, CAPAM-C11-T3, CAPAM-C11-T4, CAPAM-C11-T5_

## DTPIP-C01 Validate daily transactions (draft)

**Order of replacement:** 111 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] DTPIP-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
- [ ] DTPIP-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _Rules: DTPIP-BR-001, DTPIP-BR-002, DTPIP-BR-003, DTPIP-BR-004, DTPIP-BR-005, DTPIP-BR-006, DTPIP-BR-007, DTPIP-BR-008, DTPIP-BR-009_
  - _After: DTPIP-C01-T1_
- [ ] DTPIP-C01-T3 [api] Build the scheduled job
  - Build the scheduled job: CBTRN02C in the legacy source.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _Rules: DTPIP-BR-001, DTPIP-BR-002, DTPIP-BR-003, DTPIP-BR-004, DTPIP-BR-005, DTPIP-BR-006, DTPIP-BR-007, DTPIP-BR-008, DTPIP-BR-009_
  - _After: DTPIP-C01-T1, DTPIP-C01-T2_
- [ ] DTPIP-C01-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C01.json: 23 cases, 20 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _Criteria: DTPIP-C01-AC-01, DTPIP-C01-AC-02, DTPIP-C01-AC-03, DTPIP-C01-AC-04, DTPIP-C01-AC-05, DTPIP-C01-AC-06, DTPIP-C01-AC-07, DTPIP-C01-AC-08, DTPIP-C01-AC-09, DTPIP-C01-AC-10, DTPIP-C01-AC-11, DTPIP-C01-AC-12, DTPIP-C01-AC-13, DTPIP-C01-AC-14, DTPIP-C01-AC-15, DTPIP-C01-AC-16, DTPIP-C01-AC-17_
  - _Golden cases: DTPIP-C01-GD-01, DTPIP-C01-GD-02, DTPIP-C01-GD-03, DTPIP-C01-GD-04, DTPIP-C01-GD-05, DTPIP-C01-GD-06, DTPIP-C01-GD-07, DTPIP-C01-GD-08, DTPIP-C01-GD-09, DTPIP-C01-GD-10, DTPIP-C01-GD-11, DTPIP-C01-GD-12, DTPIP-C01-GD-13, DTPIP-C01-GD-14, DTPIP-C01-GD-15, DTPIP-C01-GD-16, DTPIP-C01-GD-17, DTPIP-C01-GD-18, DTPIP-C01-GD-19, DTPIP-C01-GD-20, DTPIP-C01-GD-21, DTPIP-C01-GD-22, DTPIP-C01-GD-23_
  - _After: DTPIP-C01-T1, DTPIP-C01-T2, DTPIP-C01-T3_
- [ ] DTPIP-C01-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-001, DTPIP-REQ-F-002, DTPIP-REQ-F-003, DTPIP-REQ-F-004, DTPIP-REQ-F-005, DTPIP-REQ-F-006_
  - _After: DTPIP-C01-T1, DTPIP-C01-T2, DTPIP-C01-T3_

## DTPIP-C02 Record rejected transactions and signal the run outcome (draft)

**Order of replacement:** 112 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data, reporting only; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] DTPIP-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011_
- [ ] DTPIP-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-009_
  - _Rules: DTPIP-BR-010, DTPIP-BR-012_
  - _After: DTPIP-C02-T1_
- [ ] DTPIP-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTPIP-REQ-F-008, DTPIP-REQ-F-011, DTPIP-REQ-F-010_
  - _Rules: DTPIP-BR-011, DTPIP-BR-013, DTPIP-BR-014, DTPIP-BR-015_
  - _After: DTPIP-C02-T1_
- [ ] DTPIP-C02-T4 [api] Build the scheduled job
  - DTPIP-BR-015: The posting job must end with a distinct warning status (return code 4) when the reject count is above 0. The scheduler and operations alerting read it to tell 'completed with rejects' apart from a clean run or a failure.
  - _Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011_
  - _Rules: DTPIP-BR-010, DTPIP-BR-011, DTPIP-BR-012, DTPIP-BR-013, DTPIP-BR-014, DTPIP-BR-015_
  - _After: DTPIP-C02-T1, DTPIP-C02-T2, DTPIP-C02-T3_
- [ ] DTPIP-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C02.json: 5 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011_
  - _Criteria: DTPIP-C02-AC-01, DTPIP-C02-AC-02, DTPIP-C02-AC-03, DTPIP-C02-AC-04, DTPIP-C02-AC-05, DTPIP-C02-AC-06, DTPIP-C02-AC-07, DTPIP-C02-AC-08, DTPIP-C02-AC-09_
  - _Golden cases: DTPIP-C02-GD-01, DTPIP-C02-GD-02, DTPIP-C02-GD-03, DTPIP-C02-GD-04, DTPIP-C02-GD-05_
  - _After: DTPIP-C02-T1, DTPIP-C02-T2, DTPIP-C02-T3, DTPIP-C02-T4_
- [ ] DTPIP-C02-T6 [compliance] Review the handling of audit, card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-007, DTPIP-REQ-F-008, DTPIP-REQ-F-009, DTPIP-REQ-F-010, DTPIP-REQ-F-011_
  - _After: DTPIP-C02-T1, DTPIP-C02-T2, DTPIP-C02-T3, DTPIP-C02-T4_

## DTPIP-C03 Post valid transactions to the transaction master (draft)

**Order of replacement:** 113 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] DTPIP-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-012, DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015, DTPIP-REQ-F-016_
- [ ] DTPIP-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015_
  - _Rules: DTPIP-BR-017, DTPIP-BR-018, DTPIP-BR-019, DTPIP-BR-020_
  - _After: DTPIP-C03-T1_
- [ ] DTPIP-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTPIP-REQ-F-016_
  - _Rules: DTPIP-BR-021, DTPIP-BR-022_
  - _After: DTPIP-C03-T1_
- [ ] DTPIP-C03-T4 [api] Build the scheduled job
  - DTPIP-BR-016: A nightly scheduled posting job. It reads the day's transactions, looks up the card cross-reference by card number, and updates accounts, category balances and the transaction history while other work may still read them. Each transaction's balance updates and history record belong in one unit of work.
  - DTPIP-BR-019: A straight field-for-field mapping from the incoming daily transaction to the posted transaction; only the processing timestamp is added.
  - DTPIP-BR-020: Take the processing time from the server clock at the moment of posting. Store it as a timestamp, and render it as 'YYYY-MM-DD-HH.MM.SS.hh0000' (hundredths followed by '0000') wherever the legacy format must be kept.
  - _Requirements: DTPIP-REQ-F-012_
  - _Rules: DTPIP-BR-016_
  - _After: DTPIP-C03-T1, DTPIP-C03-T2, DTPIP-C03-T3_
- [ ] DTPIP-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C03.json: 4 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-012, DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015, DTPIP-REQ-F-016_
  - _Criteria: DTPIP-C03-AC-01, DTPIP-C03-AC-02, DTPIP-C03-AC-03, DTPIP-C03-AC-04, DTPIP-C03-AC-05, DTPIP-C03-AC-06, DTPIP-C03-AC-07_
  - _Golden cases: DTPIP-C03-GD-01, DTPIP-C03-GD-02, DTPIP-C03-GD-03, DTPIP-C03-GD-04_
  - _After: DTPIP-C03-T1, DTPIP-C03-T2, DTPIP-C03-T3, DTPIP-C03-T4_
- [ ] DTPIP-C03-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-012, DTPIP-REQ-F-013, DTPIP-REQ-F-014, DTPIP-REQ-F-015, DTPIP-REQ-F-016_
  - _After: DTPIP-C03-T1, DTPIP-C03-T2, DTPIP-C03-T3, DTPIP-C03-T4_

## DTPIP-C04 Maintain transaction category balances during posting (draft)

**Order of replacement:** 114 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] DTPIP-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
- [ ] DTPIP-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019_
  - _Rules: DTPIP-BR-023, DTPIP-BR-024, DTPIP-BR-025_
  - _After: DTPIP-C04-T1_
- [ ] DTPIP-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _Rules: DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028_
  - _After: DTPIP-C04-T1_
- [ ] DTPIP-C04-T4 [api] Build the scheduled job
  - Build the scheduled job: CBTRN02C in the legacy source.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _Rules: DTPIP-BR-023, DTPIP-BR-024, DTPIP-BR-025, DTPIP-BR-026, DTPIP-BR-027, DTPIP-BR-028_
  - _After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3_
- [ ] DTPIP-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C04.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _Criteria: DTPIP-C04-AC-01, DTPIP-C04-AC-02, DTPIP-C04-AC-03, DTPIP-C04-AC-04, DTPIP-C04-AC-05, DTPIP-C04-AC-06, DTPIP-C04-AC-07, DTPIP-C04-AC-08_
  - _Golden cases: DTPIP-C04-GD-01, DTPIP-C04-GD-02, DTPIP-C04-GD-03, DTPIP-C04-GD-04, DTPIP-C04-GD-05, DTPIP-C04-GD-06, DTPIP-C04-GD-07, DTPIP-C04-GD-08, DTPIP-C04-GD-09, DTPIP-C04-GD-10_
  - _After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3, DTPIP-C04-T4_
- [ ] DTPIP-C04-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-017, DTPIP-REQ-F-018, DTPIP-REQ-F-019, DTPIP-REQ-F-020, DTPIP-REQ-F-021, DTPIP-REQ-F-022_
  - _After: DTPIP-C04-T1, DTPIP-C04-T2, DTPIP-C04-T3, DTPIP-C04-T4_

## DTPIP-C05 Update account balances for posted transactions (draft)

**Order of replacement:** 115 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] DTPIP-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA05Y, CVTRA06Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-025, DTPIP-REQ-F-026_
- [ ] DTPIP-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: DTPIP-BR-032.
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-026_
  - _Rules: DTPIP-BR-029, DTPIP-BR-030, DTPIP-BR-032_
  - _After: DTPIP-C05-T1_
- [ ] DTPIP-C05-T3 [api] Build the scheduled job
  - DTPIP-BR-031: Update the account by its account id in the same unit of work as the validation read, so the balances saved are the ones the credit-limit check saw (optimistic locking or a row lock).
  - _Requirements: DTPIP-REQ-F-025_
  - _Rules: DTPIP-BR-031_
  - _After: DTPIP-C05-T1, DTPIP-C05-T2_
- [ ] DTPIP-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C05.json: 5 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-025, DTPIP-REQ-F-026_
  - _Criteria: DTPIP-C05-AC-01, DTPIP-C05-AC-02, DTPIP-C05-AC-03, DTPIP-C05-AC-04, DTPIP-C05-AC-05, DTPIP-C05-AC-06_
  - _Golden cases: DTPIP-C05-GD-01, DTPIP-C05-GD-02, DTPIP-C05-GD-03, DTPIP-C05-GD-04, DTPIP-C05-GD-05_
  - _After: DTPIP-C05-T1, DTPIP-C05-T2, DTPIP-C05-T3_
- [ ] DTPIP-C05-T5 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-023, DTPIP-REQ-F-024, DTPIP-REQ-F-025, DTPIP-REQ-F-026_
  - _After: DTPIP-C05-T1, DTPIP-C05-T2, DTPIP-C05-T3_

## DTPIP-C06 Calculate monthly interest per category balance (draft)

**Order of replacement:** 116 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] DTPIP-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037_
- [ ] DTPIP-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: DTPIP-BR-041.
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-037, DTPIP-REQ-F-036_
  - _Rules: DTPIP-BR-033, DTPIP-BR-035, DTPIP-BR-036, DTPIP-BR-037, DTPIP-BR-038, DTPIP-BR-039, DTPIP-BR-040, DTPIP-BR-041, DTPIP-BR-042_
  - _After: DTPIP-C06-T1_
- [ ] DTPIP-C06-T3 [api] Build the scheduled job
  - DTPIP-BR-034: A monthly scheduled job. It reads the category balances in account order, looks up the card by account id and the rate by group, type and category, and updates accounts while other readers may still read these data.
  - _Requirements: DTPIP-REQ-F-028_
  - _Rules: DTPIP-BR-034_
  - _After: DTPIP-C06-T1, DTPIP-C06-T2_
- [ ] DTPIP-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C06.json: 19 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037_
  - _Criteria: DTPIP-C06-AC-01, DTPIP-C06-AC-02, DTPIP-C06-AC-03, DTPIP-C06-AC-04, DTPIP-C06-AC-05, DTPIP-C06-AC-06, DTPIP-C06-AC-07, DTPIP-C06-AC-08, DTPIP-C06-AC-09, DTPIP-C06-AC-10, DTPIP-C06-AC-11, DTPIP-C06-AC-12, DTPIP-C06-AC-13, DTPIP-C06-AC-14, DTPIP-C06-AC-15, DTPIP-C06-AC-16_
  - _Golden cases: DTPIP-C06-GD-01, DTPIP-C06-GD-02, DTPIP-C06-GD-03, DTPIP-C06-GD-04, DTPIP-C06-GD-05, DTPIP-C06-GD-06, DTPIP-C06-GD-07, DTPIP-C06-GD-08, DTPIP-C06-GD-09, DTPIP-C06-GD-10, DTPIP-C06-GD-11, DTPIP-C06-GD-12, DTPIP-C06-GD-13, DTPIP-C06-GD-14, DTPIP-C06-GD-15, DTPIP-C06-GD-16, DTPIP-C06-GD-17, DTPIP-C06-GD-18, DTPIP-C06-GD-19_
  - _After: DTPIP-C06-T1, DTPIP-C06-T2, DTPIP-C06-T3_
- [ ] DTPIP-C06-T5 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-027, DTPIP-REQ-F-028, DTPIP-REQ-F-029, DTPIP-REQ-F-030, DTPIP-REQ-F-031, DTPIP-REQ-F-032, DTPIP-REQ-F-033, DTPIP-REQ-F-034, DTPIP-REQ-F-035, DTPIP-REQ-F-036, DTPIP-REQ-F-037_
  - _After: DTPIP-C06-T1, DTPIP-C06-T2, DTPIP-C06-T3_

## DTPIP-C07 Post accumulated interest to accounts (draft)

**Order of replacement:** 117 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] DTPIP-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVTRA01Y, CVTRA02Y, CVTRA05Y (see data-contracts.md).
  - _Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043_
- [ ] DTPIP-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTPIP-REQ-F-039, DTPIP-REQ-F-043_
  - _Rules: DTPIP-BR-043, DTPIP-BR-044, DTPIP-BR-048_
  - _After: DTPIP-C07-T1_
- [ ] DTPIP-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042_
  - _Rules: DTPIP-BR-045, DTPIP-BR-046, DTPIP-BR-047_
  - _After: DTPIP-C07-T1_
- [ ] DTPIP-C07-T4 [api] Build the scheduled job
  - DTPIP-BR-043: Process category balances grouped by account (a control break on account id). On each new account, reset its interest total to 0 and look up the account and its card by account id. Post the previous account's total only when there was a previous account.
  - _Requirements: DTPIP-REQ-F-038_
  - _Rules: DTPIP-BR-043_
  - _After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3_
- [ ] DTPIP-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTPIP-C07.json: 4 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043_
  - _Criteria: DTPIP-C07-AC-01, DTPIP-C07-AC-02, DTPIP-C07-AC-03, DTPIP-C07-AC-04, DTPIP-C07-AC-05, DTPIP-C07-AC-06, DTPIP-C07-AC-07_
  - _Golden cases: DTPIP-C07-GD-01, DTPIP-C07-GD-02, DTPIP-C07-GD-03, DTPIP-C07-GD-04_
  - _After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3, DTPIP-C07-T4_
- [ ] DTPIP-C07-T6 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-038, DTPIP-REQ-F-039, DTPIP-REQ-F-040, DTPIP-REQ-F-041, DTPIP-REQ-F-042, DTPIP-REQ-F-043_
  - _After: DTPIP-C07-T1, DTPIP-C07-T2, DTPIP-C07-T3, DTPIP-C07-T4_

## OTEI-C01 Require a signed-on session (draft)

**Order of replacement:** 118 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] OTEI-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
- [ ] OTEI-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _Rules: OTEI-BR-001, OTEI-BR-002, OTEI-BR-003_
  - _After: OTEI-C01-T1_
- [ ] OTEI-C01-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _Rules: OTEI-BR-001, OTEI-BR-002, OTEI-BR-003_
  - _After: OTEI-C01-T1, OTEI-C01-T2_
- [ ] OTEI-C01-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C01.json: 6 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _Criteria: OTEI-C01-AC-01, OTEI-C01-AC-02, OTEI-C01-AC-03_
  - _Golden cases: OTEI-C01-GD-01, OTEI-C01-GD-02, OTEI-C01-GD-03, OTEI-C01-GD-04, OTEI-C01-GD-05, OTEI-C01-GD-06_
  - _After: OTEI-C01-T1, OTEI-C01-T2, OTEI-C01-T3_
- [ ] OTEI-C01-T5 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-001, OTEI-REQ-F-002, OTEI-REQ-F-003_
  - _After: OTEI-C01-T1, OTEI-C01-T2, OTEI-C01-T3_

## OTEI-C06 Enter and add a new transaction (draft)

**Order of replacement:** 119 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] OTEI-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
- [ ] OTEI-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-059_
  - _Rules: OTEI-BR-052, OTEI-BR-053, OTEI-BR-054, OTEI-BR-055, OTEI-BR-056, OTEI-BR-057, OTEI-BR-059_
  - _After: OTEI-C06-T1_
- [ ] OTEI-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-058, OTEI-REQ-F-060_
  - _Rules: OTEI-BR-058, OTEI-BR-060_
  - _After: OTEI-C06-T1_
- [ ] OTEI-C06-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _Rules: OTEI-BR-052, OTEI-BR-053, OTEI-BR-054, OTEI-BR-055, OTEI-BR-056, OTEI-BR-057, OTEI-BR-058, OTEI-BR-059, OTEI-BR-060_
  - _After: OTEI-C06-T1, OTEI-C06-T2, OTEI-C06-T3_
- [ ] OTEI-C06-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - page "Add transaction"
  - form "New transaction": All detail fields are required and checked in tab order; the first error gets focus and all errors are listed above the form.
  - button "Add transaction"
  - dialog "Confirm new transaction": Nothing is written until Add is chosen (legacy 'Confirm to add this transaction...', 'Invalid value. Valid values are (Y/N)...').
  - button "Copy last transaction"
  - button "Clear form"
  - message "Result"
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _Rules: OTEI-BR-051, OTEI-BR-052, OTEI-BR-053, OTEI-BR-054, OTEI-BR-055, OTEI-BR-056, OTEI-BR-057, OTEI-BR-058, OTEI-BR-059, OTEI-BR-060_
  - _After: OTEI-C06-T2, OTEI-C06-T3, OTEI-C06-T4_
- [ ] OTEI-C06-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C06.json: 13 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _Criteria: OTEI-C06-AC-01, OTEI-C06-AC-02, OTEI-C06-AC-03, OTEI-C06-AC-04, OTEI-C06-AC-05, OTEI-C06-AC-06, OTEI-C06-AC-07, OTEI-C06-AC-08, OTEI-C06-AC-09, OTEI-C06-AC-10, OTEI-C06-AC-11, OTEI-C06-AC-12_
  - _Golden cases: OTEI-C06-GD-01, OTEI-C06-GD-02, OTEI-C06-GD-03, OTEI-C06-GD-04, OTEI-C06-GD-05, OTEI-C06-GD-06, OTEI-C06-GD-07, OTEI-C06-GD-08, OTEI-C06-GD-09, OTEI-C06-GD-10, OTEI-C06-GD-11, OTEI-C06-GD-12, OTEI-C06-GD-13_
  - _After: OTEI-C06-T1, OTEI-C06-T2, OTEI-C06-T3, OTEI-C06-T4, OTEI-C06-T5_
- [ ] OTEI-C06-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-051, OTEI-REQ-F-052, OTEI-REQ-F-053, OTEI-REQ-F-054, OTEI-REQ-F-055, OTEI-REQ-F-056, OTEI-REQ-F-057, OTEI-REQ-F-058, OTEI-REQ-F-059, OTEI-REQ-F-060_
  - _After: OTEI-C06-T1, OTEI-C06-T2, OTEI-C06-T3, OTEI-C06-T4, OTEI-C06-T5_

## OTEI-C07 Check a new transaction entry (draft)

**Order of replacement:** 120 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] OTEI-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
- [ ] OTEI-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _Rules: OTEI-BR-061, OTEI-BR-062, OTEI-BR-063, OTEI-BR-064, OTEI-BR-065, OTEI-BR-066, OTEI-BR-067, OTEI-BR-068, OTEI-BR-069, OTEI-BR-070, OTEI-BR-071, OTEI-BR-072, OTEI-BR-073, OTEI-BR-074, OTEI-BR-075, OTEI-BR-076, OTEI-BR-077, OTEI-BR-078, OTEI-BR-079, OTEI-BR-080, OTEI-BR-081, OTEI-BR-082_
  - _After: OTEI-C07-T1_
- [ ] OTEI-C07-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _Rules: OTEI-BR-061, OTEI-BR-062, OTEI-BR-063, OTEI-BR-064, OTEI-BR-065, OTEI-BR-066, OTEI-BR-067, OTEI-BR-068, OTEI-BR-069, OTEI-BR-070, OTEI-BR-071, OTEI-BR-072, OTEI-BR-073, OTEI-BR-074, OTEI-BR-075, OTEI-BR-076, OTEI-BR-077, OTEI-BR-078, OTEI-BR-079, OTEI-BR-080, OTEI-BR-081, OTEI-BR-082_
  - _After: OTEI-C07-T1, OTEI-C07-T2_
- [ ] OTEI-C07-T4 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - form "New transaction": All detail fields are required and checked in tab order; the first error gets focus and all errors are listed above the form.
  - text "Account ID": 'Account or Card Number must be entered...'; 'Account ID must be Numeric...'; 'Account ID NOT found...'.
  - select "Type": 'Type CD can NOT be empty...'; 'Type CD must be Numeric...'.
  - text "Category code": 'Category CD can NOT be empty...'; 'Category CD must be Numeric...'.
  - text "Source": 'Source can NOT be empty...'.
  - text "Description": 'Description can NOT be empty...'.
  - money "Amount": 'Amount can NOT be empty...'; 'Amount should be in format -99999999.99'.
  - date "Original date": 'Orig Date can NOT be empty...'; 'Orig Date should be in format YYYY-MM-DD'; 'Orig Date - Not a valid date...' (a date rejected only as outside the supported range is accepted).
  - date "Processed date": 'Proc Date can NOT be empty...'; 'Proc Date should be in format YYYY-MM-DD'; 'Proc Date - Not a valid date...'.
  - text "Merchant ID": 'Merchant ID can NOT be empty...'; 'Merchant ID must be Numeric...'.
  - text "Merchant name": 'Merchant Name can NOT be empty...'.
  - text "Merchant city": 'Merchant City can NOT be empty...'.
  - text "Merchant ZIP": 'Merchant Zip can NOT be empty...'.
  - _Requirements: OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-082_
  - _Rules: OTEI-BR-062, OTEI-BR-063, OTEI-BR-064, OTEI-BR-065, OTEI-BR-066, OTEI-BR-067, OTEI-BR-068, OTEI-BR-069, OTEI-BR-070, OTEI-BR-071, OTEI-BR-072, OTEI-BR-073, OTEI-BR-074, OTEI-BR-075, OTEI-BR-076, OTEI-BR-077, OTEI-BR-078, OTEI-BR-079, OTEI-BR-080, OTEI-BR-082_
  - _After: OTEI-C07-T2, OTEI-C07-T3_
- [ ] OTEI-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 23 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C07.json: 35 cases, 34 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _Criteria: OTEI-C07-AC-01, OTEI-C07-AC-02, OTEI-C07-AC-03, OTEI-C07-AC-04, OTEI-C07-AC-05, OTEI-C07-AC-06, OTEI-C07-AC-07, OTEI-C07-AC-08, OTEI-C07-AC-09, OTEI-C07-AC-10, OTEI-C07-AC-11, OTEI-C07-AC-12, OTEI-C07-AC-13, OTEI-C07-AC-14, OTEI-C07-AC-15, OTEI-C07-AC-16, OTEI-C07-AC-17, OTEI-C07-AC-18, OTEI-C07-AC-19, OTEI-C07-AC-20, OTEI-C07-AC-21, OTEI-C07-AC-22, OTEI-C07-AC-23_
  - _Golden cases: OTEI-C07-GD-01, OTEI-C07-GD-02, OTEI-C07-GD-03, OTEI-C07-GD-04, OTEI-C07-GD-05, OTEI-C07-GD-06, OTEI-C07-GD-07, OTEI-C07-GD-08, OTEI-C07-GD-09, OTEI-C07-GD-10, OTEI-C07-GD-11, OTEI-C07-GD-12, OTEI-C07-GD-13, OTEI-C07-GD-14, OTEI-C07-GD-15, OTEI-C07-GD-16, OTEI-C07-GD-17, OTEI-C07-GD-18, OTEI-C07-GD-19, OTEI-C07-GD-20, OTEI-C07-GD-21, OTEI-C07-GD-22, OTEI-C07-GD-23, OTEI-C07-GD-24, OTEI-C07-GD-25, OTEI-C07-GD-26, OTEI-C07-GD-27, OTEI-C07-GD-28, OTEI-C07-GD-29, OTEI-C07-GD-30, OTEI-C07-GD-31, OTEI-C07-GD-32, OTEI-C07-GD-33, OTEI-C07-GD-34, OTEI-C07-GD-35_
  - _After: OTEI-C07-T1, OTEI-C07-T2, OTEI-C07-T3, OTEI-C07-T4_
- [ ] OTEI-C07-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _After: OTEI-C07-T1, OTEI-C07-T2, OTEI-C07-T3, OTEI-C07-T4_

## OTEI-C08 Confirm and record a new transaction (draft)

**Order of replacement:** 121 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] OTEI-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-085, OTEI-REQ-F-086, OTEI-REQ-F-087, OTEI-REQ-F-088_
- [ ] OTEI-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-086_
  - _Rules: OTEI-BR-083, OTEI-BR-084, OTEI-BR-086_
  - _After: OTEI-C08-T1_
- [ ] OTEI-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-088_
  - _Rules: OTEI-BR-088_
  - _After: OTEI-C08-T1_
- [ ] OTEI-C08-T4 [api] Build the services behind the screens
  - OTEI-BR-085: Hold the amount as a signed decimal with exactly 2 decimal places (a decimal type, never floating point), parsed from the checked text and shown back in the +99999999.99 form.
  - OTEI-BR-087: Build the new transaction from the checked entry fields, card number included. The entered YYYY-MM-DD dates become the origination and processing timestamps, so the data model needs a rule for the time-of-day part, which the entry does not give.
  - _Requirements: OTEI-REQ-F-085, OTEI-REQ-F-087_
  - _Rules: OTEI-BR-085, OTEI-BR-087_
  - _After: OTEI-C08-T1, OTEI-C08-T2, OTEI-C08-T3_
- [ ] OTEI-C08-T5 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-ADD.
  - button "Add transaction"
  - dialog "Confirm new transaction": Nothing is written until Add is chosen (legacy 'Confirm to add this transaction...', 'Invalid value. Valid values are (Y/N)...').
  - message "Result"
  - _Requirements: OTEI-REQ-F-088_
  - _Rules: OTEI-BR-088_
  - _After: OTEI-C08-T2, OTEI-C08-T3, OTEI-C08-T4_
- [ ] OTEI-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C08.json: 6 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-085, OTEI-REQ-F-086, OTEI-REQ-F-087, OTEI-REQ-F-088_
  - _Criteria: OTEI-C08-AC-01, OTEI-C08-AC-02, OTEI-C08-AC-03, OTEI-C08-AC-04, OTEI-C08-AC-05, OTEI-C08-AC-06, OTEI-C08-AC-07_
  - _Golden cases: OTEI-C08-GD-01, OTEI-C08-GD-02, OTEI-C08-GD-03, OTEI-C08-GD-04, OTEI-C08-GD-05, OTEI-C08-GD-06_
  - _After: OTEI-C08-T1, OTEI-C08-T2, OTEI-C08-T3, OTEI-C08-T4, OTEI-C08-T5_
- [ ] OTEI-C08-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-083, OTEI-REQ-F-084, OTEI-REQ-F-085, OTEI-REQ-F-086, OTEI-REQ-F-087, OTEI-REQ-F-088_
  - _After: OTEI-C08-T1, OTEI-C08-T2, OTEI-C08-T3, OTEI-C08-T4, OTEI-C08-T5_

## USPM-C01 Sign on and route by user type (draft)

**Order of replacement:** 122 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
- [ ] USPM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-002, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011_
  - _Rules: USPM-BR-002, USPM-BR-004, USPM-BR-005, USPM-BR-007, USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-011, USPM-BR-012_
  - _After: USPM-C01-T1_
- [ ] USPM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-012, USPM-REQ-F-001, USPM-REQ-F-013_
  - _Rules: USPM-BR-001, USPM-BR-013, USPM-BR-014_
  - _After: USPM-C01-T1_
- [ ] USPM-C01-T4 [api] Build the services behind the screens
  - USPM-BR-003: Upper-case the User ID and password before the lookup and comparison, and carry the upper-cased User ID as the authenticated principal of the session.
  - USPM-BR-006: Look the user up by User ID with a single keyed read of the user store. Treat 'not found' separately from any other read failure so that each gets its own message.
  - USPM-BR-007: When sign-on succeeds, create the session context (user ID, user type, origin = sign-on, first-entry flag) that the menus and later screens read. The server keeps it, for example in a session or a token's claims.
  - _Requirements: USPM-REQ-F-003, USPM-REQ-F-006_
  - _Rules: USPM-BR-003, USPM-BR-006_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3_
- [ ] USPM-C01-T5 [ui-modernization] Build the screen Sign in (S-SIGN-IN)
  - To the prototype: ui-reference/index.html#/S-SIGN-IN.
  - page "Sign in to CardDemo"
  - message "Signed-out notice"
  - text "User ID": Required: 'Please enter User ID ...'; unknown ID: 'User not found. Try again ...' (focus returns to User ID)
  - password "Password": Required: 'Please enter Password ...'; mismatch: 'Wrong Password. Try again ...' (focus returns to Password)
  - button "Sign in"
  - message "Sign-in error"
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _Rules: USPM-BR-001, USPM-BR-002, USPM-BR-003, USPM-BR-004, USPM-BR-005, USPM-BR-006, USPM-BR-007, USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-011, USPM-BR-012, USPM-BR-013, USPM-BR-014, USPM-BR-015_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] USPM-C01-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - button "Sign out"
  - _Requirements: USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-013_
  - _Rules: USPM-BR-008, USPM-BR-009, USPM-BR-010, USPM-BR-014_
  - _After: USPM-C01-T2, USPM-C01-T3, USPM-C01-T4_
- [ ] USPM-C01-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 16 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C01.json: 22 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _Criteria: USPM-C01-AC-01, USPM-C01-AC-02, USPM-C01-AC-03, USPM-C01-AC-04, USPM-C01-AC-05, USPM-C01-AC-06, USPM-C01-AC-07, USPM-C01-AC-08, USPM-C01-AC-09, USPM-C01-AC-10, USPM-C01-AC-11, USPM-C01-AC-12, USPM-C01-AC-13, USPM-C01-AC-14, USPM-C01-AC-15, USPM-C01-AC-16_
  - _Golden cases: USPM-C01-GD-01, USPM-C01-GD-02, USPM-C01-GD-03, USPM-C01-GD-04, USPM-C01-GD-05, USPM-C01-GD-06, USPM-C01-GD-07, USPM-C01-GD-08, USPM-C01-GD-09, USPM-C01-GD-10, USPM-C01-GD-11, USPM-C01-GD-12, USPM-C01-GD-13, USPM-C01-GD-14, USPM-C01-GD-15, USPM-C01-GD-16, USPM-C01-GD-17, USPM-C01-GD-18, USPM-C01-GD-19, USPM-C01-GD-20, USPM-C01-GD-21, USPM-C01-GD-22_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_
- [ ] USPM-C01-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-001, USPM-REQ-F-002, USPM-REQ-F-003, USPM-REQ-F-004, USPM-REQ-F-005, USPM-REQ-F-006, USPM-REQ-F-007, USPM-REQ-F-008, USPM-REQ-F-009, USPM-REQ-F-010, USPM-REQ-F-011, USPM-REQ-F-012, USPM-REQ-F-013, USPM-REQ-F-014_
  - _After: USPM-C01-T1, USPM-C01-T2, USPM-C01-T3, USPM-C01-T4, USPM-C01-T5, USPM-C01-T6_

## USPM-C02 Browse the user list (draft)

**Order of replacement:** 123 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033_
- [ ] USPM-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-018, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-028_
  - _Rules: USPM-BR-016, USPM-BR-017, USPM-BR-018, USPM-BR-020, USPM-BR-021, USPM-BR-025, USPM-BR-026, USPM-BR-032_
  - _After: USPM-C02-T1_
- [ ] USPM-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-030, USPM-REQ-F-019, USPM-REQ-F-029_
  - _Rules: USPM-BR-022, USPM-BR-033, USPM-BR-034, USPM-BR-035_
  - _After: USPM-C02-T1_
- [ ] USPM-C02-T4 [api] Build the services behind the screens
  - USPM-BR-023: Keep the first User ID on the page as the cursor for Back (keyset pagination: the 10 IDs below it in descending order, shown ascending).
  - USPM-BR-024: Keep the last User ID on the page as the cursor for Next (keyset pagination: IDs greater than it, ascending, limit 10, plus one look-ahead row to decide whether a next page exists).
  - USPM-BR-038: When leaving the list, pass navigation context to the target screen (origin = user list, first entry) so that its Back returns here. Fall back to sign-on when there is no target or no session.
  - _Requirements: USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-033_
  - _Rules: USPM-BR-023, USPM-BR-024, USPM-BR-038_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3_
- [ ] USPM-C02-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - search "Find user by ID": Looking up one user: blank: 'User ID can NOT be empty...'; unknown: 'User ID NOT found...'
  - table "Users"
  - button "Edit"
  - table "Pages"
  - message "List message"
  - _Requirements: USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-032, USPM-REQ-F-033, USPM-REQ-F-031_
  - _Rules: USPM-BR-018, USPM-BR-019, USPM-BR-020, USPM-BR-021, USPM-BR-022, USPM-BR-023, USPM-BR-024, USPM-BR-025, USPM-BR-026, USPM-BR-027, USPM-BR-028, USPM-BR-029, USPM-BR-030, USPM-BR-031, USPM-BR-032, USPM-BR-033, USPM-BR-034, USPM-BR-035, USPM-BR-036, USPM-BR-037, USPM-BR-038_
  - _After: USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_
- [ ] USPM-C02-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - link "Users"
  - message "Session required"
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-031_
  - _Rules: USPM-BR-016, USPM-BR-017, USPM-BR-036_
  - _After: USPM-C02-T2, USPM-C02-T3, USPM-C02-T4_
- [ ] USPM-C02-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 25 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C02.json: 22 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033_
  - _Criteria: USPM-C02-AC-01, USPM-C02-AC-02, USPM-C02-AC-03, USPM-C02-AC-04, USPM-C02-AC-05, USPM-C02-AC-06, USPM-C02-AC-07, USPM-C02-AC-08, USPM-C02-AC-09, USPM-C02-AC-10, USPM-C02-AC-11, USPM-C02-AC-12, USPM-C02-AC-13, USPM-C02-AC-14, USPM-C02-AC-15, USPM-C02-AC-16, USPM-C02-AC-17, USPM-C02-AC-18, USPM-C02-AC-19, USPM-C02-AC-20, USPM-C02-AC-21, USPM-C02-AC-22, USPM-C02-AC-23, USPM-C02-AC-24, USPM-C02-AC-25_
  - _Golden cases: USPM-C02-GD-01, USPM-C02-GD-02, USPM-C02-GD-03, USPM-C02-GD-04, USPM-C02-GD-05, USPM-C02-GD-06, USPM-C02-GD-07, USPM-C02-GD-08, USPM-C02-GD-09, USPM-C02-GD-10, USPM-C02-GD-11, USPM-C02-GD-12, USPM-C02-GD-13, USPM-C02-GD-14, USPM-C02-GD-15, USPM-C02-GD-16, USPM-C02-GD-17, USPM-C02-GD-18, USPM-C02-GD-19, USPM-C02-GD-20, USPM-C02-GD-21, USPM-C02-GD-22_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4, USPM-C02-T5, USPM-C02-T6_
- [ ] USPM-C02-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-015, USPM-REQ-N-001, USPM-REQ-F-016, USPM-REQ-F-017, USPM-REQ-F-018, USPM-REQ-F-019, USPM-REQ-F-020, USPM-REQ-F-021, USPM-REQ-F-022, USPM-REQ-F-023, USPM-REQ-F-024, USPM-REQ-F-025, USPM-REQ-F-026, USPM-REQ-F-027, USPM-REQ-F-028, USPM-REQ-F-029, USPM-REQ-F-030, USPM-REQ-F-031, USPM-REQ-F-032, USPM-REQ-F-033_
  - _After: USPM-C02-T1, USPM-C02-T2, USPM-C02-T3, USPM-C02-T4, USPM-C02-T5, USPM-C02-T6_

## USPM-C03 Choose a user to update or delete (draft)

**Order of replacement:** 124 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
- [ ] USPM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037_
  - _Rules: USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042_
  - _After: USPM-C03-T1_
- [ ] USPM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-038_
  - _Rules: USPM-BR-043, USPM-BR-044_
  - _After: USPM-C03-T1_
- [ ] USPM-C03-T4 [api] Build the services behind the screens
  - USPM-BR-043: Treat the selection as request-scoped: derive it from each submission and clear any selected action or user left from an earlier request, so a stale selection never opens Update or Delete.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _Rules: USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042, USPM-BR-043, USPM-BR-044_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3_
- [ ] USPM-C03-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - button "Edit"
  - button "Delete"
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _Rules: USPM-BR-039, USPM-BR-040, USPM-BR-041, USPM-BR-042, USPM-BR-043, USPM-BR-044_
  - _After: USPM-C03-T2, USPM-C03-T3, USPM-C03-T4_
- [ ] USPM-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C03.json: 6 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _Criteria: USPM-C03-AC-01, USPM-C03-AC-02, USPM-C03-AC-03, USPM-C03-AC-04, USPM-C03-AC-05, USPM-C03-AC-06_
  - _Golden cases: USPM-C03-GD-01, USPM-C03-GD-02, USPM-C03-GD-03, USPM-C03-GD-04, USPM-C03-GD-05, USPM-C03-GD-06_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5_
- [ ] USPM-C03-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-034, USPM-REQ-F-035, USPM-REQ-F-036, USPM-REQ-F-037, USPM-REQ-F-038_
  - _After: USPM-C03-T1, USPM-C03-T2, USPM-C03-T3, USPM-C03-T4, USPM-C03-T5_

## USPM-C04 Add a user (draft)

**Order of replacement:** 125 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049_
- [ ] USPM-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-048_
  - _Rules: USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-056_
  - _After: USPM-C04-T1_
- [ ] USPM-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-049, USPM-REQ-F-047_
  - _Rules: USPM-BR-055, USPM-BR-057_
  - _After: USPM-C04-T1_
- [ ] USPM-C04-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049_
  - _Rules: USPM-BR-045, USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3_
- [ ] USPM-C04-T5 [ui-modernization] Build the screen Add user (S-USER-ADD)
  - To the prototype: ui-reference/index.html#/S-USER-ADD.
  - form "New user"
  - text "First name": 'First Name can NOT be empty...'
  - text "Last name": 'Last Name can NOT be empty...'
  - text "User ID": 'User ID can NOT be empty...'; taken: 'User ID already exist...'
  - password "Password": 'Password can NOT be empty...'
  - radio "User type": 'User Type can NOT be empty...'
  - button "Add user"
  - message "Add result"
  - _Requirements: USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049_
  - _Rules: USPM-BR-046, USPM-BR-047, USPM-BR-048, USPM-BR-049, USPM-BR-050, USPM-BR-051, USPM-BR-052, USPM-BR-053, USPM-BR-054, USPM-BR-055, USPM-BR-056, USPM-BR-057_
  - _After: USPM-C04-T2, USPM-C04-T3, USPM-C04-T4_
- [ ] USPM-C04-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - nav "Main navigation"
  - message "Session required"
  - _Requirements: USPM-REQ-F-039, USPM-REQ-N-002_
  - _Rules: USPM-BR-045, USPM-BR-046_
  - _After: USPM-C04-T2, USPM-C04-T3, USPM-C04-T4_
- [ ] USPM-C04-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 15 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C04.json: 20 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049_
  - _Criteria: USPM-C04-AC-01, USPM-C04-AC-02, USPM-C04-AC-03, USPM-C04-AC-04, USPM-C04-AC-05, USPM-C04-AC-06, USPM-C04-AC-07, USPM-C04-AC-08, USPM-C04-AC-09, USPM-C04-AC-10, USPM-C04-AC-11, USPM-C04-AC-12, USPM-C04-AC-13, USPM-C04-AC-14, USPM-C04-AC-15_
  - _Golden cases: USPM-C04-GD-01, USPM-C04-GD-02, USPM-C04-GD-03, USPM-C04-GD-04, USPM-C04-GD-05, USPM-C04-GD-06, USPM-C04-GD-07, USPM-C04-GD-08, USPM-C04-GD-09, USPM-C04-GD-10, USPM-C04-GD-11, USPM-C04-GD-12, USPM-C04-GD-13, USPM-C04-GD-14, USPM-C04-GD-15, USPM-C04-GD-16, USPM-C04-GD-17, USPM-C04-GD-18, USPM-C04-GD-19, USPM-C04-GD-20_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5, USPM-C04-T6_
- [ ] USPM-C04-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-039, USPM-REQ-N-002, USPM-REQ-F-040, USPM-REQ-F-041, USPM-REQ-F-042, USPM-REQ-F-043, USPM-REQ-F-044, USPM-REQ-F-045, USPM-REQ-F-046, USPM-REQ-N-003, USPM-REQ-F-047, USPM-REQ-F-048, USPM-REQ-F-049_
  - _After: USPM-C04-T1, USPM-C04-T2, USPM-C04-T3, USPM-C04-T4, USPM-C04-T5, USPM-C04-T6_

## USPM-C05 Update a user (draft)

**Order of replacement:** 126 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
- [ ] USPM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-051_
  - _Rules: USPM-BR-059_
  - _After: USPM-C05-T1_
- [ ] USPM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-052_
  - _Rules: USPM-BR-060_
  - _After: USPM-C05-T1_
- [ ] USPM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-051, USPM-REQ-F-052_
  - _Rules: USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3_
- [ ] USPM-C05-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT)
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - button "Save": Nothing changed: 'Please modify to update ...'
  - message "Save result"
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
  - _Rules: USPM-BR-058, USPM-BR-059, USPM-BR-060_
  - _After: USPM-C05-T2, USPM-C05-T3, USPM-C05-T4_
- [ ] USPM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 2 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C05.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
  - _Criteria: USPM-C05-AC-01, USPM-C05-AC-02_
  - _Golden cases: USPM-C05-GD-01, USPM-C05-GD-02_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_
- [ ] USPM-C05-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-050, USPM-REQ-F-051, USPM-REQ-F-052_
  - _After: USPM-C05-T1, USPM-C05-T2, USPM-C05-T3, USPM-C05-T4, USPM-C05-T5_

## USPM-C06 Look up a user for update (draft)

**Order of replacement:** 127 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004_
- [ ] USPM-C06-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-057, USPM-REQ-N-004_
  - _Rules: USPM-BR-061, USPM-BR-062, USPM-BR-066, USPM-BR-068_
  - _After: USPM-C06-T1_
- [ ] USPM-C06-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-058, USPM-REQ-F-055, USPM-REQ-F-056_
  - _Rules: USPM-BR-063, USPM-BR-064, USPM-BR-065, USPM-BR-067_
  - _After: USPM-C06-T1_
- [ ] USPM-C06-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004_
  - _Rules: USPM-BR-061, USPM-BR-062, USPM-BR-063, USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068_
  - _After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3_
- [ ] USPM-C06-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT)
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - form "User details"
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - password "Password": 'Password can NOT be empty...'
  - message "Save result"
  - _Requirements: USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004_
  - _Rules: USPM-BR-062, USPM-BR-063, USPM-BR-064, USPM-BR-065, USPM-BR-066, USPM-BR-067, USPM-BR-068_
  - _After: USPM-C06-T2, USPM-C06-T3, USPM-C06-T4_
- [ ] USPM-C06-T6 [ui-modernization] Build the screen CardDemo header and navigation (S-APP-SHELL)
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - message "Session required"
  - _Requirements: USPM-REQ-F-053_
  - _Rules: USPM-BR-061_
  - _After: USPM-C06-T2, USPM-C06-T3, USPM-C06-T4_
- [ ] USPM-C06-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C06.json: 13 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004_
  - _Criteria: USPM-C06-AC-01, USPM-C06-AC-02, USPM-C06-AC-03, USPM-C06-AC-04, USPM-C06-AC-05, USPM-C06-AC-06, USPM-C06-AC-07, USPM-C06-AC-08_
  - _Golden cases: USPM-C06-GD-01, USPM-C06-GD-02, USPM-C06-GD-03, USPM-C06-GD-04, USPM-C06-GD-05, USPM-C06-GD-06, USPM-C06-GD-07, USPM-C06-GD-08, USPM-C06-GD-09, USPM-C06-GD-10, USPM-C06-GD-11, USPM-C06-GD-12, USPM-C06-GD-13_
  - _After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4, USPM-C06-T5, USPM-C06-T6_
- [ ] USPM-C06-T8 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-053, USPM-REQ-F-054, USPM-REQ-F-055, USPM-REQ-F-056, USPM-REQ-F-057, USPM-REQ-F-058, USPM-REQ-N-004_
  - _After: USPM-C06-T1, USPM-C06-T2, USPM-C06-T3, USPM-C06-T4, USPM-C06-T5, USPM-C06-T6_

## USPM-C07 Update a user's security profile (draft)

**Order of replacement:** 128 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
- [ ] USPM-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-N-005_
  - _Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-079_
  - _After: USPM-C07-T1_
- [ ] USPM-C07-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-068_
  - _Rules: USPM-BR-078_
  - _After: USPM-C07-T1_
- [ ] USPM-C07-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-078, USPM-BR-079_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3_
- [ ] USPM-C07-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT)
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - display "User ID": Missing: 'User ID can NOT be empty...'; not on file: 'User ID NOT found...'
  - text "First name": 'First Name can NOT be empty...'
  - text "Last name": 'Last Name can NOT be empty...'
  - password "Password": 'Password can NOT be empty...'
  - radio "User type": 'User Type can NOT be empty...'
  - button "Save": Nothing changed: 'Please modify to update ...'
  - message "Save result"
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _Rules: USPM-BR-069, USPM-BR-070, USPM-BR-071, USPM-BR-072, USPM-BR-073, USPM-BR-074, USPM-BR-075, USPM-BR-076, USPM-BR-077, USPM-BR-078, USPM-BR-079_
  - _After: USPM-C07-T2, USPM-C07-T3, USPM-C07-T4_
- [ ] USPM-C07-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C07.json: 18 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _Criteria: USPM-C07-AC-01, USPM-C07-AC-02, USPM-C07-AC-03, USPM-C07-AC-04, USPM-C07-AC-05, USPM-C07-AC-06, USPM-C07-AC-07, USPM-C07-AC-08, USPM-C07-AC-09, USPM-C07-AC-10, USPM-C07-AC-11, USPM-C07-AC-12_
  - _Golden cases: USPM-C07-GD-01, USPM-C07-GD-02, USPM-C07-GD-03, USPM-C07-GD-04, USPM-C07-GD-05, USPM-C07-GD-06, USPM-C07-GD-07, USPM-C07-GD-08, USPM-C07-GD-09, USPM-C07-GD-10, USPM-C07-GD-11, USPM-C07-GD-12, USPM-C07-GD-13, USPM-C07-GD-14, USPM-C07-GD-15, USPM-C07-GD-16, USPM-C07-GD-17, USPM-C07-GD-18_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_
- [ ] USPM-C07-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-059, USPM-REQ-F-060, USPM-REQ-F-061, USPM-REQ-F-062, USPM-REQ-F-063, USPM-REQ-F-064, USPM-REQ-F-065, USPM-REQ-F-066, USPM-REQ-F-067, USPM-REQ-F-068, USPM-REQ-N-005_
  - _After: USPM-C07-T1, USPM-C07-T2, USPM-C07-T3, USPM-C07-T4, USPM-C07-T5_

## USPM-C08 Navigate the Update User screen (draft)

**Order of replacement:** 129 of 152, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
- [ ] USPM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-069_
  - _Rules: USPM-BR-080, USPM-BR-081_
  - _After: USPM-C08-T1_
- [ ] USPM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-071_
  - _Rules: USPM-BR-083_
  - _After: USPM-C08-T1_
- [ ] USPM-C08-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-071_
  - _Rules: USPM-BR-080, USPM-BR-081, USPM-BR-083_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3_
- [ ] USPM-C08-T5 [ui-modernization] Build the screen Edit user (S-USER-EDIT)
  - To the prototype: ui-reference/index.html#/S-USER-EDIT.
  - button "Save": Nothing changed: 'Please modify to update ...'
  - button "Save and close"
  - link "Cancel"
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _Rules: USPM-BR-080, USPM-BR-081, USPM-BR-082, USPM-BR-083, USPM-BR-084_
  - _After: USPM-C08-T2, USPM-C08-T3, USPM-C08-T4_
- [ ] USPM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C08.json: 10 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _Criteria: USPM-C08-AC-01, USPM-C08-AC-02, USPM-C08-AC-03, USPM-C08-AC-04, USPM-C08-AC-05, USPM-C08-AC-06_
  - _Golden cases: USPM-C08-GD-01, USPM-C08-GD-02, USPM-C08-GD-03, USPM-C08-GD-04, USPM-C08-GD-05, USPM-C08-GD-06, USPM-C08-GD-07, USPM-C08-GD-08, USPM-C08-GD-09, USPM-C08-GD-10_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5_
- [ ] USPM-C08-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-069, USPM-REQ-F-070, USPM-REQ-F-071, USPM-REQ-F-072_
  - _After: USPM-C08-T1, USPM-C08-T2, USPM-C08-T3, USPM-C08-T4, USPM-C08-T5_

## USPM-C09 Look up a user for deletion (draft)

**Order of replacement:** 130 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
- [ ] USPM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-075, USPM-REQ-F-077_
  - _Rules: USPM-BR-085, USPM-BR-087, USPM-BR-089_
  - _After: USPM-C09-T1_
- [ ] USPM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-078, USPM-REQ-F-074, USPM-REQ-F-076_
  - _Rules: USPM-BR-086, USPM-BR-088, USPM-BR-090_
  - _After: USPM-C09-T1_
- [ ] USPM-C09-T4 [api] Build the services behind the screens
  - USPM-BR-091: Use a plain keyed read for the confirmation view. Hold no lock across the administrator's think time; the delete itself reads and removes the record in its own transaction.
  - _Requirements: USPM-REQ-N-006_
  - _Rules: USPM-BR-091_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3_
- [ ] USPM-C09-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - search "Find user by ID": Looking up one user: blank: 'User ID can NOT be empty...'; unknown: 'User ID NOT found...'
  - button "Delete"
  - message "List message"
  - dialog "Delete this user?"
  - button "Cancel"
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
  - _Rules: USPM-BR-085, USPM-BR-086, USPM-BR-087, USPM-BR-088, USPM-BR-089, USPM-BR-090, USPM-BR-091_
  - _After: USPM-C09-T2, USPM-C09-T3, USPM-C09-T4_
- [ ] USPM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C09.json: 4 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
  - _Criteria: USPM-C09-AC-01, USPM-C09-AC-02, USPM-C09-AC-03, USPM-C09-AC-04, USPM-C09-AC-05, USPM-C09-AC-06, USPM-C09-AC-07_
  - _Golden cases: USPM-C09-GD-01, USPM-C09-GD-02, USPM-C09-GD-03, USPM-C09-GD-04_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_
- [ ] USPM-C09-T7 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074, USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-F-078, USPM-REQ-N-006_
  - _After: USPM-C09-T1, USPM-C09-T2, USPM-C09-T3, USPM-C09-T4, USPM-C09-T5_

## USPM-C10 Delete a user (draft)

**Order of replacement:** 131 of 152, money, security and audit. Money, security or audit, so last: it touches security, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C10-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
- [ ] USPM-C10-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080_
  - _Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094_
  - _After: USPM-C10-T1_
- [ ] USPM-C10-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-082, USPM-REQ-F-083, USPM-REQ-F-081_
  - _Rules: USPM-BR-095, USPM-BR-096, USPM-BR-097_
  - _After: USPM-C10-T1_
- [ ] USPM-C10-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094, USPM-BR-095, USPM-BR-096, USPM-BR-097_
  - _After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3_
- [ ] USPM-C10-T5 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - message "List message"
  - button "Delete user": User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...'
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _Rules: USPM-BR-092, USPM-BR-093, USPM-BR-094, USPM-BR-095, USPM-BR-096, USPM-BR-097_
  - _After: USPM-C10-T2, USPM-C10-T3, USPM-C10-T4_
- [ ] USPM-C10-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C10.json: 13 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _Criteria: USPM-C10-AC-01, USPM-C10-AC-02, USPM-C10-AC-03, USPM-C10-AC-04, USPM-C10-AC-05, USPM-C10-AC-06_
  - _Golden cases: USPM-C10-GD-01, USPM-C10-GD-02, USPM-C10-GD-03, USPM-C10-GD-04, USPM-C10-GD-05, USPM-C10-GD-06, USPM-C10-GD-07, USPM-C10-GD-08, USPM-C10-GD-09, USPM-C10-GD-10, USPM-C10-GD-11, USPM-C10-GD-12, USPM-C10-GD-13_
  - _After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3, USPM-C10-T4, USPM-C10-T5_
- [ ] USPM-C10-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-079, USPM-REQ-F-080, USPM-REQ-F-081, USPM-REQ-F-082, USPM-REQ-F-083_
  - _After: USPM-C10-T1, USPM-C10-T2, USPM-C10-T3, USPM-C10-T4, USPM-C10-T5_

## USPM-C11 Navigate the Delete User screen (draft)

**Order of replacement:** 132 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] USPM-C11-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSUSR01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
- [ ] USPM-C11-T2 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _Rules: USPM-BR-098, USPM-BR-099, USPM-BR-100, USPM-BR-101_
  - _After: USPM-C11-T1_
- [ ] USPM-C11-T3 [ui-modernization] Build the screen Users (S-USER-LIST)
  - To the prototype: ui-reference/index.html#/S-USER-LIST.
  - button "Delete user": User ID required: 'User ID can NOT be empty...'; already gone: 'User ID NOT found...'
  - button "Cancel"
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _Rules: USPM-BR-098, USPM-BR-099, USPM-BR-100, USPM-BR-101_
  - _After: USPM-C11-T2_
- [ ] USPM-C11-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C11.json: 7 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _Criteria: USPM-C11-AC-01, USPM-C11-AC-02, USPM-C11-AC-03, USPM-C11-AC-04_
  - _Golden cases: USPM-C11-GD-01, USPM-C11-GD-02, USPM-C11-GD-03, USPM-C11-GD-04, USPM-C11-GD-05, USPM-C11-GD-06, USPM-C11-GD-07_
  - _After: USPM-C11-T1, USPM-C11-T2, USPM-C11-T3_
- [ ] USPM-C11-T5 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-084, USPM-REQ-F-085, USPM-REQ-F-086, USPM-REQ-F-087_
  - _After: USPM-C11-T1, USPM-C11-T2, USPM-C11-T3_

## SOAA-C01 Administration menu routing (draft)

**Order of replacement:** 133 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] SOAA-C01-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COADM02Y, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
  - _Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001_
- [ ] SOAA-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: SOAA-BR-008.
  - _Requirements: SOAA-REQ-F-004, SOAA-REQ-F-006, SOAA-REQ-N-001, SOAA-REQ-F-008_
  - _Rules: SOAA-BR-004, SOAA-BR-006, SOAA-BR-008, SOAA-BR-009_
  - _After: SOAA-C01-T1_
- [ ] SOAA-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: SOAA-REQ-F-007_
  - _Rules: SOAA-BR-007_
  - _After: SOAA-C01-T1_
- [ ] SOAA-C01-T4 [api] Build the services behind the screens
  - SOAA-BR-002: The menu screen needs a submit action that sends the entered option to the server as a menu selection. The first display of the menu must be told apart from a submission, so that opening the menu never acts as a selection.
  - SOAA-BR-003: Trim the entered option, read it as an integer and show it back as two digits (for example '1' becomes '01'). Do this before checking it against the range 1–6; a numeric input or a list of options can replace this padding in the new screen.
  - _Requirements: SOAA-REQ-F-002, SOAA-REQ-F-003_
  - _Rules: SOAA-BR-002, SOAA-BR-003_
  - _After: SOAA-C01-T1, SOAA-C01-T2, SOAA-C01-T3_
- [ ] SOAA-C01-T5 [ui-modernization] Build the screen Administration (S-ADMIN-HOME)
  - To the prototype: ui-reference/index.html#/S-ADMIN-HOME.
  - section "Administration"
  - link "Users"
  - link "Add user"
  - link "Edit user"
  - link "Delete user"
  - link "Transaction types"
  - link "Maintain transaction type"
  - message "Admin menu message": A function not in the list shows 'Please enter a valid option number...' as 'That function is not available - choose one of the functions listed.'; a function that is not installed shows 'This option is not installed ...'; a key with no action shows 'Invalid key pressed. Please see below...' as 'That key has no action here - use a link or the shortcuts shown.'
  - display "Access"
  - _Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001_
  - _Rules: SOAA-BR-001, SOAA-BR-002, SOAA-BR-003, SOAA-BR-004, SOAA-BR-005, SOAA-BR-006, SOAA-BR-007, SOAA-BR-008, SOAA-BR-009_
  - _After: SOAA-C01-T2, SOAA-C01-T3, SOAA-C01-T4_
- [ ] SOAA-C01-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C01.json: 16 cases, 6 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001_
  - _Criteria: SOAA-C01-AC-01, SOAA-C01-AC-02, SOAA-C01-AC-03, SOAA-C01-AC-04, SOAA-C01-AC-05, SOAA-C01-AC-06, SOAA-C01-AC-07, SOAA-C01-AC-08, SOAA-C01-AC-09, SOAA-C01-AC-10, SOAA-C01-AC-11, SOAA-C01-AC-12, SOAA-C01-AC-13, SOAA-C01-AC-14_
  - _Golden cases: SOAA-C01-GD-01, SOAA-C01-GD-02, SOAA-C01-GD-03, SOAA-C01-GD-04, SOAA-C01-GD-05, SOAA-C01-GD-06, SOAA-C01-GD-07, SOAA-C01-GD-08, SOAA-C01-GD-09, SOAA-C01-GD-10, SOAA-C01-GD-11, SOAA-C01-GD-12, SOAA-C01-GD-13, SOAA-C01-GD-14, SOAA-C01-GD-15, SOAA-C01-GD-16_
  - _After: SOAA-C01-T1, SOAA-C01-T2, SOAA-C01-T3, SOAA-C01-T4, SOAA-C01-T5_
- [ ] SOAA-C01-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-001, SOAA-REQ-F-002, SOAA-REQ-F-003, SOAA-REQ-F-004, SOAA-REQ-F-005, SOAA-REQ-F-006, SOAA-REQ-F-007, SOAA-REQ-F-008, SOAA-REQ-N-001_
  - _After: SOAA-C01-T1, SOAA-C01-T2, SOAA-C01-T3, SOAA-C01-T4, SOAA-C01-T5_

## SOAA-C02 Main menu routing (draft)

**Order of replacement:** 134 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.

- [ ] SOAA-C02-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COMEN02Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
- [ ] SOAA-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: SOAA-BR-018.
  - _Requirements: SOAA-REQ-F-016, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-017_
  - _Rules: SOAA-BR-017, SOAA-BR-018, SOAA-BR-019, SOAA-BR-020_
  - _After: SOAA-C02-T1_
- [ ] SOAA-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: SOAA-REQ-F-020, SOAA-REQ-F-010, SOAA-REQ-F-011_
  - _Rules: SOAA-BR-011, SOAA-BR-012, SOAA-BR-021_
  - _After: SOAA-C02-T1_
- [ ] SOAA-C02-T4 [api] Build the services behind the screens
  - SOAA-BR-014: Trim the entered option, read it as an integer and show it back as two digits (for example '7' becomes '07'). Do this before the 1–11 range check and the admin-only check; a numeric input or a list of options can replace this padding in the new screen.
  - _Requirements: SOAA-REQ-F-013_
  - _Rules: SOAA-BR-014_
  - _After: SOAA-C02-T1, SOAA-C02-T2, SOAA-C02-T3_
- [ ] SOAA-C02-T5 [ui-modernization] Build the screen Home (S-HOME)
  - To the prototype: ui-reference/index.html#/S-HOME.
  - section "What would you like to do?"
  - link "View account"
  - link "Update account"
  - link "Pay balance"
  - link "Cards"
  - link "Card details"
  - link "Edit card"
  - link "Transactions"
  - link "Transaction details"
  - link "Add transaction"
  - link "Transaction reports"
  - link "Pending authorizations"
  - message "Menu message": Only functions the user may open are offered as links; if another is requested (for example from a bookmark) show 'Please enter a valid option number...' as 'That function is not available - choose one of the functions listed.'; an admin-only function shows 'No access - Admin Only option...'; a key with no action shows 'Invalid key pressed. Please see below...' as 'That key has no action here - use a link or the shortcuts shown.'; Pending Authorization View not installed shows 'This option Pending Authorization View is not installed...'.
  - display "Signed-in session required"
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
  - _Rules: SOAA-BR-010, SOAA-BR-011, SOAA-BR-012, SOAA-BR-013, SOAA-BR-014, SOAA-BR-015, SOAA-BR-016, SOAA-BR-017, SOAA-BR-018, SOAA-BR-019, SOAA-BR-020, SOAA-BR-021_
  - _After: SOAA-C02-T2, SOAA-C02-T3, SOAA-C02-T4_
- [ ] SOAA-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C02.json: 16 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
  - _Criteria: SOAA-C02-AC-01, SOAA-C02-AC-02, SOAA-C02-AC-03, SOAA-C02-AC-04, SOAA-C02-AC-05, SOAA-C02-AC-06, SOAA-C02-AC-07, SOAA-C02-AC-08, SOAA-C02-AC-09, SOAA-C02-AC-10, SOAA-C02-AC-11, SOAA-C02-AC-12, SOAA-C02-AC-13, SOAA-C02-AC-14_
  - _Golden cases: SOAA-C02-GD-01, SOAA-C02-GD-02, SOAA-C02-GD-03, SOAA-C02-GD-04, SOAA-C02-GD-05, SOAA-C02-GD-06, SOAA-C02-GD-07, SOAA-C02-GD-08, SOAA-C02-GD-09, SOAA-C02-GD-10, SOAA-C02-GD-11, SOAA-C02-GD-12, SOAA-C02-GD-13, SOAA-C02-GD-14, SOAA-C02-GD-15, SOAA-C02-GD-16_
  - _After: SOAA-C02-T1, SOAA-C02-T2, SOAA-C02-T3, SOAA-C02-T4, SOAA-C02-T5_
- [ ] SOAA-C02-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-009, SOAA-REQ-F-010, SOAA-REQ-F-011, SOAA-REQ-F-012, SOAA-REQ-F-013, SOAA-REQ-F-014, SOAA-REQ-F-015, SOAA-REQ-F-016, SOAA-REQ-F-017, SOAA-REQ-F-018, SOAA-REQ-F-019, SOAA-REQ-F-020_
  - _After: SOAA-C02-T1, SOAA-C02-T2, SOAA-C02-T3, SOAA-C02-T4, SOAA-C02-T5_

## SOAA-C03 Transaction report request and submission (draft)

**Order of replacement:** 135 of 152, money, security and audit. Money, security or audit, so last: it touches reporting only, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] SOAA-C03-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVTRA05Y.
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
- [ ] SOAA-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-044_
  - _Rules: SOAA-BR-026, SOAA-BR-027, SOAA-BR-028, SOAA-BR-029, SOAA-BR-030, SOAA-BR-032, SOAA-BR-033, SOAA-BR-034, SOAA-BR-035, SOAA-BR-036, SOAA-BR-037, SOAA-BR-038, SOAA-BR-039, SOAA-BR-040, SOAA-BR-041, SOAA-BR-045_
  - _After: SOAA-C03-T1_
- [ ] SOAA-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: SOAA-REQ-F-042, SOAA-REQ-F-022, SOAA-REQ-F-043_
  - _Rules: SOAA-BR-023, SOAA-BR-043, SOAA-BR-044_
  - _After: SOAA-C03-T1_
- [ ] SOAA-C03-T4 [api] Build the services behind the screens
  - SOAA-BR-031: Read each custom date part as a number and build the start and end dates as YYYY-MM-DD (month and day two digits, year four) before the calendar check. A date-picker or typed date fields in the new screen can replace this step.
  - SOAA-BR-042: A confirmed request becomes a message to the batch scheduler: run the transaction-report job with the report name and the start and end dates as parameters. The scheduler must say whether it accepted the request, so that a failure can be reported to the operator. The line-by-line, 80-character, 1000-line job text is not needed.
  - _Requirements: SOAA-REQ-F-030, SOAA-REQ-F-041_
  - _Rules: SOAA-BR-031, SOAA-BR-042_
  - _After: SOAA-C03-T1, SOAA-C03-T2, SOAA-C03-T3_
- [ ] SOAA-C03-T5 [ui-modernization] Build the screen Transaction reports (S-TRANSACTION-REPORTS)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-REPORTS.
  - form "Request a transaction report"
  - radio "Report type": Required: if none is chosen show 'Select a report type to print report...' as 'Select a report type: Monthly, Yearly or Custom period.' and move focus here.
  - date "Start date": Required for Custom: a blank part shows 'Start Date - Month can NOT be empty...', 'Start Date - Day can NOT be empty...' or 'Start Date - Year can NOT be empty...'; a month above 12, a day above 31 or a non-numeric year shows 'Start Date - Not a valid Month...', 'Start Date - Not a valid Day...' or 'Start Date - Not a valid Year...'; a date not on the calendar shows 'Start Date - Not a valid date...' as 'Start date is not a real date - enter it as MM/DD/YYYY.' A date rejected only as outside the supported range (message 2513) is accepted.
  - date "End date": Required for Custom: a blank part shows 'End Date - Month can NOT be empty...', 'End Date - Day can NOT be empty...' or 'End Date - Year can NOT be empty...'; invalid parts show 'End Date - Not a valid Month...', 'End Date - Not a valid Day...' or 'End Date - Not a valid Year...'; a date not on the calendar shows 'End Date - Not a valid date...' as 'End date is not a real date - enter it as MM/DD/YYYY.' A date rejected only as outside the supported range (message 2513) is accepted. The end date is not checked against the start date, so a reversed period is accepted as today.
  - button "Submit report for printing"
  - dialog "Print the <report name> report?": Nothing is submitted until the user confirms ('Please confirm to print the <report name> report...'); only Submit or Cancel can be chosen, so the legacy '"<value>" is not a valid value to confirm...' cannot arise. Cancel clears the form.
  - message "Report status": Shows the first failing check, says what to fix and moves focus to that field.
  - button "Clear"
  - link "Back to Home"
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
  - _Rules: SOAA-BR-022, SOAA-BR-023, SOAA-BR-024, SOAA-BR-025, SOAA-BR-026, SOAA-BR-027, SOAA-BR-028, SOAA-BR-029, SOAA-BR-030, SOAA-BR-031, SOAA-BR-032, SOAA-BR-033, SOAA-BR-034, SOAA-BR-035, SOAA-BR-036, SOAA-BR-037, SOAA-BR-038, SOAA-BR-039, SOAA-BR-040, SOAA-BR-041, SOAA-BR-042, SOAA-BR-043, SOAA-BR-044, SOAA-BR-045_
  - _After: SOAA-C03-T2, SOAA-C03-T3, SOAA-C03-T4_
- [ ] SOAA-C03-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 29 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C03.json: 38 cases, 15 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
  - _Criteria: SOAA-C03-AC-01, SOAA-C03-AC-02, SOAA-C03-AC-03, SOAA-C03-AC-04, SOAA-C03-AC-05, SOAA-C03-AC-06, SOAA-C03-AC-07, SOAA-C03-AC-08, SOAA-C03-AC-09, SOAA-C03-AC-10, SOAA-C03-AC-11, SOAA-C03-AC-12, SOAA-C03-AC-13, SOAA-C03-AC-14, SOAA-C03-AC-15, SOAA-C03-AC-16, SOAA-C03-AC-17, SOAA-C03-AC-18, SOAA-C03-AC-19, SOAA-C03-AC-20, SOAA-C03-AC-21, SOAA-C03-AC-22, SOAA-C03-AC-23, SOAA-C03-AC-24, SOAA-C03-AC-25, SOAA-C03-AC-26, SOAA-C03-AC-27, SOAA-C03-AC-28, SOAA-C03-AC-29_
  - _Golden cases: SOAA-C03-GD-01, SOAA-C03-GD-02, SOAA-C03-GD-03, SOAA-C03-GD-04, SOAA-C03-GD-05, SOAA-C03-GD-06, SOAA-C03-GD-07, SOAA-C03-GD-08, SOAA-C03-GD-09, SOAA-C03-GD-10, SOAA-C03-GD-11, SOAA-C03-GD-12, SOAA-C03-GD-13, SOAA-C03-GD-14, SOAA-C03-GD-15, SOAA-C03-GD-16, SOAA-C03-GD-17, SOAA-C03-GD-18, SOAA-C03-GD-19, SOAA-C03-GD-20, SOAA-C03-GD-21, SOAA-C03-GD-22, SOAA-C03-GD-23, SOAA-C03-GD-24, SOAA-C03-GD-25, SOAA-C03-GD-26, SOAA-C03-GD-27, SOAA-C03-GD-28, SOAA-C03-GD-29, SOAA-C03-GD-30, SOAA-C03-GD-31, SOAA-C03-GD-32, SOAA-C03-GD-33, SOAA-C03-GD-34, SOAA-C03-GD-35, SOAA-C03-GD-36, SOAA-C03-GD-37, SOAA-C03-GD-38_
  - _After: SOAA-C03-T1, SOAA-C03-T2, SOAA-C03-T3, SOAA-C03-T4, SOAA-C03-T5_
- [ ] SOAA-C03-T7 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-021, SOAA-REQ-F-022, SOAA-REQ-F-023, SOAA-REQ-F-024, SOAA-REQ-F-025, SOAA-REQ-F-026, SOAA-REQ-F-027, SOAA-REQ-F-028, SOAA-REQ-F-029, SOAA-REQ-F-030, SOAA-REQ-F-031, SOAA-REQ-F-032, SOAA-REQ-F-033, SOAA-REQ-F-034, SOAA-REQ-F-035, SOAA-REQ-F-036, SOAA-REQ-F-037, SOAA-REQ-F-038, SOAA-REQ-F-039, SOAA-REQ-F-040, SOAA-REQ-F-041, SOAA-REQ-F-042, SOAA-REQ-F-043, SOAA-REQ-F-044_
  - _After: SOAA-C03-T1, SOAA-C03-T2, SOAA-C03-T3, SOAA-C03-T4, SOAA-C03-T5_

## CAPAM-C14 View pending authorization detail (draft)

**Order of replacement:** 136 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] CAPAM-C14-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CAPAM-REQ-F-111, CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-114, CAPAM-REQ-F-115, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126_
- [ ] CAPAM-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-112, CAPAM-REQ-F-116_
  - _Rules: CAPAM-BR-122, CAPAM-BR-127, CAPAM-BR-128_
  - _After: CAPAM-C14-T1_
- [ ] CAPAM-C14-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124_
  - _Rules: CAPAM-BR-129, CAPAM-BR-130, CAPAM-BR-131, CAPAM-BR-132, CAPAM-BR-133, CAPAM-BR-134, CAPAM-BR-135, CAPAM-BR-136_
  - _After: CAPAM-C14-T1_
- [ ] CAPAM-C14-T4 [api] Build the services behind the screens
  - CAPAM-BR-124: Every show, refresh, next and fraud switch looks up the authorization through its account: first a keyed lookup of the account's pending authorization summary by account number, then the authorization by its key within that account only. Never fetch an authorization by its key alone.
  - CAPAM-BR-125: The pending authorization store needs a keyed lookup of the account summary by account number. When the summary is found, the account's authorizations are available. Access is read-only, through the same data service that the list screen uses.
  - CAPAM-BR-126: Authorizations are a child collection of the account summary, keyed by authorization key (date and time), so the selected one can be read directly. 'Next' needs an ordered read, in stored order, of the authorization after the current key within the same account.
  - _Requirements: CAPAM-REQ-F-114, CAPAM-REQ-F-115_
  - _Rules: CAPAM-BR-124, CAPAM-BR-125, CAPAM-BR-126_
  - _After: CAPAM-C14-T1, CAPAM-C14-T2, CAPAM-C14-T3_
- [ ] CAPAM-C14-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - page "Authorization details": Opens only for a selected authorization of a valid account; otherwise the details stay blank and the page says to choose an authorization from the list.
  - display "Card number"
  - display "Date"
  - display "Time"
  - display "Amount"
  - display "Response"
  - display "Reason"
  - display "Card expiry"
  - display "Fraud status"
  - button "Next authorization": Disabled on the account's last authorization, with a note that there are no more.
  - button "Refresh"
  - message "Page message": Only the shortcuts shown act; any other key reloads the selected authorization and says 'Invalid key pressed. Please see below...'.
  - _Requirements: CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126, CAPAM-REQ-F-111_
  - _Rules: CAPAM-BR-121, CAPAM-BR-122, CAPAM-BR-123, CAPAM-BR-127, CAPAM-BR-128, CAPAM-BR-129, CAPAM-BR-130, CAPAM-BR-131, CAPAM-BR-132, CAPAM-BR-133, CAPAM-BR-134, CAPAM-BR-135, CAPAM-BR-136, CAPAM-BR-137, CAPAM-BR-138_
  - _After: CAPAM-C14-T2, CAPAM-C14-T3, CAPAM-C14-T4_
- [ ] CAPAM-C14-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 21 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C14.json: 19 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-111, CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-114, CAPAM-REQ-F-115, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126_
  - _Criteria: CAPAM-C14-AC-01, CAPAM-C14-AC-02, CAPAM-C14-AC-03, CAPAM-C14-AC-04, CAPAM-C14-AC-05, CAPAM-C14-AC-06, CAPAM-C14-AC-07, CAPAM-C14-AC-08, CAPAM-C14-AC-09, CAPAM-C14-AC-10, CAPAM-C14-AC-11, CAPAM-C14-AC-12, CAPAM-C14-AC-13, CAPAM-C14-AC-14, CAPAM-C14-AC-15, CAPAM-C14-AC-16, CAPAM-C14-AC-17, CAPAM-C14-AC-18, CAPAM-C14-AC-19, CAPAM-C14-AC-20, CAPAM-C14-AC-21_
  - _Golden cases: CAPAM-C14-GD-01, CAPAM-C14-GD-02, CAPAM-C14-GD-03, CAPAM-C14-GD-04, CAPAM-C14-GD-05, CAPAM-C14-GD-06, CAPAM-C14-GD-07, CAPAM-C14-GD-08, CAPAM-C14-GD-09, CAPAM-C14-GD-10, CAPAM-C14-GD-11, CAPAM-C14-GD-12, CAPAM-C14-GD-13, CAPAM-C14-GD-14, CAPAM-C14-GD-15, CAPAM-C14-GD-16, CAPAM-C14-GD-17, CAPAM-C14-GD-18, CAPAM-C14-GD-19_
  - _After: CAPAM-C14-T1, CAPAM-C14-T2, CAPAM-C14-T3, CAPAM-C14-T4, CAPAM-C14-T5_
- [ ] CAPAM-C14-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-111, CAPAM-REQ-F-112, CAPAM-REQ-F-113, CAPAM-REQ-F-114, CAPAM-REQ-F-115, CAPAM-REQ-F-116, CAPAM-REQ-F-117, CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120, CAPAM-REQ-F-121, CAPAM-REQ-F-122, CAPAM-REQ-F-123, CAPAM-REQ-F-124, CAPAM-REQ-F-125, CAPAM-REQ-F-126_
  - _After: CAPAM-C14-T1, CAPAM-C14-T2, CAPAM-C14-T3, CAPAM-C14-T4, CAPAM-C14-T5_

## CAPAM-C15 Mark or unmark an authorization as fraud (draft)

**Order of replacement:** 137 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data, money, personal data, record updates; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

- [ ] CAPAM-C15-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): AUTHFRDS (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-132, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-135, CAPAM-REQ-F-136, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
- [ ] CAPAM-C15-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-136_
  - _Rules: CAPAM-BR-139, CAPAM-BR-140, CAPAM-BR-141, CAPAM-BR-142, CAPAM-BR-143, CAPAM-BR-145, CAPAM-BR-146, CAPAM-BR-148_
  - _After: CAPAM-C15-T1_
- [ ] CAPAM-C15-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-135, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
  - _Rules: CAPAM-BR-147, CAPAM-BR-149, CAPAM-BR-150, CAPAM-BR-151, CAPAM-BR-152, CAPAM-BR-153_
  - _After: CAPAM-C15-T1_
- [ ] CAPAM-C15-T4 [api] Build the services behind the screens
  - CAPAM-BR-144: The fraud log is keyed by card number and authorization timestamp. Store the authorization's real date and time (to the millisecond) on the authorization itself, so the fraud log key can be taken directly. Only data migrated from the old store needs the time recovered as 999999999 minus the complemented time key.
  - _Requirements: CAPAM-REQ-F-132_
  - _Rules: CAPAM-BR-144_
  - _After: CAPAM-C15-T1, CAPAM-C15-T2, CAPAM-C15-T3_
- [ ] CAPAM-C15-T5 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL)
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - button "Mark as fraud / Remove fraud mark"
  - dialog "Confirm fraud change"
  - message "Fraud change result"
  - _Requirements: CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-137, CAPAM-REQ-F-140_
  - _Rules: CAPAM-BR-140, CAPAM-BR-141, CAPAM-BR-147, CAPAM-BR-149, CAPAM-BR-152_
  - _After: CAPAM-C15-T2, CAPAM-C15-T3, CAPAM-C15-T4_
- [ ] CAPAM-C15-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C15.json: 17 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-132, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-135, CAPAM-REQ-F-136, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
  - _Criteria: CAPAM-C15-AC-01, CAPAM-C15-AC-02, CAPAM-C15-AC-03, CAPAM-C15-AC-04, CAPAM-C15-AC-05, CAPAM-C15-AC-06, CAPAM-C15-AC-07, CAPAM-C15-AC-08, CAPAM-C15-AC-09, CAPAM-C15-AC-10, CAPAM-C15-AC-11, CAPAM-C15-AC-12, CAPAM-C15-AC-13, CAPAM-C15-AC-14, CAPAM-C15-AC-15, CAPAM-C15-AC-16, CAPAM-C15-AC-17, CAPAM-C15-AC-18, CAPAM-C15-AC-19_
  - _Golden cases: CAPAM-C15-GD-01, CAPAM-C15-GD-02, CAPAM-C15-GD-03, CAPAM-C15-GD-04, CAPAM-C15-GD-05, CAPAM-C15-GD-06, CAPAM-C15-GD-07, CAPAM-C15-GD-08, CAPAM-C15-GD-09, CAPAM-C15-GD-10, CAPAM-C15-GD-11, CAPAM-C15-GD-12, CAPAM-C15-GD-13, CAPAM-C15-GD-14, CAPAM-C15-GD-15, CAPAM-C15-GD-16, CAPAM-C15-GD-17_
  - _After: CAPAM-C15-T1, CAPAM-C15-T2, CAPAM-C15-T3, CAPAM-C15-T4, CAPAM-C15-T5_
- [ ] CAPAM-C15-T7 [compliance] Review the handling of audit, card data, money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-127, CAPAM-REQ-F-128, CAPAM-REQ-F-129, CAPAM-REQ-F-130, CAPAM-REQ-F-131, CAPAM-REQ-F-132, CAPAM-REQ-F-133, CAPAM-REQ-F-134, CAPAM-REQ-F-135, CAPAM-REQ-F-136, CAPAM-REQ-F-137, CAPAM-REQ-F-138, CAPAM-REQ-F-139, CAPAM-REQ-F-140, CAPAM-REQ-F-141_
  - _After: CAPAM-C15-T1, CAPAM-C15-T2, CAPAM-C15-T3, CAPAM-C15-T4, CAPAM-C15-T5_

## CCRM-C01 Browse and filter the credit card list (draft)

**Order of replacement:** 138 of 152, money, security and audit. Money, security or audit, so last: it touches card data, security; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.

- [ ] CCRM-C01-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
- [ ] CCRM-C01-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010_
  - _Rules: CCRM-BR-001, CCRM-BR-003, CCRM-BR-004, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-009, CCRM-BR-010_
  - _After: CCRM-C01-T1_
- [ ] CCRM-C01-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-002, CCRM-REQ-F-012, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
  - _Rules: CCRM-BR-002, CCRM-BR-012, CCRM-BR-016, CCRM-BR-017, CCRM-BR-018_
  - _After: CCRM-C01-T1_
- [ ] CCRM-C01-T4 [api] Build the services behind the screens
  - CCRM-BR-014: The list's paging state needs a page number that starts at 1 when the first matching card of a new search is placed; keep it in the screen's view state (or query parameters) rather than a server conversation area.
  - CCRM-BR-015: Use keyset pagination: keep the first card number of the page shown as the anchor for redisplaying the page or going back, and query by card number with the filters applied (an indexed range read ordered by card number, limit 7).
  - _Requirements: CCRM-REQ-F-014_
  - _Rules: CCRM-BR-014, CCRM-BR-015_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3_
- [ ] CCRM-C01-T5 [ui-modernization] Build the screen Cards (S-CARD-LIST)
  - To the prototype: ui-reference/index.html#/S-CARD-LIST.
  - page "Cards"
  - form "Filter cards"
  - text "Account number": If supplied, 11 digits: 'ACCOUNT FILTER,IF SUPPLIED MUST BE A 11 DIGIT NUMBER'.
  - text "Card number": If supplied, 16 digits: 'CARD ID FILTER,IF SUPPLIED MUST BE A 16 DIGIT NUMBER'.
  - button "Apply filter"
  - table "Cards": Previous is disabled on the first page ('NO PREVIOUS PAGES TO DISPLAY'); Next is disabled on the last ('NO MORE PAGES TO DISPLAY').
  - message "Page message"
  - _Requirements: CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017, CCRM-REQ-F-013_
  - _Rules: CCRM-BR-002, CCRM-BR-003, CCRM-BR-005, CCRM-BR-006, CCRM-BR-007, CCRM-BR-008, CCRM-BR-009, CCRM-BR-010, CCRM-BR-011, CCRM-BR-012, CCRM-BR-013, CCRM-BR-016, CCRM-BR-017, CCRM-BR-018_
  - _After: CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4_
- [ ] CCRM-C01-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 29 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C01.json: 30 cases, 14 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
  - _Criteria: CCRM-C01-AC-01, CCRM-C01-AC-02, CCRM-C01-AC-03, CCRM-C01-AC-04, CCRM-C01-AC-05, CCRM-C01-AC-06, CCRM-C01-AC-07, CCRM-C01-AC-08, CCRM-C01-AC-09, CCRM-C01-AC-10, CCRM-C01-AC-11, CCRM-C01-AC-12, CCRM-C01-AC-13, CCRM-C01-AC-14, CCRM-C01-AC-15, CCRM-C01-AC-16, CCRM-C01-AC-17, CCRM-C01-AC-18, CCRM-C01-AC-19, CCRM-C01-AC-20, CCRM-C01-AC-21, CCRM-C01-AC-22, CCRM-C01-AC-23, CCRM-C01-AC-24, CCRM-C01-AC-25, CCRM-C01-AC-26, CCRM-C01-AC-27, CCRM-C01-AC-28, CCRM-C01-AC-29_
  - _Golden cases: CCRM-C01-GD-01, CCRM-C01-GD-02, CCRM-C01-GD-03, CCRM-C01-GD-04, CCRM-C01-GD-05, CCRM-C01-GD-06, CCRM-C01-GD-07, CCRM-C01-GD-08, CCRM-C01-GD-09, CCRM-C01-GD-10, CCRM-C01-GD-11, CCRM-C01-GD-12, CCRM-C01-GD-13, CCRM-C01-GD-14, CCRM-C01-GD-15, CCRM-C01-GD-16, CCRM-C01-GD-17, CCRM-C01-GD-18, CCRM-C01-GD-19, CCRM-C01-GD-20, CCRM-C01-GD-21, CCRM-C01-GD-22, CCRM-C01-GD-23, CCRM-C01-GD-24, CCRM-C01-GD-25, CCRM-C01-GD-26, CCRM-C01-GD-27, CCRM-C01-GD-28, CCRM-C01-GD-29, CCRM-C01-GD-30_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5_
- [ ] CCRM-C01-T7 [compliance] Review the handling of card data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-001, CCRM-REQ-F-002, CCRM-REQ-F-003, CCRM-REQ-F-004, CCRM-REQ-F-005, CCRM-REQ-F-006, CCRM-REQ-F-007, CCRM-REQ-F-008, CCRM-REQ-F-009, CCRM-REQ-F-010, CCRM-REQ-F-011, CCRM-REQ-F-012, CCRM-REQ-F-013, CCRM-REQ-F-014, CCRM-REQ-F-015, CCRM-REQ-F-016, CCRM-REQ-F-017_
  - _After: CCRM-C01-T1, CCRM-C01-T2, CCRM-C01-T3, CCRM-C01-T4, CCRM-C01-T5_

## DTRB-C04 Print transaction details with page, account and grand totals (draft)

**Order of replacement:** 139 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Find the account to update: they share CVACT03Y.

- [ ] DTRB-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA03Y, CVTRA04Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: CVTRA07Y.
  - _Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016, DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-019, DTRB-REQ-F-020, DTRB-REQ-F-021, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024_
- [ ] DTRB-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: DTRB-REQ-F-019, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024_
  - _Rules: DTRB-BR-017, DTRB-BR-020, DTRB-BR-021, DTRB-BR-022_
  - _After: DTRB-C04-T1_
- [ ] DTRB-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-020, DTRB-REQ-F-021_
  - _Rules: DTRB-BR-014, DTRB-BR-015, DTRB-BR-016, DTRB-BR-018, DTRB-BR-019_
  - _After: DTRB-C04-T1_
- [ ] DTRB-C04-T4 [api] Build the scheduled job
  - DTRB-BR-014: Enriching each transaction needs three keyed lookups: card number to account, type code to type description, and type code plus category code to category description. The account lookup is needed only when the card number changes, so the current card's account can be held in memory. A missing reference record fails the whole run, which is reported as abend 999 with 'INVALID CARD NUMBER : ', 'INVALID TRANSACTION TYPE : ' or 'INVALID TRAN CATG KEY : ' and the key.
  - _Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016_
  - _Rules: DTRB-BR-014_
  - _After: DTRB-C04-T1, DTRB-C04-T2, DTRB-C04-T3_
- [ ] DTRB-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C04.json: 13 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016, DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-019, DTRB-REQ-F-020, DTRB-REQ-F-021, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024_
  - _Criteria: DTRB-C04-AC-01, DTRB-C04-AC-02, DTRB-C04-AC-03, DTRB-C04-AC-04, DTRB-C04-AC-05, DTRB-C04-AC-06, DTRB-C04-AC-07, DTRB-C04-AC-08, DTRB-C04-AC-09, DTRB-C04-AC-10, DTRB-C04-AC-11, DTRB-C04-AC-12_
  - _Golden cases: DTRB-C04-GD-01, DTRB-C04-GD-02, DTRB-C04-GD-03, DTRB-C04-GD-04, DTRB-C04-GD-05, DTRB-C04-GD-06, DTRB-C04-GD-07, DTRB-C04-GD-08, DTRB-C04-GD-09, DTRB-C04-GD-10, DTRB-C04-GD-11, DTRB-C04-GD-12, DTRB-C04-GD-13_
  - _After: DTRB-C04-T1, DTRB-C04-T2, DTRB-C04-T3, DTRB-C04-T4_
- [ ] DTRB-C04-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTRB-REQ-F-015, DTRB-REQ-F-016, DTRB-REQ-F-017, DTRB-REQ-F-018, DTRB-REQ-F-019, DTRB-REQ-F-020, DTRB-REQ-F-021, DTRB-REQ-F-022, DTRB-REQ-F-023, DTRB-REQ-F-024_
  - _After: DTRB-C04-T1, DTRB-C04-T2, DTRB-C04-T3, DTRB-C04-T4_

## OTEI-C02 Browse and search the transaction list (draft)

**Order of replacement:** 140 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] OTEI-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-005, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-008, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022, OTEI-REQ-F-023, OTEI-REQ-F-024_
- [ ] OTEI-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022_
  - _Rules: OTEI-BR-009, OTEI-BR-010, OTEI-BR-011, OTEI-BR-019, OTEI-BR-020, OTEI-BR-021, OTEI-BR-022_
  - _After: OTEI-C02-T1_
- [ ] OTEI-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-012, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-024_
  - _Rules: OTEI-BR-012, OTEI-BR-017, OTEI-BR-018, OTEI-BR-024_
  - _After: OTEI-C02-T1_
- [ ] OTEI-C02-T4 [api] Build the services behind the screens
  - OTEI-BR-008: The list keeps each user's browsing state (current page number and the first and last transaction IDs shown) between requests, in the client or in a session, so that every Next or Previous carries on from the page the user sees.
  - OTEI-BR-023: Paging is keyset paging on the transaction ID: keep the first and last IDs of the page shown, query IDs greater than the last ID for Next and less than the first ID for Previous (descending, then reversed), and read one extra row to tell whether another page exists. Do not page by row offset.
  - _Requirements: OTEI-REQ-F-008, OTEI-REQ-F-023_
  - _Rules: OTEI-BR-008, OTEI-BR-023_
  - _After: OTEI-C02-T1, OTEI-C02-T2, OTEI-C02-T3_
- [ ] OTEI-C02-T5 [ui-modernization] Build the screen Transactions (S-TRANSACTION-LIST)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-LIST.
  - page "Transactions"
  - search "Start from transaction ID": Digits only: 'Tran ID must be Numeric ...'; the field keeps focus.
  - button "Go"
  - table "Transactions": Previous is disabled on the first page ('You are already at the top of the page...'); Next is disabled on the last ('You are already at the bottom of the page...').
  - link "Back to main navigation"
  - message "Page message": Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...' with focus on the transaction ID.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-005_
  - _Rules: OTEI-BR-004, OTEI-BR-005, OTEI-BR-006, OTEI-BR-007, OTEI-BR-009, OTEI-BR-010, OTEI-BR-011, OTEI-BR-012, OTEI-BR-013, OTEI-BR-014, OTEI-BR-015, OTEI-BR-016_
  - _After: OTEI-C02-T2, OTEI-C02-T3, OTEI-C02-T4_
- [ ] OTEI-C02-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 26 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C02.json: 30 cases, 7 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-005, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-008, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022, OTEI-REQ-F-023, OTEI-REQ-F-024_
  - _Criteria: OTEI-C02-AC-01, OTEI-C02-AC-02, OTEI-C02-AC-03, OTEI-C02-AC-04, OTEI-C02-AC-05, OTEI-C02-AC-06, OTEI-C02-AC-07, OTEI-C02-AC-08, OTEI-C02-AC-09, OTEI-C02-AC-10, OTEI-C02-AC-11, OTEI-C02-AC-12, OTEI-C02-AC-13, OTEI-C02-AC-14, OTEI-C02-AC-15, OTEI-C02-AC-16, OTEI-C02-AC-17, OTEI-C02-AC-18, OTEI-C02-AC-19, OTEI-C02-AC-20, OTEI-C02-AC-21, OTEI-C02-AC-22, OTEI-C02-AC-23, OTEI-C02-AC-24, OTEI-C02-AC-25, OTEI-C02-AC-26_
  - _Golden cases: OTEI-C02-GD-01, OTEI-C02-GD-02, OTEI-C02-GD-03, OTEI-C02-GD-04, OTEI-C02-GD-05, OTEI-C02-GD-06, OTEI-C02-GD-07, OTEI-C02-GD-08, OTEI-C02-GD-09, OTEI-C02-GD-10, OTEI-C02-GD-11, OTEI-C02-GD-12, OTEI-C02-GD-13, OTEI-C02-GD-14, OTEI-C02-GD-15, OTEI-C02-GD-16, OTEI-C02-GD-17, OTEI-C02-GD-18, OTEI-C02-GD-19, OTEI-C02-GD-20, OTEI-C02-GD-21, OTEI-C02-GD-22, OTEI-C02-GD-23, OTEI-C02-GD-24, OTEI-C02-GD-25, OTEI-C02-GD-26, OTEI-C02-GD-27, OTEI-C02-GD-28, OTEI-C02-GD-29, OTEI-C02-GD-30_
  - _After: OTEI-C02-T1, OTEI-C02-T2, OTEI-C02-T3, OTEI-C02-T4, OTEI-C02-T5_
- [ ] OTEI-C02-T7 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-004, OTEI-REQ-F-005, OTEI-REQ-F-006, OTEI-REQ-F-007, OTEI-REQ-F-008, OTEI-REQ-F-009, OTEI-REQ-F-010, OTEI-REQ-F-011, OTEI-REQ-F-012, OTEI-REQ-F-013, OTEI-REQ-F-014, OTEI-REQ-F-015, OTEI-REQ-F-016, OTEI-REQ-F-017, OTEI-REQ-F-018, OTEI-REQ-F-019, OTEI-REQ-F-020, OTEI-REQ-F-021, OTEI-REQ-F-022, OTEI-REQ-F-023, OTEI-REQ-F-024_
  - _After: OTEI-C02-T1, OTEI-C02-T2, OTEI-C02-T3, OTEI-C02-T4, OTEI-C02-T5_

## OTEI-C04 View transaction details (draft)

**Order of replacement:** 141 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.

- [ ] OTEI-C04-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
- [ ] OTEI-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-036_
  - _Rules: OTEI-BR-032, OTEI-BR-033, OTEI-BR-036_
  - _After: OTEI-C04-T1_
- [ ] OTEI-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: OTEI-REQ-F-037, OTEI-REQ-F-034, OTEI-REQ-F-035_
  - _Rules: OTEI-BR-034, OTEI-BR-035, OTEI-BR-037_
  - _After: OTEI-C04-T1_
- [ ] OTEI-C04-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037_
  - _Rules: OTEI-BR-032, OTEI-BR-033, OTEI-BR-034, OTEI-BR-035, OTEI-BR-036, OTEI-BR-037_
  - _After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3_
- [ ] OTEI-C04-T5 [ui-modernization] Build the screen Transaction details (S-TRANSACTION-VIEW)
  - To the prototype: ui-reference/index.html#/S-TRANSACTION-VIEW.
  - page "Transaction details"
  - search "Transaction ID": Required: 'Tran ID can NOT be empty...'. Unknown: 'Transaction ID NOT found...'; the field keeps focus.
  - button "Look up"
  - button "Clear"
  - display "Transaction ID"
  - display "Amount"
  - link "Back to transactions"
  - message "Page message": Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...'.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
  - _Rules: OTEI-BR-030, OTEI-BR-031, OTEI-BR-032, OTEI-BR-034, OTEI-BR-035, OTEI-BR-036, OTEI-BR-037, OTEI-BR-038, OTEI-BR-039, OTEI-BR-040, OTEI-BR-041_
  - _After: OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4_
- [ ] OTEI-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C04.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
  - _Criteria: OTEI-C04-AC-01, OTEI-C04-AC-02, OTEI-C04-AC-03, OTEI-C04-AC-04, OTEI-C04-AC-05, OTEI-C04-AC-06, OTEI-C04-AC-07, OTEI-C04-AC-08, OTEI-C04-AC-09, OTEI-C04-AC-10, OTEI-C04-AC-11, OTEI-C04-AC-12_
  - _Golden cases: OTEI-C04-GD-01, OTEI-C04-GD-02, OTEI-C04-GD-03, OTEI-C04-GD-04, OTEI-C04-GD-05, OTEI-C04-GD-06, OTEI-C04-GD-07, OTEI-C04-GD-08, OTEI-C04-GD-09, OTEI-C04-GD-10, OTEI-C04-GD-11, OTEI-C04-GD-12, OTEI-C04-GD-13_
  - _After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4, OTEI-C04-T5_
- [ ] OTEI-C04-T7 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-030, OTEI-REQ-F-031, OTEI-REQ-F-032, OTEI-REQ-F-033, OTEI-REQ-F-034, OTEI-REQ-F-035, OTEI-REQ-F-036, OTEI-REQ-F-037, OTEI-REQ-F-038, OTEI-REQ-F-039, OTEI-REQ-F-040, OTEI-REQ-F-041_
  - _After: OTEI-C04-T1, OTEI-C04-T2, OTEI-C04-T3, OTEI-C04-T4, OTEI-C04-T5_

## UP-C02 List the card master (draft)

**Order of replacement:** 142 of 152, money, security and audit. Money, security or audit, so last: it touches card data, personal data, reporting only; high risk. Follows Navigate the Account View screen: they share CVACT02Y.

- [ ] UP-C02-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-005, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-N-001, UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-010_
- [ ] UP-C02-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: UP-REQ-N-001_
  - _Rules: UP-BR-008_
  - _After: UP-C02-T1_
- [ ] UP-C02-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-F-010_
  - _Rules: UP-BR-006, UP-BR-007, UP-BR-009, UP-BR-010, UP-BR-011_
  - _After: UP-C02-T1_
- [ ] UP-C02-T4 [api] Build the scheduled job
  - UP-BR-005: An on-demand or scheduled read-only report over the card store, run without parameters; it must not lock cards against online use, and its output (which includes CVVs) goes to a restricted report destination.
  - _Requirements: UP-REQ-F-005_
  - _Rules: UP-BR-005_
  - _After: UP-C02-T1, UP-C02-T2, UP-C02-T3_
- [ ] UP-C02-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C02.json: 9 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-005, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-N-001, UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-010_
  - _Criteria: UP-C02-AC-01, UP-C02-AC-02, UP-C02-AC-03, UP-C02-AC-04, UP-C02-AC-05, UP-C02-AC-06, UP-C02-AC-07, UP-C02-AC-08, UP-C02-AC-09, UP-C02-AC-10, UP-C02-AC-11_
  - _Golden cases: UP-C02-GD-01, UP-C02-GD-02, UP-C02-GD-03, UP-C02-GD-04, UP-C02-GD-05, UP-C02-GD-06, UP-C02-GD-07, UP-C02-GD-08, UP-C02-GD-09_
  - _After: UP-C02-T1, UP-C02-T2, UP-C02-T3, UP-C02-T4_
- [ ] UP-C02-T6 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-005, UP-REQ-F-006, UP-REQ-F-007, UP-REQ-N-001, UP-REQ-F-008, UP-REQ-F-009, UP-REQ-F-010_
  - _After: UP-C02-T1, UP-C02-T2, UP-C02-T3, UP-C02-T4_

## CAPAM-C03 Purge expired pending authorizations (draft)

**Order of replacement:** 143 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

- [ ] CAPAM-C03-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
  - _Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-019, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-025, CAPAM-REQ-F-026, CAPAM-REQ-F-027, CAPAM-REQ-F-028_
- [ ] CAPAM-C03-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-028_
  - _Rules: CAPAM-BR-018, CAPAM-BR-019, CAPAM-BR-021, CAPAM-BR-022, CAPAM-BR-023, CAPAM-BR-024, CAPAM-BR-025, CAPAM-BR-029_
  - _After: CAPAM-C03-T1_
- [ ] CAPAM-C03-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-019, CAPAM-REQ-F-025, CAPAM-REQ-F-026_
  - _Rules: CAPAM-BR-020, CAPAM-BR-026, CAPAM-BR-027_
  - _After: CAPAM-C03-T1_
- [ ] CAPAM-C03-T4 [api] Build the scheduled job
  - CAPAM-BR-017: A batch pass over all account summaries in key order, checking each summary's details, deleting the expired ones and then deciding on the summary. It commits per summary at checkpoint intervals so it can restart from the last committed account, and it stops on the first error.
  - CAPAM-BR-028: A scheduled job in the batch scheduler running the purge with job parameters '00,00001,00001,Y': expiry days, checkpoint frequency, checkpoint-message frequency, debug flag.
  - _Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-027_
  - _Rules: CAPAM-BR-017, CAPAM-BR-028_
  - _After: CAPAM-C03-T1, CAPAM-C03-T2, CAPAM-C03-T3_
- [ ] CAPAM-C03-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 19 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C03.json: 17 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-019, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-025, CAPAM-REQ-F-026, CAPAM-REQ-F-027, CAPAM-REQ-F-028_
  - _Criteria: CAPAM-C03-AC-01, CAPAM-C03-AC-02, CAPAM-C03-AC-03, CAPAM-C03-AC-04, CAPAM-C03-AC-05, CAPAM-C03-AC-06, CAPAM-C03-AC-07, CAPAM-C03-AC-08, CAPAM-C03-AC-09, CAPAM-C03-AC-10, CAPAM-C03-AC-11, CAPAM-C03-AC-12, CAPAM-C03-AC-13, CAPAM-C03-AC-14, CAPAM-C03-AC-15, CAPAM-C03-AC-16, CAPAM-C03-AC-17, CAPAM-C03-AC-18, CAPAM-C03-AC-19_
  - _Golden cases: CAPAM-C03-GD-01, CAPAM-C03-GD-02, CAPAM-C03-GD-03, CAPAM-C03-GD-04, CAPAM-C03-GD-05, CAPAM-C03-GD-06, CAPAM-C03-GD-07, CAPAM-C03-GD-08, CAPAM-C03-GD-09, CAPAM-C03-GD-10, CAPAM-C03-GD-11, CAPAM-C03-GD-12, CAPAM-C03-GD-13, CAPAM-C03-GD-14, CAPAM-C03-GD-15, CAPAM-C03-GD-16, CAPAM-C03-GD-17_
  - _After: CAPAM-C03-T1, CAPAM-C03-T2, CAPAM-C03-T3, CAPAM-C03-T4_
- [ ] CAPAM-C03-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-016, CAPAM-REQ-F-017, CAPAM-REQ-F-018, CAPAM-REQ-F-019, CAPAM-REQ-F-020, CAPAM-REQ-F-021, CAPAM-REQ-F-022, CAPAM-REQ-F-023, CAPAM-REQ-F-024, CAPAM-REQ-F-025, CAPAM-REQ-F-026, CAPAM-REQ-F-027, CAPAM-REQ-F-028_
  - _After: CAPAM-C03-T1, CAPAM-C03-T2, CAPAM-C03-T3, CAPAM-C03-T4_

## CAPAM-C17 Extract pending authorizations to summary and detail files (draft)

**Order of replacement:** 144 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

- [ ] CAPAM-C17-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PADFLPCB, PASFLPCB, PAUTBPCB.
  - _Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
- [ ] CAPAM-C17-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CAPAM-BR-164, CAPAM-BR-165.
  - _Requirements: CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
  - _Rules: CAPAM-BR-158, CAPAM-BR-159, CAPAM-BR-164, CAPAM-BR-165_
  - _After: CAPAM-C17-T1_
- [ ] CAPAM-C17-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151_
  - _Rules: CAPAM-BR-160, CAPAM-BR-161, CAPAM-BR-162, CAPAM-BR-163_
  - _After: CAPAM-C17-T1_
- [ ] CAPAM-C17-T4 [api] Build the scheduled job
  - CAPAM-BR-157: A scheduled extract job that reads all pending authorization summaries in key order and, for each, its authorizations in stored order, streaming them to two output files. A single ordered query or cursor over the store replaces the database walk until end of data.
  - _Requirements: CAPAM-REQ-F-145_
  - _Rules: CAPAM-BR-157_
  - _After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3_
- [ ] CAPAM-C17-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 12 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C17.json: 9 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
  - _Criteria: CAPAM-C17-AC-01, CAPAM-C17-AC-02, CAPAM-C17-AC-03, CAPAM-C17-AC-04, CAPAM-C17-AC-05, CAPAM-C17-AC-06, CAPAM-C17-AC-07, CAPAM-C17-AC-08, CAPAM-C17-AC-09, CAPAM-C17-AC-10, CAPAM-C17-AC-11, CAPAM-C17-AC-12_
  - _Golden cases: CAPAM-C17-GD-01, CAPAM-C17-GD-02, CAPAM-C17-GD-03, CAPAM-C17-GD-04, CAPAM-C17-GD-05, CAPAM-C17-GD-06, CAPAM-C17-GD-07, CAPAM-C17-GD-08, CAPAM-C17-GD-09_
  - _After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3, CAPAM-C17-T4_
- [ ] CAPAM-C17-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-145, CAPAM-REQ-F-146, CAPAM-REQ-F-147, CAPAM-REQ-F-148, CAPAM-REQ-F-149, CAPAM-REQ-F-150, CAPAM-REQ-F-151, CAPAM-REQ-F-152, CAPAM-REQ-N-007_
  - _After: CAPAM-C17-T1, CAPAM-C17-T2, CAPAM-C17-T3, CAPAM-C17-T4_

## CAPAM-C18 Load the pending authorization database (draft)

**Order of replacement:** 145 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

- [ ] CAPAM-C18-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-156, CAPAM-REQ-F-157, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-161, CAPAM-REQ-F-162, CAPAM-REQ-F-163, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
- [ ] CAPAM-C18-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CAPAM-REQ-F-162_
  - _Rules: CAPAM-BR-175_
  - _After: CAPAM-C18-T1_
- [ ] CAPAM-C18-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-156, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
  - _Rules: CAPAM-BR-169, CAPAM-BR-171, CAPAM-BR-172, CAPAM-BR-173, CAPAM-BR-177, CAPAM-BR-178, CAPAM-BR-179, CAPAM-BR-180_
  - _After: CAPAM-C18-T1_
- [ ] CAPAM-C18-T4 [api] Build the scheduled job
  - CAPAM-BR-166: A batch load job that writes into the live pending authorization store while the online application keeps running. It uses the same data access as the online screens, so its inserts do not conflict with online updates.
  - CAPAM-BR-167: The job takes two inputs: the summary extract and the authorization detail extract that the unload job produces, in that order. Their locations are job parameters.
  - CAPAM-BR-168: Two ordered phases: load all summaries to the end of the summary extract, then load the authorizations. Authorizations depend on their summary already existing, for example through a foreign key from authorization to account summary.
  - CAPAM-BR-170: Insert each summary keyed by account ID. A duplicate-key result is not an error: keep the existing row unchanged (insert-if-absent, not upsert).
  - CAPAM-BR-174: Before inserting an authorization, do a keyed lookup of the account summary by the authorization's account ID. Skip the authorization if the account ID is not numeric or the summary is not found.
  - CAPAM-BR-176: Insert the authorization as a child of the found summary, keyed by account ID plus authorization key. A duplicate key keeps the existing row unchanged (insert-if-absent).
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-157, CAPAM-REQ-F-161, CAPAM-REQ-F-163_
  - _Rules: CAPAM-BR-166, CAPAM-BR-167, CAPAM-BR-168, CAPAM-BR-170, CAPAM-BR-174, CAPAM-BR-176_
  - _After: CAPAM-C18-T1, CAPAM-C18-T2, CAPAM-C18-T3_
- [ ] CAPAM-C18-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 17 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C18.json: 15 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-156, CAPAM-REQ-F-157, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-161, CAPAM-REQ-F-162, CAPAM-REQ-F-163, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
  - _Criteria: CAPAM-C18-AC-01, CAPAM-C18-AC-02, CAPAM-C18-AC-03, CAPAM-C18-AC-04, CAPAM-C18-AC-05, CAPAM-C18-AC-06, CAPAM-C18-AC-07, CAPAM-C18-AC-08, CAPAM-C18-AC-09, CAPAM-C18-AC-10, CAPAM-C18-AC-11, CAPAM-C18-AC-12, CAPAM-C18-AC-13, CAPAM-C18-AC-14, CAPAM-C18-AC-15, CAPAM-C18-AC-16, CAPAM-C18-AC-17_
  - _Golden cases: CAPAM-C18-GD-01, CAPAM-C18-GD-02, CAPAM-C18-GD-03, CAPAM-C18-GD-04, CAPAM-C18-GD-05, CAPAM-C18-GD-06, CAPAM-C18-GD-07, CAPAM-C18-GD-08, CAPAM-C18-GD-09, CAPAM-C18-GD-10, CAPAM-C18-GD-11, CAPAM-C18-GD-12, CAPAM-C18-GD-13, CAPAM-C18-GD-14, CAPAM-C18-GD-15_
  - _After: CAPAM-C18-T1, CAPAM-C18-T2, CAPAM-C18-T3, CAPAM-C18-T4_
- [ ] CAPAM-C18-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-153, CAPAM-REQ-F-154, CAPAM-REQ-F-155, CAPAM-REQ-F-156, CAPAM-REQ-F-157, CAPAM-REQ-F-158, CAPAM-REQ-F-159, CAPAM-REQ-F-160, CAPAM-REQ-F-161, CAPAM-REQ-F-162, CAPAM-REQ-F-163, CAPAM-REQ-F-164, CAPAM-REQ-F-165, CAPAM-REQ-F-166, CAPAM-REQ-F-167_
  - _After: CAPAM-C18-T1, CAPAM-C18-T2, CAPAM-C18-T3, CAPAM-C18-T4_

## ADER-C04 Print sorted transaction category balance report (draft)

**Order of replacement:** 146 of 152, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk.

- [ ] ADER-C04-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: ADER-REQ-F-017, ADER-REQ-F-018_
  - _Rules: ADER-BR-017, ADER-BR-018_
- [ ] ADER-C04-T2 [api] Build the scheduled job
  - ADER-BR-016: A scheduled job that first takes a full, versioned snapshot of the category balances (a new backup generation each run, with earlier ones kept) and builds the report from that snapshot, replacing the previous report.
  - _Requirements: ADER-REQ-F-016_
  - _Rules: ADER-BR-016_
  - _After: ADER-C04-T1_
- [ ] ADER-C04-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ADER-C04.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: ADER-REQ-F-016, ADER-REQ-F-017, ADER-REQ-F-018_
  - _Criteria: ADER-C04-AC-01, ADER-C04-AC-02, ADER-C04-AC-03, ADER-C04-AC-04_
  - _Golden cases: ADER-C04-GD-01_
  - _After: ADER-C04-T1, ADER-C04-T2_
- [ ] ADER-C04-T4 [compliance] Review the handling of money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: ADER-REQ-F-016, ADER-REQ-F-017, ADER-REQ-F-018_
  - _After: ADER-C04-T1, ADER-C04-T2_

## USPM-C12 Load the initial user security files (draft)

**Order of replacement:** 147 of 152, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

- [ ] USPM-C12-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: USPM-BR-109, USPM-BR-110.
  - _Requirements: USPM-REQ-N-007, USPM-REQ-F-091, USPM-REQ-F-092, USPM-REQ-F-093, USPM-REQ-F-094_
  - _Rules: USPM-BR-103, USPM-BR-106, USPM-BR-107, USPM-BR-108, USPM-BR-109, USPM-BR-110_
- [ ] USPM-C12-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: USPM-REQ-F-089_
  - _Rules: USPM-BR-104_
- [ ] USPM-C12-T3 [api] Build the scheduled job
  - USPM-BR-102: Keep the ten seed users as versioned seed data (a migration or seed script) for the user store, not as a fixed-length staging file.
  - USPM-BR-105: Model the user store as a table keyed by the 8-character User ID. The seed job truncates or recreates it before loading, run on demand per environment.
  - USPM-BR-108: Make the seed job idempotent and transactional: remove anything left by an earlier run, then load in one transaction that commits on success and rolls back on failure.
  - _Requirements: USPM-REQ-F-088, USPM-REQ-F-090_
  - _Rules: USPM-BR-102, USPM-BR-105_
  - _After: USPM-C12-T1, USPM-C12-T2_
- [ ] USPM-C12-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C12.json: 8 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-088, USPM-REQ-N-007, USPM-REQ-F-089, USPM-REQ-F-090, USPM-REQ-F-091, USPM-REQ-F-092, USPM-REQ-F-093, USPM-REQ-F-094_
  - _Criteria: USPM-C12-AC-01, USPM-C12-AC-02, USPM-C12-AC-03, USPM-C12-AC-04, USPM-C12-AC-05, USPM-C12-AC-06, USPM-C12-AC-07, USPM-C12-AC-08, USPM-C12-AC-09, USPM-C12-AC-10, USPM-C12-AC-11_
  - _Golden cases: USPM-C12-GD-01, USPM-C12-GD-02, USPM-C12-GD-03, USPM-C12-GD-04, USPM-C12-GD-05, USPM-C12-GD-06, USPM-C12-GD-07, USPM-C12-GD-08_
  - _After: USPM-C12-T1, USPM-C12-T2, USPM-C12-T3_
- [ ] USPM-C12-T5 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-088, USPM-REQ-N-007, USPM-REQ-F-089, USPM-REQ-F-090, USPM-REQ-F-091, USPM-REQ-F-092, USPM-REQ-F-093, USPM-REQ-F-094_
  - _After: USPM-C12-T1, USPM-C12-T2, USPM-C12-T3_

## SOAA-C05 Batch file transfer and job submission (draft)

**Order of replacement:** 148 of 152, money, security and audit. Money, security or audit, so last: it touches security; high risk.

- [ ] SOAA-C05-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-N-002, SOAA-REQ-F-057_
  - _Rules: SOAA-BR-058, SOAA-BR-059_
- [ ] SOAA-C05-T2 [api] Build the scheduled job
  - SOAA-BR-057: A scheduled outbound file-transfer step: connect to the configured server (172.31.21.124) as carddemousr using credentials from a secret store, transfer in text mode and change to /ftpfolder. The server address, user and folder come from configuration. Listing the remote folder is diagnostic only.
  - SOAA-BR-060: Start the follow-on job INTRDRJ2 by having the scheduler trigger it as a dependent job after this one, instead of copying job text to a reader.
  - _Requirements: SOAA-REQ-F-056, SOAA-REQ-F-058_
  - _Rules: SOAA-BR-057, SOAA-BR-060_
  - _After: SOAA-C05-T1_
- [ ] SOAA-C05-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C05.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-056, SOAA-REQ-F-057, SOAA-REQ-N-002, SOAA-REQ-F-058_
  - _Criteria: SOAA-C05-AC-01, SOAA-C05-AC-02, SOAA-C05-AC-03, SOAA-C05-AC-04_
  - _Golden cases: SOAA-C05-GD-01_
  - _After: SOAA-C05-T1, SOAA-C05-T2_
- [ ] SOAA-C05-T4 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-056, SOAA-REQ-F-057, SOAA-REQ-N-002, SOAA-REQ-F-058_
  - _After: SOAA-C05-T1, SOAA-C05-T2_

## SOAA-C07 Secure online transaction CT02 under the CARD profile (draft)

**Order of replacement:** 149 of 152, money, security and audit. Money, security or audit, so last: it touches audit, security; high risk.

- [ ] SOAA-C07-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _Rules: SOAA-BR-063_
- [ ] SOAA-C07-T2 [api] Build the scheduled job
  - Build the scheduled job: RACFCMDS in the legacy source.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _Rules: SOAA-BR-063_
  - _After: SOAA-C07-T1_
- [ ] SOAA-C07-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SOAA-C07.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _Criteria: SOAA-C07-AC-01_
  - _Golden cases: SOAA-C07-GD-01_
  - _After: SOAA-C07-T1, SOAA-C07-T2_
- [ ] SOAA-C07-T4 [compliance] Review the handling of audit, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SOAA-REQ-F-061, SOAA-REQ-F-062_
  - _After: SOAA-C07-T1, SOAA-C07-T2_

## CAPAM-C16 Back up the pending authorization database (draft)

**Order of replacement:** 150 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk.

- [ ] CAPAM-C16-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CAPAM-REQ-F-144_
  - _Rules: CAPAM-BR-156_
- [ ] CAPAM-C16-T2 [api] Build the scheduled job
  - CAPAM-BR-154: A scheduled backup job that replaces the previous backup of the pending authorization store. It should write the new backup under a new name and swap it in only when the run succeeds, so that a good backup is always there.
  - CAPAM-BR-155: A full backup of the whole pending authorization store (summaries and their authorizations) taken while online work continues, for example a consistent database snapshot or export, using the store's own backup tooling.
  - _Requirements: CAPAM-REQ-F-142, CAPAM-REQ-F-143_
  - _Rules: CAPAM-BR-154, CAPAM-BR-155_
  - _After: CAPAM-C16-T1_
- [ ] CAPAM-C16-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C16.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CAPAM-REQ-F-142, CAPAM-REQ-F-143, CAPAM-REQ-F-144_
  - _Criteria: CAPAM-C16-AC-01, CAPAM-C16-AC-02, CAPAM-C16-AC-03, CAPAM-C16-AC-04_
  - _Golden cases: CAPAM-C16-GD-01, CAPAM-C16-GD-02_
  - _After: CAPAM-C16-T1, CAPAM-C16-T2_
- [ ] CAPAM-C16-T4 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CAPAM-REQ-F-142, CAPAM-REQ-F-143, CAPAM-REQ-F-144_
  - _After: CAPAM-C16-T1, CAPAM-C16-T2_

## DTPIP-C09 Reload disclosure group and category balance masters (draft)

**Order of replacement:** 151 of 152, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk.

- [ ] DTPIP-C09-T1 [api] Within DTPIP-C06 Calculate monthly interest per category balance: build the scheduled job
  - Build this inside DTPIP-C06 Calculate monthly interest per category balance, not as a step of its own: this capability only moves or prepares data for it.
  - DTPIP-BR-055: Clear the disclosure group rates (an already-empty store is not an error) and keep them keyed by group, transaction type and category.
  - DTPIP-BR-056: Bulk-load all disclosure group rates from the source extract in one transaction, with no other writer during the load.
  - DTPIP-BR-057: Clear the category balances (an already-empty store is not an error) and keep them keyed by account, transaction type and category.
  - DTPIP-BR-058: Bulk-load all category balances from the source extract in one transaction, with no other writer during the load.
  - _Requirements: DTPIP-REQ-F-050, DTPIP-REQ-F-051, DTPIP-REQ-F-052, DTPIP-REQ-F-053_
  - _Rules: DTPIP-BR-055, DTPIP-BR-056, DTPIP-BR-057, DTPIP-BR-058_
- [ ] DTPIP-C09-T2 [test-generation] Within DTPIP-C06 Calculate monthly interest per category balance: write a test for every acceptance criterion
  - Build this inside DTPIP-C06 Calculate monthly interest per category balance, not as a step of its own: this capability only moves or prepares data for it.
  - 6 acceptance criteria, each a test named by its ID.
  - _Requirements: DTPIP-REQ-F-050, DTPIP-REQ-F-051, DTPIP-REQ-F-052, DTPIP-REQ-F-053_
  - _Criteria: DTPIP-C09-AC-01, DTPIP-C09-AC-02, DTPIP-C09-AC-03, DTPIP-C09-AC-04, DTPIP-C09-AC-05, DTPIP-C09-AC-06_
  - _After: DTPIP-C09-T1_
- [ ] DTPIP-C09-T3 [compliance] Within DTPIP-C06 Calculate monthly interest per category balance: review the handling of money
  - Build this inside DTPIP-C06 Calculate monthly interest per category balance, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTPIP-REQ-F-050, DTPIP-REQ-F-051, DTPIP-REQ-F-052, DTPIP-REQ-F-053_
  - _After: DTPIP-C09-T1_

## DTRB-C01 Back up the transaction master (draft)

**Order of replacement:** 152 of 152, money, security and audit. Money, security or audit, so last: it touches audit, card data; high risk.

- [ ] DTRB-C01-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: DTRB-REQ-F-002, DTRB-REQ-F-003_
  - _Rules: DTRB-BR-002, DTRB-BR-003_
- [ ] DTRB-C01-T2 [api] Build the scheduled job
  - DTRB-BR-001: A scheduled backup job reads every transaction as a consistent snapshot without locking out other readers or writers. It writes the snapshot to a new, numbered backup version and leaves earlier versions in place. A plain bulk export or database snapshot is enough; the new application does not need to copy the old copy-command setup.
  - DTRB-BR-002: Each backup version holds every transaction field for field, with nothing filtered or changed, and its record count matches the source. Publish it atomically: write to a staging location, then promote it to the current version on success or delete it on failure. Downstream jobs must only ever see complete backups.
  - _Requirements: DTRB-REQ-F-001, DTRB-REQ-N-001_
  - _Rules: DTRB-BR-001, DTRB-BR-002_
  - _After: DTRB-C01-T1_
- [ ] DTRB-C01-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 5 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/DTRB-C01.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: DTRB-REQ-F-001, DTRB-REQ-N-001, DTRB-REQ-F-002, DTRB-REQ-F-003_
  - _Criteria: DTRB-C01-AC-01, DTRB-C01-AC-02, DTRB-C01-AC-03, DTRB-C01-AC-04, DTRB-C01-AC-05_
  - _Golden cases: DTRB-C01-GD-01, DTRB-C01-GD-02_
  - _After: DTRB-C01-T1, DTRB-C01-T2_
- [ ] DTRB-C01-T4 [compliance] Review the handling of audit, card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: DTRB-REQ-F-001, DTRB-REQ-N-001, DTRB-REQ-F-002, DTRB-REQ-F-003_
  - _After: DTRB-C01-T1, DTRB-C01-T2_
