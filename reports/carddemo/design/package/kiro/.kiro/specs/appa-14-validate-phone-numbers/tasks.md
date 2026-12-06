# Implementation plan: Validate phone numbers (APPA-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 28 of 152, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-UPDATE.

- [ ] 1. APPA-C14-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVCRD01Y.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
- [ ] 2. APPA-C14-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Rules: APPA-BR-103, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111, APPA-BR-112, APPA-BR-113_
  - _After: APPA-C14-T1_
- [ ] 3. APPA-C14-T3 [api] Build the services behind the screens
  - Expose the rules as the service the screens call.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Rules: APPA-BR-103, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111, APPA-BR-112, APPA-BR-113_
  - _After: APPA-C14-T1, APPA-C14-T2_
- [ ] 4. APPA-C14-T4 [ui-modernization] Build the screen Update account (S-ACCOUNT-UPDATE)
  - To the prototype: ui-reference/index.html#/S-ACCOUNT-UPDATE.
  - text "Phone 1 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 1: Area code must be supplied.', 'Phone Number 1: Area code must be A 3 digit number.', 'Phone Number 1: Area code cannot be zero', 'Phone Number 1: Not valid North America general purpose area code', 'Phone Number 1: Prefix code must be supplied.', 'Phone Number 1: Prefix code must be A 3 digit number.', 'Phone Number 1: Prefix code cannot be zero', 'Phone Number 1: Line number code must be supplied.', 'Phone Number 1: Line number code must be A 4 digit number.', 'Phone Number 1: Line number code cannot be zero'
  - text "Phone 2 (optional)": Optional (all blank is accepted); otherwise 'Phone Number 2: Area code must be supplied.', 'Phone Number 2: Area code must be A 3 digit number.', 'Phone Number 2: Area code cannot be zero', 'Phone Number 2: Not valid North America general purpose area code', 'Phone Number 2: Prefix code must be supplied.', 'Phone Number 2: Prefix code must be A 3 digit number.', 'Phone Number 2: Prefix code cannot be zero', 'Phone Number 2: Line number code must be supplied.', 'Phone Number 2: Line number code must be A 4 digit number.', 'Phone Number 2: Line number code cannot be zero'
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Rules: APPA-BR-103, APPA-BR-104, APPA-BR-105, APPA-BR-106, APPA-BR-107, APPA-BR-108, APPA-BR-109, APPA-BR-110, APPA-BR-111, APPA-BR-112, APPA-BR-113_
  - _After: APPA-C14-T2, APPA-C14-T3_
- [ ] 5. APPA-C14-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/APPA-C14.json: 13 cases, 13 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _Criteria: APPA-C14-AC-01, APPA-C14-AC-02, APPA-C14-AC-03, APPA-C14-AC-04, APPA-C14-AC-05, APPA-C14-AC-06, APPA-C14-AC-07, APPA-C14-AC-08, APPA-C14-AC-09, APPA-C14-AC-10, APPA-C14-AC-11_
  - _Golden cases: APPA-C14-GD-01, APPA-C14-GD-02, APPA-C14-GD-03, APPA-C14-GD-04, APPA-C14-GD-05, APPA-C14-GD-06, APPA-C14-GD-07, APPA-C14-GD-08, APPA-C14-GD-09, APPA-C14-GD-10, APPA-C14-GD-11, APPA-C14-GD-12, APPA-C14-GD-13_
  - _After: APPA-C14-T1, APPA-C14-T2, APPA-C14-T3, APPA-C14-T4_
- [ ] 6. APPA-C14-T6 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: APPA-REQ-F-075, APPA-REQ-F-076, APPA-REQ-F-077, APPA-REQ-F-078, APPA-REQ-F-079, APPA-REQ-F-080, APPA-REQ-F-081, APPA-REQ-F-082, APPA-REQ-F-083, APPA-REQ-F-084, APPA-REQ-F-085_
  - _After: APPA-C14-T1, APPA-C14-T2, APPA-C14-T3, APPA-C14-T4_
