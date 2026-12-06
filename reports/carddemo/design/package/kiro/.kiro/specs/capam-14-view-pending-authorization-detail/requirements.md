# Requirements: View pending authorization detail (CAPAM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Authorization operators see the full details of one pending card authorization for an account: card, date and time, amount, expiry, approved or declined, decline reason and fraud status. They can also move on to the account's next authorization. It must never show one account's authorization under another account, and must never show a wrong decision or reason.

**User story:** As an authorization operator, I want to see the full details of a selected pending authorization for an account and step to the next one, so that I can review how each card authorization was decided.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C14-N-01**: The system shall show the selected pending authorization's details for the account chosen in the session, and shall show the details blank with an error when the account ID is not numeric or no authorization is selected. (restates CAPAM-REQ-F-111, CAPAM-REQ-F-112)
- **CAPAM-C14-N-02**: The system shall answer an action it does not support on the authorization details by loading the selected authorization again and showing the invalid-key message. (restates CAPAM-REQ-F-113)
- **CAPAM-C14-N-03**: The system shall show an authorization only when it is found under the account's pending authorization summary. (restates CAPAM-REQ-F-114, CAPAM-REQ-F-115)
- **CAPAM-C14-N-04**: The system shall treat an account with no pending authorization summary, or a selected authorization that is no longer there, as having no more authorizations, without showing an error message. (restates CAPAM-REQ-F-116, CAPAM-REQ-F-117)
- **CAPAM-C14-N-05**: The system shall show the card number, the authorization date as MM/DD/YY, the time as HH:MM:SS, the card expiry as MM/YY, and the approved amount with two decimals, no leading zeros and a leading '-' when it is negative. (restates CAPAM-REQ-F-118, CAPAM-REQ-F-119, CAPAM-REQ-F-120)
- **CAPAM-C14-N-06**: The system shall show the decision as 'A' in green for response code '00' and 'D' in red otherwise. (restates CAPAM-REQ-F-121)
- **CAPAM-C14-N-07**: The system shall show the response reason as code-description from the reason table ('0000' APPROVED, '3100' INVALID CARD, '4100' INSUFFICNT FUND, '4200' CARD NOT ACTIVE, '4300' ACCOUNT CLOSED, '4400' EXCED DAILY LMT, '5100' CARD FRAUD, '5200' MERCHANT FRAUD, '5300' LOST CARD, '9000' UNKNOWN), and as '9999-ERROR' for any code not in the table. (restates CAPAM-REQ-F-122, CAPAM-REQ-F-123)
- **CAPAM-C14-N-08**: The system shall show the fraud status with its report date when the authorization is confirmed fraud ('F') or fraud removed ('R'), and '-' otherwise. (restates CAPAM-REQ-F-124)
- **CAPAM-C14-N-09**: The system shall let the operator step to the account's next pending authorization, and shall keep the current one on screen with 'Already at the last Authorization...' when there is no next one. (restates CAPAM-REQ-F-125, CAPAM-REQ-F-126)

## Requirements

### Requirement 1: CAPAM-REQ-F-111 (legacy interaction)

**Business need (CAPAM-C14-N-01):** The system shall show the selected pending authorization's details for the account chosen in the session, and shall show the details blank with an error when the account ID is not numeric or no authorization is selected.

**As built today:** When the Authorization Detail screen is first entered, or the operator presses Enter or an unsupported key, and the session's account ID is numeric and an authorization is selected, the system shall read that account's pending authorization summary and the selected authorization detail and display them.

#### Acceptance criteria

None: it is only about the old screen's handling of unsupported keys, which the modern screen replaces, so it has no acceptance criterion.

### Requirement 2: CAPAM-REQ-F-112 (business rule)

**Business need (CAPAM-C14-N-01):** The system shall show the selected pending authorization's details for the account chosen in the session, and shall show the details blank with an error when the account ID is not numeric or no authorization is selected.

