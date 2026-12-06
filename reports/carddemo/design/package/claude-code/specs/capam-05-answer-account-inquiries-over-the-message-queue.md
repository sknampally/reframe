# Answer account inquiries over the message queue (CAPAM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk high

## Introduction

Answers account inquiry messages from other applications with the account's details in a reply the requester can match to its request. It validates the function code 'INQA' and the account key before reading the account. It must never reply with another account's data, and an account read failure must be reported, not answered.

**User story:** As a requesting application, I want to send an account inquiry message and receive the account's details in a matched reply, so that I can show account information without direct file access.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C05-N-01**: The system shall answer account inquiry requests one at a time as they arrive, counting each, committing each answer before taking the next, and stop after 5 seconds with no request. (restates CAPAM-REQ-F-036, CAPAM-REQ-F-037, CAPAM-REQ-F-038)
- **CAPAM-C05-N-02**: The system shall reply with an invalid-parameters answer, without reading the account, when the function code is not 'INQA' or the account key is not greater than zero. That answer echoes the requested key and function code. When no account exists for the key, the reply reads 'INVALID REQUEST PARAMETERS ACCT ID : ' followed by the key. (restates CAPAM-REQ-F-039, CAPAM-REQ-F-041)
- **CAPAM-C05-N-03**: The system shall reply to a valid 'INQA' inquiry for an existing account with the account's labelled details. (restates CAPAM-REQ-F-040)
- **CAPAM-C05-N-04**: The system shall report an account read failure as 'ERROR WHILE READING ACCTFILE', with the response and reason codes and the input queue name, on CARD.DEMO.ERROR. It shall then stop without replying, leave later requests waiting, and release only the connections it opened. (restates CAPAM-REQ-F-042, CAPAM-REQ-F-043, CAPAM-REQ-F-044)
- **CAPAM-C05-N-05**: The system shall send every account inquiry reply to CARD.DEMO.REPLY.ACCT, whatever reply-to destination the request names, as a 1000-character text message carrying the request's message id and correlation id. (restates CAPAM-REQ-F-045, CAPAM-REQ-N-003)

## Requirements

### Requirement 1: CAPAM-REQ-F-036 (design note)

**Business need (CAPAM-C05-N-01):** The system shall answer account inquiry requests one at a time as they arrive, counting each, committing each answer before taking the next, and stop after 5 seconds with no request.

**As built today:** When the account inquiry is started for an input queue, the system shall read the request messages one at a time, answer each one, and commit each answer before reading the next message.

#### Acceptance criteria

1. When the account inquiry is started for an input queue, the system shall read the request messages one at a time, answer each one, and commit each answer before reading the next message. (rules CAPAM-BR-037)
2. GIVEN requests waiting on the input queue: 3 WHEN the account inquiry service processes these inputs THEN All 3 requests are read and answered, each answer committed before the next request is read. (CAPAM-C05-AC-01; CAPAM-BR-037)

### Requirement 2: CAPAM-REQ-F-037 (design note)

**Business need (CAPAM-C05-N-01):** The system shall answer account inquiry requests one at a time as they arrive, counting each, committing each answer before taking the next, and stop after 5 seconds with no request.

**As built today:** When no request arrives on the input queue within 5 seconds, the system shall stop reading, close the queues it opened and end the task.

#### Acceptance criteria

1. When no request arrives on the input queue within 5 seconds, the system shall stop reading, close the queues it opened and end the task. (rules CAPAM-BR-038)
2. GIVEN requests waiting on the input queue: 0; wait: 5 seconds with no new request WHEN the account inquiry service processes these inputs THEN The service closes its queues and ends. (CAPAM-C05-AC-02; CAPAM-BR-038)

### Requirement 3: CAPAM-REQ-F-038 (historical artifact)

**Business need (CAPAM-C05-N-01):** The system shall answer account inquiry requests one at a time as they arrive, counting each, committing each answer before taking the next, and stop after 5 seconds with no request.

**As built today:** The system shall add one to a count of processed requests for each request it reads, although nothing reads that count.

#### Acceptance criteria

1. The system shall add one to a count of processed requests for each request it reads, although nothing reads that count. (rules CAPAM-BR-039)
2. GIVEN requests answered: 3 WHEN the account inquiry service processes these inputs THEN The count is increased 3 times and never reported or used. (CAPAM-C05-AC-03; CAPAM-BR-039)

### Requirement 4: CAPAM-REQ-F-039 (business rule)

