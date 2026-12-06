# Tasks: View authorization details and mark fraud (CAPAM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 33 of 152, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Find the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CAPAM-C13-T1 [data] Model the data the capability reads and writes. Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110.
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
- [ ] CAPAM-C13-T2 [business-rules] Implement error handling and messages. Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106. Rules: CAPAM-BR-114, CAPAM-BR-115. After: CAPAM-C13-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CAPAM-C13-T3 [api] Build the services behind the screens. Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106. Rules: CAPAM-BR-114, CAPAM-BR-115. After: CAPAM-C13-T1, CAPAM-C13-T2.
  - Expose the rules as the service the screens call.
- [ ] CAPAM-C13-T4 [ui-modernization] Build the screen Authorization details (S-AUTH-DETAIL). Requirements: CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110. Rules: CAPAM-BR-115, CAPAM-BR-116, CAPAM-BR-117, CAPAM-BR-118, CAPAM-BR-119, CAPAM-BR-120. After: CAPAM-C13-T2, CAPAM-C13-T3.
  - To the prototype: ui-reference/index.html#/S-AUTH-DETAIL.
  - display "Response"
  - display "Fraud status"
  - button "Mark as fraud / Remove fraud mark"
  - button "Refresh"
  - link "Back to pending authorizations"
  - message "Page message": Only the shortcuts shown act; any other key reloads the selected authorization and says 'Invalid key pressed. Please see below...'.
- [ ] CAPAM-C13-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110. Criteria: CAPAM-C13-AC-01, CAPAM-C13-AC-02, CAPAM-C13-AC-03, CAPAM-C13-AC-04, CAPAM-C13-AC-05, CAPAM-C13-AC-06, CAPAM-C13-AC-07, CAPAM-C13-AC-08, CAPAM-C13-AC-09. Golden cases: CAPAM-C13-GD-01, CAPAM-C13-GD-02, CAPAM-C13-GD-03, CAPAM-C13-GD-04, CAPAM-C13-GD-05, CAPAM-C13-GD-06, CAPAM-C13-GD-07, CAPAM-C13-GD-08. After: CAPAM-C13-T1, CAPAM-C13-T2, CAPAM-C13-T3, CAPAM-C13-T4.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CAPAM-C13.json: 8 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CAPAM-C13-T6 [compliance] Review the handling of card data. Requirements: CAPAM-REQ-F-105, CAPAM-REQ-F-106, CAPAM-REQ-F-107, CAPAM-REQ-F-108, CAPAM-REQ-F-109, CAPAM-REQ-F-110. After: CAPAM-C13-T1, CAPAM-C13-T2, CAPAM-C13-T3, CAPAM-C13-T4.
  - Check storage, logs, screens and audit against the rules.
