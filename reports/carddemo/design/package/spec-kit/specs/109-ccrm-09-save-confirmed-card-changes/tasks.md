# Tasks: Save confirmed card changes (CCRM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 41 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CCRM-C09-T1 [data] Model the data the capability reads and writes. Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107.
  - Stored records (file records, tables or entities): CSMSG02Y, CVACT02Y (see data-contracts.md).
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
- [ ] CCRM-C09-T2 [business-rules] Implement the business rules. Requirements: CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103. Rules: CCRM-BR-114, CCRM-BR-115, CCRM-BR-116. After: CCRM-C09-T1.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: CCRM-BR-116.
- [ ] CCRM-C09-T3 [business-rules] Implement error handling and messages. Requirements: CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-100, CCRM-REQ-F-107. Rules: CCRM-BR-113, CCRM-BR-117, CCRM-BR-118, CCRM-BR-119, CCRM-BR-120. After: CCRM-C09-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CCRM-C09-T4 [api] Build the services behind the screens. Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107. Rules: CCRM-BR-113, CCRM-BR-114, CCRM-BR-115, CCRM-BR-116, CCRM-BR-117, CCRM-BR-118, CCRM-BR-119, CCRM-BR-120. After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3.
  - Expose the rules as the service the screens call.
- [ ] CCRM-C09-T5 [ui-modernization] Build the screen Edit card (S-CARD-EDIT). Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-104. Rules: CCRM-BR-113, CCRM-BR-114, CCRM-BR-117. After: CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4.
  - To the prototype: ui-reference/index.html#/S-CARD-EDIT.
  - button "Save changes"
  - dialog "Confirm card changes"
  - message "Save result"
- [ ] CCRM-C09-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107. Criteria: CCRM-C09-AC-01, CCRM-C09-AC-02, CCRM-C09-AC-03, CCRM-C09-AC-04, CCRM-C09-AC-05, CCRM-C09-AC-06, CCRM-C09-AC-07, CCRM-C09-AC-08, CCRM-C09-AC-09, CCRM-C09-AC-10, CCRM-C09-AC-11. Golden cases: CCRM-C09-GD-01, CCRM-C09-GD-02, CCRM-C09-GD-03, CCRM-C09-GD-04, CCRM-C09-GD-05, CCRM-C09-GD-06, CCRM-C09-GD-07, CCRM-C09-GD-08, CCRM-C09-GD-09, CCRM-C09-GD-10, CCRM-C09-GD-11, CCRM-C09-GD-12, CCRM-C09-GD-13. After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4, CCRM-C09-T5.
  - 11 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CCRM-C09.json: 13 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CCRM-C09-T7 [compliance] Review the handling of card data, personal data. Requirements: CCRM-REQ-F-100, CCRM-REQ-F-101, CCRM-REQ-F-102, CCRM-REQ-F-103, CCRM-REQ-F-104, CCRM-REQ-F-105, CCRM-REQ-F-106, CCRM-REQ-F-107. After: CCRM-C09-T1, CCRM-C09-T2, CCRM-C09-T3, CCRM-C09-T4, CCRM-C09-T5.
  - Check storage, logs, screens and audit against the rules.
