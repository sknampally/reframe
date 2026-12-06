# Implementation plan: Change card details (CCRM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 40 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C08-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
- [ ] 2. CCRM-C08-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097_
  - _Rules: CCRM-BR-107, CCRM-BR-108, CCRM-BR-109, CCRM-BR-110_
  - _After: CCRM-C08-T1_
- [ ] 3. CCRM-C08-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-093, CCRM-REQ-F-098_
  - _Rules: CCRM-BR-098, CCRM-BR-099, CCRM-BR-100, CCRM-BR-106, CCRM-BR-111_
  - _After: CCRM-C08-T1_
- [ ] 4. CCRM-C08-T4 [api] Build the services behind the screens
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
- [ ] 5. CCRM-C08-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Find card"
  - form "Card details"
  - text "Name on card": Required: 'Card name not provided'. Letters and spaces only: 'Card name can only contain alphabets and spaces'.
  - radio "Card active": Choose Yes or No ('Card Active Status must be Y or N').
  - message "Errors to fix": 'No change detected with respect to values fetched.' when nothing changed; the first failing field's message is shown first.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098_
  - _Rules: CCRM-BR-097, CCRM-BR-108, CCRM-BR-109, CCRM-BR-110, CCRM-BR-111_
  - _After: CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4_
- [ ] 6. CCRM-C08-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 25 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C08.json: 24 cases, 12 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _Criteria: CCRM-C08-AC-01, CCRM-C08-AC-02, CCRM-C08-AC-03, CCRM-C08-AC-04, CCRM-C08-AC-05, CCRM-C08-AC-06, CCRM-C08-AC-07, CCRM-C08-AC-08, CCRM-C08-AC-09, CCRM-C08-AC-10, CCRM-C08-AC-11, CCRM-C08-AC-12, CCRM-C08-AC-13, CCRM-C08-AC-14, CCRM-C08-AC-15, CCRM-C08-AC-16, CCRM-C08-AC-17, CCRM-C08-AC-18, CCRM-C08-AC-19, CCRM-C08-AC-20, CCRM-C08-AC-21, CCRM-C08-AC-22, CCRM-C08-AC-23, CCRM-C08-AC-24, CCRM-C08-AC-25_
  - _Golden cases: CCRM-C08-GD-01, CCRM-C08-GD-02, CCRM-C08-GD-03, CCRM-C08-GD-04, CCRM-C08-GD-05, CCRM-C08-GD-06, CCRM-C08-GD-07, CCRM-C08-GD-08, CCRM-C08-GD-09, CCRM-C08-GD-10, CCRM-C08-GD-11, CCRM-C08-GD-12, CCRM-C08-GD-13, CCRM-C08-GD-14, CCRM-C08-GD-15, CCRM-C08-GD-16, CCRM-C08-GD-17, CCRM-C08-GD-18, CCRM-C08-GD-19, CCRM-C08-GD-20, CCRM-C08-GD-21, CCRM-C08-GD-22, CCRM-C08-GD-23, CCRM-C08-GD-24_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_
- [ ] 7. CCRM-C08-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-089, CCRM-REQ-F-090, CCRM-REQ-F-091, CCRM-REQ-F-092, CCRM-REQ-F-093, CCRM-REQ-F-094, CCRM-REQ-F-095, CCRM-REQ-F-096, CCRM-REQ-F-097, CCRM-REQ-F-098, CCRM-REQ-F-099_
  - _After: CCRM-C08-T1, CCRM-C08-T2, CCRM-C08-T3, CCRM-C08-T4, CCRM-C08-T5_
