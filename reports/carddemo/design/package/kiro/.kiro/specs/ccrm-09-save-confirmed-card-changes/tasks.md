# Implementation plan: Save confirmed card changes (CCRM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 41 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

- [ ] 1. CCRM-C09-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
- [ ] 2. CCRM-C09-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CCRM-BR-116.
  - _Requirements: CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103_
  - _Rules: CCRM-BR-114, CCRM-BR-115, CCRM-BR-116_
  - _After: CCRM-C09-T1_
- [ ] 3. CCRM-C09-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-100, CCRM-REQ-F-107_
  - _Rules: CCRM-BR-113, CCRM-BR-117, CCRM-BR-118, CCRM-BR-119, CCRM-BR-120_
  - _After: CCRM-C09-T1_
- [ ] 4. CCRM-C09-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
  - _Rules: CCRM-BR-113, CCRM-BR-114, CCRM-BR-115, CCRM-BR-116, CCRM-BR-117, CCRM-BR-118, CCRM-BR-119, CCRM-BR-120_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3_
- [ ] 5. CCRM-C09-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT)
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - dialog "Confirm card changes"
  - message "Save result"
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-104_
  - _Rules: CCRM-BR-113, CCRM-BR-114, CCRM-BR-117_
  - _After: CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4_
- [ ] 6. CCRM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C09.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
  - _Criteria: CCRM-C09-AC-01, CCRM-C09-AC-02, CCRM-C09-AC-03, CCRM-C09-AC-04, CCRM-C09-AC-05, CCRM-C09-AC-06, CCRM-C09-AC-07, CCRM-C09-AC-08, CCRM-C09-AC-09, CCRM-C09-AC-10, CCRM-C09-AC-11_
  - _Golden cases: CCRM-C09-GD-01, CCRM-C09-GD-02, CCRM-C09-GD-03, CCRM-C09-GD-04, CCRM-C09-GD-05, CCRM-C09-GD-06, CCRM-C09-GD-07, CCRM-C09-GD-08, CCRM-C09-GD-09, CCRM-C09-GD-10, CCRM-C09-GD-11, CCRM-C09-GD-12, CCRM-C09-GD-13_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4, CCRM-C09-T5_
- [ ] 7. CCRM-C09-T7 [compliance] Review the handling of card data, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107_
  - _After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4, CCRM-C09-T5_