**Business need (CAPAM-C05-N-02):** The system shall reply with an invalid-parameters answer, without reading the account, when the function code is not 'INQA' or the account key is not greater than zero. That answer echoes the requested key and function code. When no account exists for the key, the reply reads 'INVALID REQUEST PARAMETERS ACCT ID : ' followed by the key.

**As built today:** If the function code is not 'INQA' or the request key is not greater than zero, then the system shall send an invalid-parameters reply that echoes the requested account key and function code without reading the account.

#### Acceptance criteria

1. If the function code is not 'INQA' or the request key is not greater than zero, then the system shall send an invalid-parameters reply that echoes the requested account key and function code without reading the account. (rules CAPAM-BR-040)
2. GIVEN an inquiry with function code 'INQB' and account key 00000000001 WHEN the inquiry is answered THEN an invalid-parameters reply echoing key 00000000001 and function code 'INQB' is sent, and the account is not read (CAPAM-C05-AC-10; CAPAM-BR-040)
3. GIVEN an inquiry with function code 'INQA' and account key 0 WHEN the inquiry is answered THEN an invalid-parameters reply echoing key 0 and function code 'INQA' is sent, and the account is not read (CAPAM-C05-AC-11; CAPAM-BR-040)

### Requirement 5: CAPAM-REQ-F-040 (formatting)

**Business need (CAPAM-C05-N-03):** The system shall reply to a valid 'INQA' inquiry for an existing account with the account's labelled details.

**As built today:** When the function code is 'INQA', the request key is greater than zero, and the account exists, the system shall read the account by the request key and send a reply containing the labelled account details.

#### Acceptance criteria

1. When the function code is 'INQA', the request key is greater than zero, and the account exists, the system shall read the account by the request key and send a reply containing the labelled account details. (rules CAPAM-BR-041)
2. GIVEN an inquiry with function code 'INQA' and account key 00000000001, and account 00000000001 exists WHEN the inquiry is answered THEN the account is read by key 00000000001 and the reply contains that account's labelled details (CAPAM-C05-AC-12; CAPAM-BR-041)

### Requirement 6: CAPAM-REQ-F-041 (business rule)

**Business need (CAPAM-C05-N-02):** The system shall reply with an invalid-parameters answer, without reading the account, when the function code is not 'INQA' or the account key is not greater than zero. That answer echoes the requested key and function code. When no account exists for the key, the reply reads 'INVALID REQUEST PARAMETERS ACCT ID : ' followed by the key.

**As built today:** If no account exists for the requested key on an 'INQA' inquiry, then the system shall send a reply reading 'INVALID REQUEST PARAMETERS ACCT ID : ' followed by the requested key.

#### Acceptance criteria

1. If no account exists for the requested key on an 'INQA' inquiry, then the system shall send a reply reading 'INVALID REQUEST PARAMETERS ACCT ID : ' followed by the requested key. (rules CAPAM-BR-042)
2. GIVEN an inquiry with function code 'INQA' and account key 00000000099, and no account 00000000099 exists WHEN the inquiry is answered THEN the reply reads 'INVALID REQUEST PARAMETERS ACCT ID : ' followed by 00000000099 (CAPAM-C05-AC-13; CAPAM-BR-042)

### Requirement 7: CAPAM-REQ-F-042 (error handling)

**Business need (CAPAM-C05-N-04):** The system shall report an account read failure as 'ERROR WHILE READING ACCTFILE', with the response and reason codes and the input queue name, on CARD.DEMO.ERROR. It shall then stop without replying, leave later requests waiting, and release only the connections it opened.

**As built today:** If reading the account file for a valid inquiry fails with any response other than normal or not found, then the system shall put an error message 'ERROR WHILE READING ACCTFILE' to the queue CARD.DEMO.ERROR with the response code, reason code and input queue name.

#### Acceptance criteria

1. If reading the account file for a valid inquiry fails with any response other than normal or not found, then the system shall put an error message 'ERROR WHILE READING ACCTFILE' to the queue CARD.DEMO.ERROR with the response code, reason code and input queue name. (rules CAPAM-BR-043)
2. GIVEN function: INQA; account number: 00000000001; account file response: DISABLED WHEN the account inquiry service processes these inputs THEN An error message 'ERROR WHILE READING ACCTFILE' with the response codes and the input queue name goes to CARD.DEMO.ERROR. (CAPAM-C05-AC-04; CAPAM-BR-043)

### Requirement 8: CAPAM-REQ-F-043 (error handling)

**Business need (CAPAM-C05-N-04):** The system shall report an account read failure as 'ERROR WHILE READING ACCTFILE', with the response and reason codes and the input queue name, on CARD.DEMO.ERROR. It shall then stop without replying, leave later requests waiting, and release only the connections it opened.

