# Tasks: Navigate and select from the pending authorization list (CAPAM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 32 of 152, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT01Y, CVACT03Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C12-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104.
  - Stored records (file records, tables or entities): CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CVACT02Y.
- [ ] CAPAM-C12-T2 [business-rules] Implement the business rules. Requirements: CAPAM-REQ-F-102, CAPAM-REQ-F-104. Rules: CAPAM-BR-110, CAPAM-BR-112, CAPAM-BR-113. After: CAPAM-C12-T1.
  - Keep each business rule exactly as specified.
- [ ] CAPAM-C12-T3 [api] Build the services behind the screens. Requirements: CAPAM-REQ-F-102, CAPAM-REQ-F-104. Rules: CAPAM-BR-110, CAPAM-BR-112, CAPAM-BR-113. After: CAPAM-C12-T1, CAPAM-C12-T2.
  - Expose the rules as the service the screens call.
- [ ] CAPAM-C12-T4 [ui-modernization] Build the screen Pending authorizations (S-PENDING-AUTHS). Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104. Rules: CAPAM-BR-106, CAPAM-BR-107, CAPAM-BR-108, CAPAM-BR-109, CAPAM-BR-110, CAPAM-BR-111, CAPAM-BR-112, CAPAM-BR-113. After: CAPAM-C12-T2, CAPAM-C12-T3.
  - To the prototype: ui-reference/index.html#/S-PENDING-AUTHS.
  - form "Find an account"
  - button "View details": No selection letter is typed; the action exists only on rows that hold an authorization (legacy 'Invalid selection. Valid value is S').
  - link "Back to main navigation"
  - message "Page message": Only the shortcuts shown act; any other key changes nothing and the page says 'Invalid key pressed. Please see below...' with focus on Account ID.
- [ ] CAPAM-C12-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104. Criteria: CAPAM-C12-AC-01, CAPAM-C12-AC-02, CAPAM-C12-AC-03, CAPAM-C12-AC-04, CAPAM-C12-AC-05, CAPAM-C12-AC-06, CAPAM-C12-AC-07, CAPAM-C12-AC-08, CAPAM-C12-AC-09. Golden cases: CAPAM-C12-GD-01, CAPAM-C12-GD-02, CAPAM-C12-GD-03, CAPAM-C12-GD-04, CAPAM-C12-GD-05, CAPAM-C12-GD-06, CAPAM-C12-GD-07, CAPAM-C12-GD-08, CAPAM-C12-GD-09, CAPAM-C12-GD-10, CAPAM-C12-GD-11, CAPAM-C12-GD-12. After: CAPAM-C12-T1, CAPAM-C12-T2, CAPAM-C12-T3, CAPAM-C12-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C12.json: 12 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C12-T6 [compliance] Review the handling of card data. Requirements: CAPAM-REQ-F-099, CAPAM-REQ-F-100, CAPAM-REQ-F-101, CAPAM-REQ-F-102, CAPAM-REQ-F-103, CAPAM-REQ-F-104. After: CAPAM-C12-T1, CAPAM-C12-T2, CAPAM-C12-T3, CAPAM-C12-T4.
  - Check storage, logs, screens and audit against the rules.