**As built today:** If the session's account ID is not numeric or no authorization is selected, then the system shall flag an error and show the Authorization Detail screen with every authorization detail field blank.

#### Acceptance criteria

1. If the session's account ID is not numeric or no authorization is selected, then the system shall flag an error and show the Authorization Detail screen with every authorization detail field blank. (rules CAPAM-BR-122)
2. GIVEN Account ID: 00000012345; Selected authorization: spaces WHEN the Authorization Detail screen processes these inputs THEN No authorization is read and the detail fields are blank. (CAPAM-C14-AC-01; CAPAM-BR-122)

### Requirement 3: CAPAM-REQ-F-113 (legacy interaction)

**Business need (CAPAM-C14-N-02):** The system shall answer an action it does not support on the authorization details by loading the selected authorization again and showing the invalid-key message.

**As built today:** When the operator presses a key other than Enter, PF3, PF5 or PF8, the system shall reload the selected authorization and show the invalid-key message.

#### Acceptance criteria

1. When the operator presses a key other than Enter, PF3, PF5 or PF8, the system shall reload the selected authorization and show the invalid-key message. (rules CAPAM-BR-123)
2. GIVEN The Authorization details screen shows a selected authorization for a numeric account ID WHEN A request arrives for an action other than Refresh, Back, Mark/Unmark fraud or Next THEN The selected authorization is loaded again and shown with the invalid-key message (CAPAM-C14-AC-14; CAPAM-BR-123)

### Requirement 4: CAPAM-REQ-F-114 (design note)

**Business need (CAPAM-C14-N-03):** The system shall show an authorization only when it is found under the account's pending authorization summary.

**As built today:** When the detail view shows, refreshes, moves to the next, or switches the fraud status of an authorization, the system shall open the pending-authorization database session (PSBPAUTB) and first read the account's authorization summary by account number, treating authorizations as available when it is found (status ' ' or 'FW').

#### Acceptance criteria

1. When the detail view shows, refreshes, moves to the next, or switches the fraud status of an authorization, the system shall open the pending-authorization database session (PSBPAUTB) and first read the account's authorization summary by account number, treating authorizations as available when it is found (status ' ' or 'FW'). (rules CAPAM-BR-124, CAPAM-BR-125)
2. GIVEN Key pressed: Enter; Account summary: found WHEN the authorization detail view processes these inputs THEN The selected authorization is read under the account. (CAPAM-C14-AC-02; CAPAM-BR-124)
3. GIVEN Account: 00000012345; Summary read status: ' ' WHEN the authorization detail view processes these inputs THEN The account summary is read and authorizations are treated as available. (CAPAM-C14-AC-03; CAPAM-BR-125)

### Requirement 5: CAPAM-REQ-F-115 (design note)

**Business need (CAPAM-C14-N-03):** The system shall show an authorization only when it is found under the account's pending authorization summary.

**As built today:** When the account's authorization summary was found, the system shall read the selected authorization under that account by its authorization key and, when the read succeeds (status ' ' or 'FW'), treat the authorization as available.

#### Acceptance criteria

1. When the account's authorization summary was found, the system shall read the selected authorization under that account by its authorization key and, when the read succeeds (status ' ' or 'FW'), treat the authorization as available. (rules CAPAM-BR-126, CAPAM-BR-124)
2. GIVEN Key pressed: Enter; Account summary: found WHEN the authorization detail view processes these inputs THEN The selected authorization is read under the account. (CAPAM-C14-AC-02; CAPAM-BR-124)
3. GIVEN Account summary: found; Selected key: K1; Detail read status: ' ' WHEN the authorization detail view processes these inputs THEN Authorization K1 is loaded and shown. (CAPAM-C14-AC-04; CAPAM-BR-126)

### Requirement 6: CAPAM-REQ-F-116 (business rule)