**As built today:** When an account file read error has been reported, the system shall close its open queues and end without replying to the requester, leaving any later requests on the input queue.

#### Acceptance criteria

1. When an account file read error has been reported, the system shall close its open queues and end without replying to the requester, leaving any later requests on the input queue. (rules CAPAM-BR-044)
2. GIVEN account file response: IOERR; further requests waiting: 2 WHEN the account inquiry service processes these inputs THEN The requester gets no reply, the task ends, and the 2 other requests stay on the input queue. (CAPAM-C05-AC-05; CAPAM-BR-044)

### Requirement 9: CAPAM-REQ-F-044 (error handling)

**Business need (CAPAM-C05-N-04):** The system shall report an account read failure as 'ERROR WHILE READING ACCTFILE', with the response and reason codes and the input queue name, on CARD.DEMO.ERROR. It shall then stop without replying, leave later requests waiting, and release only the connections it opened.

**As built today:** When the account inquiry service ends, normally or after an error, the system shall close only the queues (input, reply and error) that it opened successfully and then return control to CICS.

#### Acceptance criteria

1. When the account inquiry service ends, normally or after an error, the system shall close only the queues (input, reply and error) that it opened successfully and then return control to CICS. (rules CAPAM-BR-045)
2. GIVEN error queue: opened; input queue: opened; reply queue CARD.DEMO.REPLY.ACCT: open failed WHEN the account inquiry service processes these inputs THEN The input and error queues are closed, the reply queue is not, and the task returns. (CAPAM-C05-AC-06; CAPAM-BR-045)
3. GIVEN error queue CARD.DEMO.ERROR: open failed WHEN the account inquiry service processes these inputs THEN No queue is closed and the task returns. (CAPAM-C05-AC-07; CAPAM-BR-045)

### Requirement 10: CAPAM-REQ-F-045 (design note)

**Business need (CAPAM-C05-N-05):** The system shall send every account inquiry reply to CARD.DEMO.REPLY.ACCT, whatever reply-to destination the request names, as a 1000-character text message carrying the request's message id and correlation id.

**As built today:** The system shall put every account inquiry reply on the fixed queue CARD.DEMO.REPLY.ACCT, whatever reply-to queue the request names.

#### Acceptance criteria

1. The system shall put every account inquiry reply on the fixed queue CARD.DEMO.REPLY.ACCT, whatever reply-to queue the request names. (rules CAPAM-BR-046)
2. GIVEN request reply-to queue: APP.REPLY.Q WHEN the account inquiry service processes these inputs THEN The reply is written to CARD.DEMO.REPLY.ACCT, not to APP.REPLY.Q. (CAPAM-C05-AC-08; CAPAM-BR-046)

### Requirement 11: CAPAM-REQ-N-003 (design note)

**Business need (CAPAM-C05-N-05):** The system shall send every account inquiry reply to CARD.DEMO.REPLY.ACCT, whatever reply-to destination the request names, as a 1000-character text message carrying the request's message id and correlation id.

**As built today:** The system shall send each account inquiry reply as a 1000-byte text message under syncpoint, carrying the request's message id and correlation id so the requester can match it.

#### Acceptance criteria

1. The system shall send each account inquiry reply as a 1000-byte text message under syncpoint, carrying the request's message id and correlation id so the requester can match it. (rules CAPAM-BR-047)
2. GIVEN request message id: M1; request correlation id: C1 WHEN the account inquiry service processes these inputs THEN The reply carries message id M1 and correlation id C1. (CAPAM-C05-AC-09; CAPAM-BR-047)

## Screens and components

No screens: it runs as online.

## Data models

#### CVACT01Y

