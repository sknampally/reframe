# Implementation plan: Confirm and save account and customer changes (APPA-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 85 of 152, money, security and audit. Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Extract account master into account extract file: they share CVACT01Y.

- [ ] 1. APPA-C19-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
- [ ] 2. APPA-C19-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-113_
  - _Rules: APPA-BR-139, APPA-BR-140, APPA-BR-141, APPA-BR-145, APPA-BR-146_
  - _After: APPA-C19-T1_
- [ ] 3. APPA-C19-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Rules: APPA-BR-142, APPA-BR-143, APPA-BR-144, APPA-BR-147, APPA-BR-148_
  - _After: APPA-C19-T1_
- [ ] 4. APPA-C19-T4 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Rules: APPA-BR-139, APPA-BR-140, APPA-BR-141, APPA-BR-142, APPA-BR-143, APPA-BR-144, APPA-BR-145, APPA-BR-146, APPA-BR-147, APPA-BR-148_
  - _After: APPA-C19-T1, APPA-C19-T2, APPA-C19-T3_
- [ ] 5. APPA-C19-T5 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - dialog "Save these changes?"
  - button "Save changes": Changed meanwhile: 'Record changed by some one else. Please review' and the form reloads the current values
  - message "Save result"
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Rules: APPA-BR-138, APPA-BR-139, APPA-BR-140, APPA-BR-141, APPA-BR-142, APPA-BR-143, APPA-BR-144, APPA-BR-145, APPA-BR-146, APPA-BR-147, APPA-BR-148_
  - _After: APPA-C19-T2, APPA-C19-T3, APPA-C19-T4_
- [ ] 6. APPA-C19-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C19.json: 16 cases, 9 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _Criteria: APPA-C19-AC-01, APPA-C19-AC-02, APPA-C19-AC-03, APPA-C19-AC-04, APPA-C19-AC-05, APPA-C19-AC-06, APPA-C19-AC-07, APPA-C19-AC-08, APPA-C19-AC-09, APPA-C19-AC-10_
  - _Golden cases: APPA-C19-GD-01, APPA-C19-GD-02, APPA-C19-GD-03, APPA-C19-GD-04, APPA-C19-GD-05, APPA-C19-GD-06, APPA-C19-GD-07, APPA-C19-GD-08, APPA-C19-GD-09, APPA-C19-GD-10, APPA-C19-GD-11, APPA-C19-GD-12, APPA-C19-GD-13, APPA-C19-GD-14, APPA-C19-GD-15, APPA-C19-GD-16_
  - _After: APPA-C19-T1, APPA-C19-T2, APPA-C19-T3, APPA-C19-T4, APPA-C19-T5_
- [ ] 7. APPA-C19-T7 [compliance] Review the handling of money, personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-108, APPA-REQ-F-109, APPA-REQ-F-110, APPA-REQ-F-111, APPA-REQ-F-112, APPA-REQ-F-113, APPA-REQ-F-114, APPA-REQ-F-115_
  - _After: APPA-C19-T1, APPA-C19-T2, APPA-C19-T3, APPA-C19-T4, APPA-C19-T5_