**Business need (CAPAM-C14-N-04):** The system shall treat an account with no pending authorization summary, or a selected authorization that is no longer there, as having no more authorizations, without showing an error message.

**As built today:** If the account's authorization summary is not found (status 'GE') or the database is at end (status 'GB'), then the system shall treat the account as having no authorizations, mark authorizations as exhausted and not read the selected authorization, without showing an error message.

#### Acceptance criteria

1. If the account's authorization summary is not found (status 'GE') or the database is at end (status 'GB'), then the system shall treat the account as having no authorizations, mark authorizations as exhausted and not read the selected authorization, without showing an error message. (rules CAPAM-BR-127, CAPAM-BR-128)
2. GIVEN Account summary read status: GE WHEN the authorization detail view processes these inputs THEN No authorization detail is read and authorizations are treated as exhausted. (CAPAM-C14-AC-05; CAPAM-BR-127)
3. GIVEN Account ID: 00000000099; Authorization summary read status: 'GE' WHEN the Pending Authorization Detail screen processes these inputs THEN Authorizations are marked as exhausted for the account; no authorization detail is read and no error message is set. (CAPAM-C14-AC-06; CAPAM-BR-128)
4. GIVEN Account ID: 00000000123; Authorization summary read status: 'GB' WHEN the Pending Authorization Detail screen processes these inputs THEN Authorizations are marked as exhausted; no authorization detail is read. (CAPAM-C14-AC-07; CAPAM-BR-128)

### Requirement 7: CAPAM-REQ-F-117 (error handling)

**Business need (CAPAM-C14-N-04):** The system shall treat an account with no pending authorization summary, or a selected authorization that is no longer there, as having no more authorizations, without showing an error message.

**As built today:** If reading the selected authorization returns not found (status 'GE') or end of database (status 'GB'), then the system shall mark authorizations as exhausted, without showing an error message.

#### Acceptance criteria

1. If reading the selected authorization returns not found (status 'GE') or end of database (status 'GB'), then the system shall mark authorizations as exhausted, without showing an error message. (rules CAPAM-BR-129)
2. GIVEN Selected key: K9 (no longer on file); Detail read status: GE WHEN the authorization detail view processes these inputs THEN Authorizations are marked exhausted; no error message is set. (CAPAM-C14-AC-08; CAPAM-BR-129)

### Requirement 8: CAPAM-REQ-F-118 (formatting)

**Business need (CAPAM-C14-N-05):** The system shall show the card number, the authorization date as MM/DD/YY, the time as HH:MM:SS, the card expiry as MM/YY, and the approved amount with two decimals, no leading zeros and a leading '-' when it is negative.

**As built today:** When no error occurred while loading the authorization, the system shall show the card number, the authorization date (stored as YYMMDD) as MM/DD/YY and the authorization time (stored as HHMMSS) as HH:MM:SS.

#### Acceptance criteria

1. When no error occurred while loading the authorization, the system shall show the card number, the authorization date (stored as YYMMDD) as MM/DD/YY and the authorization time (stored as HHMMSS) as HH:MM:SS. (rules CAPAM-BR-130)
2. GIVEN Authorization date: 261205; Authorization time: 143015 WHEN the authorization detail screen processes these inputs THEN The screen shows date 12/05/26 and time 14:30:15. (CAPAM-C14-AC-09; CAPAM-BR-130)

### Requirement 9: CAPAM-REQ-F-119 (formatting)

**Business need (CAPAM-C14-N-05):** The system shall show the card number, the authorization date as MM/DD/YY, the time as HH:MM:SS, the card expiry as MM/YY, and the approved amount with two decimals, no leading zeros and a leading '-' when it is negative.

**As built today:** The system shall show the approved amount with two decimals, leading zeros suppressed, and a '-' in the first position for a negative amount (blank for a positive one).

#### Acceptance criteria