File record of COACCT01. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) | long | BIGINT |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character | string | VARCHAR(1) |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) | decimal | NUMERIC(12,2) |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters | string | VARCHAR(10) |  |
| FILLER |  | X(178) | text, 178 characters | string | VARCHAR(178) |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-037 | Queue-draining processing loop with 5-second wait and per-message commit | design note | WHEN the account inquiry is started for an input queue, THE account inquiry service SHALL read the request messages one at a time and answer each one, and SHALL commit each answer before reading the next message. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:214-218, app/app-vsam-mq/cbl/COACCT01.cbl:325-331, app/app-vsam-mq/cbl/COACCT01.cbl:334-388, app/app-vsam-mq/cbl/COACCT01.cbl:54 |
| CAPAM-BR-038 | Queue-draining processing loop with 5-second wait and per-message commit | design note | WHEN no request arrives on the input queue within 5 seconds (MQRC-NO-MSG-AVAILABLE), THE account inquiry service SHALL stop reading, close the queues it opened and end the task. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:214-218, app/app-vsam-mq/cbl/COACCT01.cbl:325-331, app/app-vsam-mq/cbl/COACCT01.cbl:334-388, app/app-vsam-mq/cbl/COACCT01.cbl:54 |
| CAPAM-BR-039 | Queue-draining processing loop with 5-second wait and per-message commit | historical artifact | THE account inquiry service SHALL add one to a count of processed requests for each request it reads, although nothing ever reads that count (MQ-MSG-COUNT). | medium | app/app-vsam-mq/cbl/COACCT01.cbl:214-218, app/app-vsam-mq/cbl/COACCT01.cbl:325-331, app/app-vsam-mq/cbl/COACCT01.cbl:334-388, app/app-vsam-mq/cbl/COACCT01.cbl:54 |
| CAPAM-BR-040 | Reject unsupported function or non-positive key | business rule | IF the function code is not 'INQA' or the request key is not greater than zero, THEN THE Account Inquiry SHALL send an invalid-parameters reply that echoes the requested account key and function code without reading the account | medium | app/app-vsam-mq/cbl/COACCT01.cbl:448-457, app/app-vsam-mq/cbl/COACCT01.cbl:390-457 |
| CAPAM-BR-041 | Reply with account details when found | formatting | WHEN the function code is 'INQA', the request key is greater than zero, and the account exists, THE Account Inquiry SHALL read the account by the request key and send a reply containing the labelled account details (physical store: `ACCTDAT`) | medium | app/app-vsam-mq/cbl/COACCT01.cbl:390-391,393-394,396-404,406-427, app/app-vsam-mq/cbl/COACCT01.cbl:393-427 |
| CAPAM-BR-042 | Reply invalid parameters for unknown account | business rule | IF no account exists for the requested key on an 'INQA' inquiry, THEN THE Account Inquiry SHALL send a reply reading 'INVALID REQUEST PARAMETERS ACCT ID : ' followed by the requested key | medium | app/app-vsam-mq/cbl/COACCT01.cbl:428-435, app/app-vsam-mq/cbl/COACCT01.cbl:428-435 |
| CAPAM-BR-043 | Unexpected account file error is logged to the error queue and halts processing | error handling | WHEN reading the account file for a valid inquiry fails with any response other than normal or not found, THE account inquiry service SHALL put an error message 'ERROR WHILE READING ACCTFILE' to the queue CARD.DEMO.ERROR, with the response code, reason code and input queue name. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:437-445, app/app-vsam-mq/cbl/COACCT01.cbl:501-536, app/app-vsam-mq/cbl/COACCT01.cbl:538-550, app/app-vsam-mq/cbl/COACCT01.cbl:58-67 |
| CAPAM-BR-044 | Unexpected account file error is logged to the error queue and halts processing | error handling | WHEN that error has been reported, THE account inquiry service SHALL close its open queues and end without replying to the requester, leaving any later requests on the input queue. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:437-445, app/app-vsam-mq/cbl/COACCT01.cbl:501-536, app/app-vsam-mq/cbl/COACCT01.cbl:538-550, app/app-vsam-mq/cbl/COACCT01.cbl:58-67 |
| CAPAM-BR-045 | Termination closes only the queues that were opened | error handling | WHEN the account inquiry service ends, normally or after an error, THE account inquiry service SHALL close only the queues (input, reply and error) that it opened successfully, and then return control to CICS. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:538-550, app/app-vsam-mq/cbl/COACCT01.cbl:240-245, app/app-vsam-mq/cbl/COACCT01.cbl:274-279, app/app-vsam-mq/cbl/COACCT01.cbl:309-314 |
| CAPAM-BR-046 | Replies go to a fixed reply queue correlated by the request's message and correlation ids | design note | THE account inquiry service SHALL put every reply on the fixed queue CARD.DEMO.REPLY.ACCT, whatever reply-to queue the request names. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:198, app/app-vsam-mq/cbl/COACCT01.cbl:255-279, app/app-vsam-mq/cbl/COACCT01.cbl:364-372, app/app-vsam-mq/cbl/COACCT01.cbl:462-499 |
| CAPAM-BR-047 | Replies go to a fixed reply queue correlated by the request's message and correlation ids | design note | THE account inquiry service SHALL send each reply as a 1000-byte text message under syncpoint, carrying the request's message id and correlation id so the requester can match it. | medium | app/app-vsam-mq/cbl/COACCT01.cbl:198, app/app-vsam-mq/cbl/COACCT01.cbl:255-279, app/app-vsam-mq/cbl/COACCT01.cbl:364-372, app/app-vsam-mq/cbl/COACCT01.cbl:462-499 |

