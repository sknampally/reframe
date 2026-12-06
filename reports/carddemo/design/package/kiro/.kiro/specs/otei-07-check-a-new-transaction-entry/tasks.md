# Implementation plan: Check a new transaction entry (OTEI-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 120 of 152, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. OTEI-C07-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVACT03Y, CVTRA05Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
- [ ] 2. OTEI-C07-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _Rules: OTEI-BR-061, OTEI-BR-062, OTEI-BR-063, OTEI-BR-064, OTEI-BR-065, OTEI-BR-066, OTEI-BR-067, OTEI-BR-068, OTEI-BR-069, OTEI-BR-070, OTEI-BR-071, OTEI-BR-072, OTEI-BR-073, OTEI-BR-074, OTEI-BR-075, OTEI-BR-076, OTEI-BR-077, OTEI-BR-078, OTEI-BR-079, OTEI-BR-080, OTEI-BR-081, OTEI-BR-082_
  - _After: OTEI-C07-T1_
- [ ] 3. OTEI-C07-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _Rules: OTEI-BR-061, OTEI-BR-062, OTEI-BR-063, OTEI-BR-064, OTEI-BR-065, OTEI-BR-066, OTEI-BR-067, OTEI-BR-068, OTEI-BR-069, OTEI-BR-070, OTEI-BR-071, OTEI-BR-072, OTEI-BR-073, OTEI-BR-074, OTEI-BR-075, OTEI-BR-076, OTEI-BR-077, OTEI-BR-078, OTEI-BR-079, OTEI-BR-080, OTEI-BR-081, OTEI-BR-082_
  - _After: OTEI-C07-T1, OTEI-C07-T2_
- [ ] 4. OTEI-C07-T4 [ui-modernization] Build the screen Add transaction (S-TRANSACTION-ADD)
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
- [ ] 5. OTEI-C07-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 23 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/OTEI-C07.json: 35 cases, 34 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _Criteria: OTEI-C07-AC-01, OTEI-C07-AC-02, OTEI-C07-AC-03, OTEI-C07-AC-04, OTEI-C07-AC-05, OTEI-C07-AC-06, OTEI-C07-AC-07, OTEI-C07-AC-08, OTEI-C07-AC-09, OTEI-C07-AC-10, OTEI-C07-AC-11, OTEI-C07-AC-12, OTEI-C07-AC-13, OTEI-C07-AC-14, OTEI-C07-AC-15, OTEI-C07-AC-16, OTEI-C07-AC-17, OTEI-C07-AC-18, OTEI-C07-AC-19, OTEI-C07-AC-20, OTEI-C07-AC-21, OTEI-C07-AC-22, OTEI-C07-AC-23_
  - _Golden cases: OTEI-C07-GD-01, OTEI-C07-GD-02, OTEI-C07-GD-03, OTEI-C07-GD-04, OTEI-C07-GD-05, OTEI-C07-GD-06, OTEI-C07-GD-07, OTEI-C07-GD-08, OTEI-C07-GD-09, OTEI-C07-GD-10, OTEI-C07-GD-11, OTEI-C07-GD-12, OTEI-C07-GD-13, OTEI-C07-GD-14, OTEI-C07-GD-15, OTEI-C07-GD-16, OTEI-C07-GD-17, OTEI-C07-GD-18, OTEI-C07-GD-19, OTEI-C07-GD-20, OTEI-C07-GD-21, OTEI-C07-GD-22, OTEI-C07-GD-23, OTEI-C07-GD-24, OTEI-C07-GD-25, OTEI-C07-GD-26, OTEI-C07-GD-27, OTEI-C07-GD-28, OTEI-C07-GD-29, OTEI-C07-GD-30, OTEI-C07-GD-31, OTEI-C07-GD-32, OTEI-C07-GD-33, OTEI-C07-GD-34, OTEI-C07-GD-35_
  - _After: OTEI-C07-T1, OTEI-C07-T2, OTEI-C07-T3, OTEI-C07-T4_
- [ ] 6. OTEI-C07-T6 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: OTEI-REQ-F-061, OTEI-REQ-F-062, OTEI-REQ-F-063, OTEI-REQ-F-064, OTEI-REQ-F-065, OTEI-REQ-F-066, OTEI-REQ-F-067, OTEI-REQ-F-068, OTEI-REQ-F-069, OTEI-REQ-F-070, OTEI-REQ-F-071, OTEI-REQ-F-072, OTEI-REQ-F-073, OTEI-REQ-F-074, OTEI-REQ-F-075, OTEI-REQ-F-076, OTEI-REQ-F-077, OTEI-REQ-F-078, OTEI-REQ-F-079, OTEI-REQ-F-080, OTEI-REQ-F-081, OTEI-REQ-F-082_
  - _After: OTEI-C07-T1, OTEI-C07-T2, OTEI-C07-T3, OTEI-C07-T4_