1. The system shall show the approved amount with two decimals, leading zeros suppressed, and a '-' in the first position for a negative amount (blank for a positive one). (rules CAPAM-BR-131)
2. GIVEN An authorization with approved amount -45.50 WHEN Its details are shown THEN The amount is shown with two decimals, no leading zeros and '-' in the first position (e.g. '-45.50') (CAPAM-C14-AC-15; CAPAM-BR-131)
3. GIVEN An authorization with approved amount 120.00 WHEN Its details are shown THEN The amount is shown as 120.00 with no leading zeros and a blank first position (CAPAM-C14-AC-16; CAPAM-BR-131)

### Requirement 10: CAPAM-REQ-F-120 (formatting)

**Business need (CAPAM-C14-N-05):** The system shall show the card number, the authorization date as MM/DD/YY, the time as HH:MM:SS, the card expiry as MM/YY, and the approved amount with two decimals, no leading zeros and a leading '-' when it is negative.

**As built today:** The system shall show the card expiry (stored as MMYY) as MM/YY on the authorization detail screen.

#### Acceptance criteria

1. The system shall show the card expiry (stored as MMYY) as MM/YY on the authorization detail screen. (rules CAPAM-BR-132)
2. GIVEN Card expiry: 1228 WHEN the authorization detail screen processes these inputs THEN The expiry shows 12/28. (CAPAM-C14-AC-10; CAPAM-BR-132)

### Requirement 11: CAPAM-REQ-F-121 (formatting)

**Business need (CAPAM-C14-N-06):** The system shall show the decision as 'A' in green for response code '00' and 'D' in red otherwise.

**As built today:** When the authorization response code is '00', the system shall show the response as 'A' in green, and otherwise as 'D' in red.

#### Acceptance criteria

1. When the authorization response code is '00', the system shall show the response as 'A' in green, and otherwise as 'D' in red. (rules CAPAM-BR-133)
2. GIVEN Response code: 00 WHEN the authorization detail screen processes these inputs THEN The response shows 'A' in green. (CAPAM-C14-AC-11; CAPAM-BR-133)
3. GIVEN Response code: 05 WHEN the authorization detail screen processes these inputs THEN The response shows 'D' in red. (CAPAM-C14-AC-12; CAPAM-BR-133)

### Requirement 12: CAPAM-REQ-F-122 (formatting)

**Business need (CAPAM-C14-N-07):** The system shall show the response reason as code-description from the reason table ('0000' APPROVED, '3100' INVALID CARD, '4100' INSUFFICNT FUND, '4200' CARD NOT ACTIVE, '4300' ACCOUNT CLOSED, '4400' EXCED DAILY LMT, '5100' CARD FRAUD, '5200' MERCHANT FRAUD, '5300' LOST CARD, '9000' UNKNOWN), and as '9999-ERROR' for any code not in the table.

**As built today:** When the authorization's response reason code is in the reason table ('0000' APPROVED, '3100' INVALID CARD, '4100' INSUFFICNT FUND, '4200' CARD NOT ACTIVE, '4300' ACCOUNT CLOSED, '4400' EXCED DAILY LMT, '5100' CARD FRAUD, '5200' MERCHANT FRAUD, '5300' LOST CARD, '9000' UNKNOWN), the system shall show the reason as code, '-', description.

#### Acceptance criteria

1. When the authorization's response reason code is in the reason table ('0000' APPROVED, '3100' INVALID CARD, '4100' INSUFFICNT FUND, '4200' CARD NOT ACTIVE, '4300' ACCOUNT CLOSED, '4400' EXCED DAILY LMT, '5100' CARD FRAUD, '5200' MERCHANT FRAUD, '5300' LOST CARD, '9000' UNKNOWN), the system shall show the reason as code, '-', description. (rules CAPAM-BR-134)
2. GIVEN An authorization whose response reason code is '4100' WHEN Its details are shown THEN The reason is shown as '4100-INSUFFICNT FUND' (CAPAM-C14-AC-17; CAPAM-BR-134)
3. GIVEN An authorization whose response reason code is '0000' WHEN Its details are shown THEN The reason is shown as '0000-APPROVED' (CAPAM-C14-AC-18; CAPAM-BR-134)