### Worked examples

- CAPAM-BR-037: requests waiting on the input queue = 3 → All 3 requests are read and answered, each answer committed before the next request is read.
- CAPAM-BR-038: requests waiting on the input queue = 0; wait = 5 seconds with no new request → The service closes its queues and ends.
- CAPAM-BR-039: requests answered = 3 → The count is increased 3 times and never reported or used.
- CAPAM-BR-043: function = INQA; account number = 00000000001; account file response = DISABLED → An error message 'ERROR WHILE READING ACCTFILE' with the response codes and the input queue name goes to CARD.DEMO.ERROR.
- CAPAM-BR-044: account file response = IOERR; further requests waiting = 2 → The requester gets no reply, the task ends, and the 2 other requests stay on the input queue.
- CAPAM-BR-045: error queue = opened; input queue = opened; reply queue CARD.DEMO.REPLY.ACCT = open failed → The input and error queues are closed, the reply queue is not, and the task returns.
- CAPAM-BR-045: error queue CARD.DEMO.ERROR = open failed → No queue is closed and the task returns.
- CAPAM-BR-046: request reply-to queue = APP.REPLY.Q → The reply is written to CARD.DEMO.REPLY.ACCT, not to APP.REPLY.Q.
- CAPAM-BR-047: request message id = M1; request correlation id = C1 → The reply carries message id M1 and correlation id C1.

## Decision tables

#### Account inquiry reply

| Function code | Request key | Account read result | Reply sent | Rule |
|---|---|---|---|---|
| Not 'INQA' | Any | Not read | Invalid-parameters reply echoing account key and function code | CAPAM-BR-040 |
| 'INQA' | Not greater than zero | Not read | Invalid-parameters reply echoing account key and function code | CAPAM-BR-040 |
| 'INQA' | Greater than zero | Found | Reply with labelled account details | CAPAM-BR-041 |
| 'INQA' | Greater than zero | Not found | Reply 'INVALID REQUEST PARAMETERS ACCT ID : ' with the requested key | CAPAM-BR-042 |
| 'INQA' | Greater than zero | Other error | No reply; 'ERROR WHILE READING ACCTFILE' to CARD.DEMO.ERROR and the service ends | CAPAM-BR-043 |


## Design notes

- CAPAM-BR-037: A message consumer on the account inquiry request queue that handles one message per transaction and commits the reply before taking the next.
- CAPAM-BR-038: A 5-second receive timeout. With no message in that time, the consumer releases its connections and ends; it is restarted when new requests arrive.
- CAPAM-BR-046: Publish replies to the fixed destination CARD.DEMO.REPLY.ACCT and ignore the request's reply-to field.
- CAPAM-BR-047: The reply message contract: 1000-character text, sent within the same transaction as the request was consumed, with the request's message id and correlation id copied so the requester can match it.

## Open questions

- SME-056: What exact layout must the account inquiry reply have (labels, order, separators and the format of each field) so that systems that consume it keep working? Should amounts show an explicit decimal point and sign, and is it intentional that the ZIP code is left out? (Integration team) On CAPAM-BR-040, CAPAM-BR-041, CAPAM-BR-042.
- SME-057: Should the account inquiry check (function must be INQA and the account number must not be zero) be treated as a top-priority (P0) rule? (Business owner) On CAPAM-BR-040.
- SME-058: The reply for an unknown account and the reply for a bad request start with the same 'INVALID REQUEST PARAMETERS' text. Do requesters need to tell these two cases apart? (Business owner) On CAPAM-BR-042.
- SME-059: Should account inquiry replies go to the reply queue the requester names, instead of always going to the fixed CARD.DEMO.REPLY.ACCT queue? (Integration architect) On CAPAM-BR-047.
- SME-060: When the account inquiry hits an unexpected account file error, the request is consumed with no reply. Should it be put back on the queue, or should the requester get a failure reply? (Business owner) On CAPAM-BR-044.
- SME-061: Has a loop on closing the message queues ever been seen in production? And should the error record show the correct queue name and error detail? (Operations support lead) On CAPAM-BR-045.
- DEF-169: Is this intended? The request that hit the file error was read under syncpoint, and the task then ends normally, which commits that read. So the request is taken off the queue without any reply to the requester, and the error message does not name the paragraph. (Subject-matter expert) On CAPAM-BR-044.
- DEF-170: Confirm this is deliberate: The program saves the request's reply-to queue but never uses it, so a requester that names its own reply queue never gets its answer there. (Subject-matter expert) On CAPAM-BR-047.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
