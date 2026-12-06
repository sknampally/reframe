# Requirements: View authorization details and mark fraud (CAPAM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk medium

## Introduction

Customer service operators open one pending authorization from the list of an account's pending authorizations, see whether it was approved or declined and its fraud status, and mark it as fraud or remove the mark. It must never show the wrong approved/declined result or the wrong fraud status, and a fraud change must apply only to the authorization the operator selected.

**User story:** As a customer service operator, I want to view a selected authorization's details and mark or unmark it as fraud, so that suspected fraudulent authorizations are flagged.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C13-N-01**: The system shall show each authorization as approved ('A', in green) when its response code is '00' and as declined ('D', in red) for any other response code. (restates CAPAM-REQ-F-105)
- **CAPAM-C13-N-02**: The system shall show an authorization's fraud status with its fraud report date when it is confirmed fraud ('F') or fraud removed ('R'), and '-' when it has no fraud status. (restates CAPAM-REQ-F-106)
- **CAPAM-C13-N-03**: The system shall let the operator switch the selected authorization's fraud status, so that confirmed fraud ('F') becomes removed ('R') and anything else becomes confirmed fraud ('F'), and then show the authorization again. (restates CAPAM-REQ-F-107)
- **CAPAM-C13-N-04**: The system shall let the operator go back from the authorization details to the pending authorizations list, and shall show that list when the details are opened without a selected authorization. (restates CAPAM-REQ-F-108)
- **CAPAM-C13-N-05**: The system shall let the operator refresh the selected authorization so that the screen shows its current stored details. (restates CAPAM-REQ-F-109)
- **CAPAM-C13-N-06**: The system shall answer an action it does not support on the authorization details by showing the selected authorization again with the message 'Invalid key pressed. Please see below...'. (restates CAPAM-REQ-F-110)

## Requirements

### Requirement 1: CAPAM-REQ-F-105 (formatting)

**Business need (CAPAM-C13-N-01):** The system shall show each authorization as approved ('A', in green) when its response code is '00' and as declined ('D', in red) for any other response code.

**As built today:** When an authorization is displayed, the system shall show 'A' in green for response code '00', and 'D' in red for any other response code.

#### Acceptance criteria

1. When an authorization is displayed, the system shall show 'A' in green for response code '00', and 'D' in red for any other response code. (rules CAPAM-BR-114)
2. GIVEN PA-AUTH-RESP-CODE: '00' WHEN the Authorization Detail Display processes these inputs THEN The response field shows 'A' in green (CAPAM-C13-AC-01; CAPAM-BR-114)
3. GIVEN PA-AUTH-RESP-CODE: '05' WHEN the Authorization Detail Display processes these inputs THEN The response field shows 'D' in red (CAPAM-C13-AC-02; CAPAM-BR-114)

### Requirement 2: CAPAM-REQ-F-106 (formatting)

**Business need (CAPAM-C13-N-02):** The system shall show an authorization's fraud status with its fraud report date when it is confirmed fraud ('F') or fraud removed ('R'), and '-' when it has no fraud status.

**As built today:** When an authorization is displayed, the system shall show the fraud indicator with the fraud report date when the indicator is 'F' or 'R', and otherwise show '-'.

#### Acceptance criteria

1. When an authorization is displayed, the system shall show the fraud indicator with the fraud report date when the indicator is 'F' or 'R', and otherwise show '-'. (rules CAPAM-BR-115)
2. GIVEN PA-AUTH-FRAUD: space (never flagged) WHEN the Authorization Detail Display processes these inputs THEN The fraud field shows '-' (CAPAM-C13-AC-03; CAPAM-BR-115)

### Requirement 3: CAPAM-REQ-F-107 (legacy interaction)

**Business need (CAPAM-C13-N-03):** The system shall let the operator switch the selected authorization's fraud status, so that confirmed fraud ('F') becomes removed ('R') and anything else becomes confirmed fraud ('F'), and then show the authorization again.

**As built today:** When the user presses PF5 on the authorization detail screen, the system shall switch the selected authorization's fraud status (a confirmed fraud 'F' becomes removed 'R'; anything else becomes confirmed 'F') and redisplay the authorization.

#### Acceptance criteria

1. When the user presses PF5 on the authorization detail screen, the system shall switch the selected authorization's fraud status (a confirmed fraud 'F' becomes removed 'R'; anything else becomes confirmed 'F') and redisplay the authorization. (rules CAPAM-BR-116)
2. GIVEN The Authorization details screen shows a selected authorization whose fraud status is 'F' WHEN The operator chooses the Mark/Unmark fraud action THEN The authorization's fraud status becomes 'R' and the same authorization is shown again with status 'R' (CAPAM-C13-AC-04; CAPAM-BR-116)
3. GIVEN The Authorization details screen shows a selected authorization whose fraud status is blank or 'R' WHEN The operator chooses the Mark/Unmark fraud action THEN The authorization's fraud status becomes 'F' and the same authorization is shown again with status 'F' (CAPAM-C13-AC-05; CAPAM-BR-116)

### Requirement 4: CAPAM-REQ-F-108 (legacy interaction)

**Business need (CAPAM-C13-N-04):** The system shall let the operator go back from the authorization details to the pending authorizations list, and shall show that list when the details are opened without a selected authorization.

**As built today:** When the user presses PF3 on the authorization detail screen, or the program starts with no data passed to it, the system shall return to the pending authorization summary.

#### Acceptance criteria

1. When the user presses PF3 on the authorization detail screen, or the program starts with no data passed to it, the system shall return to the pending authorization summary. (rules CAPAM-BR-117)
2. GIVEN The Authorization details screen shows a selected authorization WHEN The operator chooses Back THEN The Pending authorizations screen is shown (CAPAM-C13-AC-06; CAPAM-BR-117)
3. GIVEN No account or authorization has been selected WHEN The Authorization details screen is opened directly THEN The Pending authorizations screen is shown instead (CAPAM-C13-AC-07; CAPAM-BR-117)

### Requirement 5: CAPAM-REQ-F-109 (legacy interaction)

**Business need (CAPAM-C13-N-05):** The system shall let the operator refresh the selected authorization so that the screen shows its current stored details.

**As built today:** When the user presses Enter on the authorization detail screen, the system shall re-read and redisplay the selected authorization.

#### Acceptance criteria

1. When the user presses Enter on the authorization detail screen, the system shall re-read and redisplay the selected authorization. (rules CAPAM-BR-118)
2. GIVEN The Authorization details screen shows a selected authorization, and its stored details have changed since they were shown WHEN The operator chooses Refresh THEN The selected authorization is read again and the screen shows its current stored details (CAPAM-C13-AC-08; CAPAM-BR-118)

### Requirement 6: CAPAM-REQ-F-110 (legacy interaction)

**Business need (CAPAM-C13-N-06):** The system shall answer an action it does not support on the authorization details by showing the selected authorization again with the message 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses a key other than Enter, PF3, PF5 or PF8 on the authorization detail screen, then the system shall reload the selected authorization and redisplay it with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the user presses a key other than Enter, PF3, PF5 or PF8 on the authorization detail screen, then the system shall reload the selected authorization and redisplay it with the message 'Invalid key pressed. Please see below...'. (rules CAPAM-BR-119, CAPAM-BR-120)
2. GIVEN The Authorization details screen shows a selected authorization WHEN A request arrives for an action other than Refresh, Back, Mark/Unmark fraud or Next THEN The selected authorization is loaded again and shown with the message 'Invalid key pressed. Please see below...' (CAPAM-C13-AC-09; CAPAM-BR-119, CAPAM-BR-120)
