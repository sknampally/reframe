# Design: Answer account inquiries over the message queue (CAPAM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Answers account inquiry messages from other applications with the account's details in a reply the requester can match to its request. It validates the function code 'INQA' and the account key before reading the account. It must never reply with another account's data, and an account read failure must be reported, not answered.

Runs as online.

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