### Requirement 13: CAPAM-REQ-F-123 (formatting)

**Business need (CAPAM-C14-N-07):** The system shall show the response reason as code-description from the reason table ('0000' APPROVED, '3100' INVALID CARD, '4100' INSUFFICNT FUND, '4200' CARD NOT ACTIVE, '4300' ACCOUNT CLOSED, '4400' EXCED DAILY LMT, '5100' CARD FRAUD, '5200' MERCHANT FRAUD, '5300' LOST CARD, '9000' UNKNOWN), and as '9999-ERROR' for any code not in the table.

**As built today:** If the authorization's response reason code is not in the reason table, then the system shall show the reason as '9999-ERROR'.

#### Acceptance criteria

1. If the authorization's response reason code is not in the reason table, then the system shall show the reason as '9999-ERROR'. (rules CAPAM-BR-135)
2. GIVEN An authorization whose response reason code is '7777', which is not in the reason table WHEN Its details are shown THEN The reason is shown as '9999-ERROR' (CAPAM-C14-AC-19; CAPAM-BR-135)

### Requirement 14: CAPAM-REQ-F-124 (formatting)

**Business need (CAPAM-C14-N-08):** The system shall show the fraud status with its report date when the authorization is confirmed fraud ('F') or fraud removed ('R'), and '-' otherwise.

**As built today:** When the authorization's fraud status is 'F' (confirmed) or 'R' (removed), the system shall show the status, '-' and the fraud report date, and otherwise show '-'.

#### Acceptance criteria

1. When the authorization's fraud status is 'F' (confirmed) or 'R' (removed), the system shall show the status, '-' and the fraud report date, and otherwise show '-'. (rules CAPAM-BR-136)
2. GIVEN Fraud status: blank WHEN the authorization detail screen processes these inputs THEN The fraud field shows '-'. (CAPAM-C14-AC-13; CAPAM-BR-136)

### Requirement 15: CAPAM-REQ-F-125 (legacy interaction)

**Business need (CAPAM-C14-N-09):** The system shall let the operator step to the account's next pending authorization, and shall keep the current one on screen with 'Already at the last Authorization...' when there is no next one.

**As built today:** When the user presses PF8 on the authorization detail screen, the system shall re-read the currently shown authorization for the account, move to the next authorization stored after it for that account, make it the selected authorization and display its details.

#### Acceptance criteria

1. When the user presses PF8 on the authorization detail screen, the system shall re-read the currently shown authorization for the account, move to the next authorization stored after it for that account, make it the selected authorization and display its details. (rules CAPAM-BR-137)
2. GIVEN The Authorization details screen shows authorization A1 of an account that also has a later authorization A2 WHEN The operator chooses Next THEN A2 becomes the selected authorization and its details are shown (CAPAM-C14-AC-20; CAPAM-BR-137)

### Requirement 16: CAPAM-REQ-F-126 (legacy interaction)

**Business need (CAPAM-C14-N-09):** The system shall let the operator step to the account's next pending authorization, and shall keep the current one on screen with 'Already at the last Authorization...' when there is no next one.

**As built today:** If the user presses PF8 and no authorization follows the one shown, then the system shall keep the current screen contents (sent without erasing) and show the message 'Already at the last Authorization...'.

#### Acceptance criteria

1. If the user presses PF8 and no authorization follows the one shown, then the system shall keep the current screen contents (sent without erasing) and show the message 'Already at the last Authorization...'. (rules CAPAM-BR-138)
2. GIVEN The Authorization details screen shows the account's last authorization WHEN The operator chooses Next THEN The same authorization's details stay on screen and the message 'Already at the last Authorization...' is shown (CAPAM-C14-AC-21; CAPAM-BR-138)
