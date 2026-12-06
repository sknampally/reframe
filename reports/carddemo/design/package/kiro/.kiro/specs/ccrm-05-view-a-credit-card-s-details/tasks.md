# Implementation plan: View a credit card's details (CCRM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 37 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C05-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
- [ ] 2. CCRM-C05-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-056, CCRM-REQ-F-057_
  - _Rules: CCRM-BR-046, CCRM-BR-047, CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059_
  - _After: CCRM-C05-T1_
- [ ] 3. CCRM-C05-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-058, CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054_
  - _Rules: CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044, CCRM-BR-054, CCRM-BR-055, CCRM-BR-060_
  - _After: CCRM-C05-T1_
- [ ] 4. CCRM-C05-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
  - _Rules: CCRM-BR-041, CCRM-BR-042, CCRM-BR-043, CCRM-BR-044, CCRM-BR-046, CCRM-BR-047, CCRM-BR-048, CCRM-BR-049, CCRM-BR-050, CCRM-BR-051, CCRM-BR-052, CCRM-BR-053, CCRM-BR-054, CCRM-BR-055, CCRM-BR-056, CCRM-BR-057, CCRM-BR-058, CCRM-BR-059, CCRM-BR-060_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3_
- [ ] 5. CCRM-C05-T5 [ui-modernization] Build the screen Card details (S-CARD-VIEW)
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
- [ ] 6. CCRM-C05-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 30 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C05.json: 35 cases, 26 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
  - _Criteria: CCRM-C05-AC-01, CCRM-C05-AC-02, CCRM-C05-AC-03, CCRM-C05-AC-04, CCRM-C05-AC-05, CCRM-C05-AC-06, CCRM-C05-AC-07, CCRM-C05-AC-08, CCRM-C05-AC-09, CCRM-C05-AC-10, CCRM-C05-AC-11, CCRM-C05-AC-12, CCRM-C05-AC-13, CCRM-C05-AC-14, CCRM-C05-AC-15, CCRM-C05-AC-16, CCRM-C05-AC-17, CCRM-C05-AC-18, CCRM-C05-AC-19, CCRM-C05-AC-20, CCRM-C05-AC-21, CCRM-C05-AC-22, CCRM-C05-AC-23, CCRM-C05-AC-24, CCRM-C05-AC-25, CCRM-C05-AC-26, CCRM-C05-AC-27, CCRM-C05-AC-28, CCRM-C05-AC-29, CCRM-C05-AC-30_
  - _Golden cases: CCRM-C05-GD-01, CCRM-C05-GD-02, CCRM-C05-GD-03, CCRM-C05-GD-04, CCRM-C05-GD-05, CCRM-C05-GD-06, CCRM-C05-GD-07, CCRM-C05-GD-08, CCRM-C05-GD-09, CCRM-C05-GD-10, CCRM-C05-GD-11, CCRM-C05-GD-12, CCRM-C05-GD-13, CCRM-C05-GD-14, CCRM-C05-GD-15, CCRM-C05-GD-16, CCRM-C05-GD-17, CCRM-C05-GD-18, CCRM-C05-GD-19, CCRM-C05-GD-20, CCRM-C05-GD-21, CCRM-C05-GD-22, CCRM-C05-GD-23, CCRM-C05-GD-24, CCRM-C05-GD-25, CCRM-C05-GD-26, CCRM-C05-GD-27, CCRM-C05-GD-28, CCRM-C05-GD-29, CCRM-C05-GD-30, CCRM-C05-GD-31, CCRM-C05-GD-32, CCRM-C05-GD-33, CCRM-C05-GD-34, CCRM-C05-GD-35_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5_
- [ ] 7. CCRM-C05-T7 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-038, CCRM-REQ-F-039, CCRM-REQ-F-040, CCRM-REQ-F-041, CCRM-REQ-F-042, CCRM-REQ-F-043, CCRM-REQ-F-044, CCRM-REQ-F-045, CCRM-REQ-F-046, CCRM-REQ-F-047, CCRM-REQ-F-048, CCRM-REQ-F-049, CCRM-REQ-F-050, CCRM-REQ-F-051, CCRM-REQ-F-052, CCRM-REQ-F-053, CCRM-REQ-F-054, CCRM-REQ-F-055, CCRM-REQ-F-056, CCRM-REQ-F-057, CCRM-REQ-F-058_
  - _After: CCRM-C05-T1, CCRM-C05-T2, CCRM-C05-T3, CCRM-C05-T4, CCRM-C05-T5_
