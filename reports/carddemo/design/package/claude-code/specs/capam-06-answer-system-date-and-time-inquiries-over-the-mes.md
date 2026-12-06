# Answer system date and time inquiries over the message queue (CAPAM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Processing · Card Authorization and Pending Authorization Management · runs as online · risk low

## Introduction

Answers date inquiry messages from other applications with the host's current system date and time, in a reply the requester can match to its request. Any failure to open, read or reply on its message channels must be reported to the central error channel, or to the system log when that channel itself fails, and the service must then stop.

**User story:** As a requesting application, I want to send a date request message and receive the system date and time in a matched reply, so that I can use the host's current date and time.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CAPAM-C06-N-01**: The system shall answer date requests one at a time from the request queue the service was started for, committing after each, and stop after 5 seconds with no request. (restates CAPAM-REQ-F-047, CAPAM-REQ-F-050)
- **CAPAM-C06-N-02**: The system shall reply to each date request with 'SYSTEM DATE : ' followed by the current date as MM-DD-YYYY and 'SYSTEM TIME : ' followed by the current time as HH:MM:SS, whatever the request contains. (restates CAPAM-REQ-F-052)
- **CAPAM-C06-N-03**: The system shall send every date reply to 'CARD.DEMO.REPLY.DATE' as a 1000-character text message carrying the request's message and correlation identifiers, regardless of, and without using, any reply-to destination the request names. (restates CAPAM-REQ-N-004, CAPAM-REQ-F-053)
- **CAPAM-C06-N-04**: The system shall report on 'CARD.DEMO.ERROR', and then stop, any failure to start from its trigger ('CICS RETRIEVE'), open its queues ('INP MQOPEN ERR', 'OUT MQOPEN ERR'), read a request ('INP MQGET ERR:') or send a reply ('MQPUT ERR'). Each report holds the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name. (restates CAPAM-REQ-F-048, CAPAM-REQ-F-049, CAPAM-REQ-F-051, CAPAM-REQ-F-054, CAPAM-REQ-N-005)
- **CAPAM-C06-N-05**: The system shall write the error to the system log and stop when the error queue 'CARD.DEMO.ERROR' itself cannot be opened ('ERR MQOPEN ERR') or written ('MQPUT ERR'). (restates CAPAM-REQ-F-046, CAPAM-REQ-F-055)

## Requirements

### Requirement 1: CAPAM-REQ-F-046 (error handling)

**Business need (CAPAM-C06-N-05):** The system shall write the error to the system log and stop when the error queue 'CARD.DEMO.ERROR' itself cannot be opened ('ERR MQOPEN ERR') or written ('MQPUT ERR').

**As built today:** When the date inquiry transaction starts, the system shall first open the error queue 'CARD.DEMO.ERROR', and if that fails it shall write 'ERR MQOPEN ERR' with the codes to the system log only and end.

#### Acceptance criteria

1. When the date inquiry transaction starts, the system shall first open the error queue 'CARD.DEMO.ERROR', and if that fails it shall write 'ERR MQOPEN ERR' with the codes to the system log only and end. (rules CAPAM-BR-048)
2. GIVEN open of CARD.DEMO.ERROR: fails, reason 2085 WHEN the Date Inquiry Service processes these inputs THEN 'ERR MQOPEN ERR' with 02085 and 'CARD.DEMO.ERROR' is displayed to the log and the transaction ends. (CAPAM-C06-AC-01; CAPAM-BR-048)

### Requirement 2: CAPAM-REQ-F-047 (design note)

**Business need (CAPAM-C06-N-01):** The system shall answer date requests one at a time from the request queue the service was started for, committing after each, and stop after 5 seconds with no request.

**As built today:** When the transaction is started by an MQ trigger, the system shall read requests from the queue named in the trigger message and send replies to 'CARD.DEMO.REPLY.DATE'.

#### Acceptance criteria

1. When the transaction is started by an MQ trigger, the system shall read requests from the queue named in the trigger message and send replies to 'CARD.DEMO.REPLY.DATE'. (rules CAPAM-BR-049)
2. GIVEN trigger queue name: CARD.DEMO.REQUEST.DATE WHEN the Date Inquiry Service processes these inputs THEN Requests are read from CARD.DEMO.REQUEST.DATE and replies go to 'CARD.DEMO.REPLY.DATE'. (CAPAM-C06-AC-02; CAPAM-BR-049)

### Requirement 3: CAPAM-REQ-F-048 (error handling)

**Business need (CAPAM-C06-N-04):** The system shall report on 'CARD.DEMO.ERROR', and then stop, any failure to start from its trigger ('CICS RETRIEVE'), open its queues ('INP MQOPEN ERR', 'OUT MQOPEN ERR'), read a request ('INP MQGET ERR:') or send a reply ('MQPUT ERR'). Each report holds the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name.

**As built today:** If the trigger message cannot be retrieved, then the system shall write 'CICS RETRIEVE' and 'RESP: <response code><second response code>END' to 'CARD.DEMO.ERROR' and end without reading any requests.

#### Acceptance criteria

1. If the trigger message cannot be retrieved, then the system shall write 'CICS RETRIEVE' and 'RESP: <response code><second response code>END' to 'CARD.DEMO.ERROR' and end without reading any requests. (rules CAPAM-BR-050)
2. GIVEN the date inquiry service is started without a trigger message WHEN it tries to retrieve the trigger message THEN 'CICS RETRIEVE' and 'RESP: <response code><second response code>END' are written to 'CARD.DEMO.ERROR', and the service ends without reading any requests (CAPAM-C06-AC-13; CAPAM-BR-050)

### Requirement 4: CAPAM-REQ-F-049 (error handling)

**Business need (CAPAM-C06-N-04):** The system shall report on 'CARD.DEMO.ERROR', and then stop, any failure to start from its trigger ('CICS RETRIEVE'), open its queues ('INP MQOPEN ERR', 'OUT MQOPEN ERR'), read a request ('INP MQGET ERR:') or send a reply ('MQPUT ERR'). Each report holds the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name.

**As built today:** If opening the input queue or the reply queue fails, then the system shall write 'INP MQOPEN ERR' or 'OUT MQOPEN ERR' with the condition and reason codes and the queue name to 'CARD.DEMO.ERROR' and end.

#### Acceptance criteria

1. If opening the input queue or the reply queue fails, then the system shall write 'INP MQOPEN ERR' or 'OUT MQOPEN ERR' with the condition and reason codes and the queue name to 'CARD.DEMO.ERROR' and end. (rules CAPAM-BR-051)
2. GIVEN open of CARD.DEMO.REPLY.DATE: fails, reason 2085 (unknown object) WHEN the Date Inquiry Service processes these inputs THEN 'OUT MQOPEN ERR' with 02 and 02085 and 'CARD.DEMO.REPLY.DATE' goes to 'CARD.DEMO.ERROR' and the transaction ends. (CAPAM-C06-AC-03; CAPAM-BR-051)

### Requirement 5: CAPAM-REQ-F-050 (design note)

**Business need (CAPAM-C06-N-01):** The system shall answer date requests one at a time from the request queue the service was started for, committing after each, and stop after 5 seconds with no request.

**As built today:** While the date inquiry service is running, the system shall wait up to 5 seconds for each request message on its input queue, process requests one at a time, commit after each one, and stop when no message arrives within the wait.

#### Acceptance criteria

1. While the date inquiry service is running, the system shall wait up to 5 seconds for each request message on its input queue, process requests one at a time, commit after each one, and stop when no message arrives within the wait. (rules CAPAM-BR-052)
2. GIVEN messages waiting on the input queue: 3 WHEN the Date Inquiry Service processes these inputs THEN Three replies are sent, each committed separately; after 5 seconds with no further message the service ends. (CAPAM-C06-AC-04; CAPAM-BR-052)
3. GIVEN messages waiting on the input queue: 0 WHEN the Date Inquiry Service processes these inputs THEN The service waits 5 seconds, finds no message and ends without sending a reply. (CAPAM-C06-AC-05; CAPAM-BR-052)

### Requirement 6: CAPAM-REQ-F-051 (error handling)

**Business need (CAPAM-C06-N-04):** The system shall report on 'CARD.DEMO.ERROR', and then stop, any failure to start from its trigger ('CICS RETRIEVE'), open its queues ('INP MQOPEN ERR', 'OUT MQOPEN ERR'), read a request ('INP MQGET ERR:') or send a reply ('MQPUT ERR'). Each report holds the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name.

**As built today:** If reading the input queue fails for any reason other than no message being available, then the system shall write a diagnostic with 'INP MQGET ERR:', the condition and reason codes and the input queue name to 'CARD.DEMO.ERROR' and end.

#### Acceptance criteria

1. If reading the input queue fails for any reason other than no message being available, then the system shall write a diagnostic with 'INP MQGET ERR:', the condition and reason codes and the input queue name to 'CARD.DEMO.ERROR' and end. (rules CAPAM-BR-053)
2. GIVEN MQGET condition code: 2; MQGET reason code: 2016 (get inhibited) WHEN the Date Inquiry Service processes these inputs THEN An error message containing 'INP MQGET ERR:', 02 and 02016 goes to 'CARD.DEMO.ERROR' and the service ends. (CAPAM-C06-AC-06; CAPAM-BR-053)

### Requirement 7: CAPAM-REQ-F-052 (business rule)

**Business need (CAPAM-C06-N-02):** The system shall reply to each date request with 'SYSTEM DATE : ' followed by the current date as MM-DD-YYYY and 'SYSTEM TIME : ' followed by the current time as HH:MM:SS, whatever the request contains.

**As built today:** When a date request has been read from the input queue, the system shall keep the request's message identifier and correlation identifier, and reply with 'SYSTEM DATE : ' followed by the current date as MM-DD-YYYY and 'SYSTEM TIME : ' followed by the current time as HH:MM:SS from the system clock, without using the request content.

#### Acceptance criteria

1. When a date request has been read from the input queue, the system shall keep the request's message identifier and correlation identifier, and reply with 'SYSTEM DATE : ' followed by the current date as MM-DD-YYYY and 'SYSTEM TIME : ' followed by the current time as HH:MM:SS from the system clock, without using the request content. (rules CAPAM-BR-054, CAPAM-BR-055)
2. GIVEN request message on the triggered input queue: none within the 5-second wait (MQRC-NO-MSG-AVAILABLE) WHEN the Date Inquiry Reply processes these inputs THEN No reply is built; the program stops reading and terminates (CAPAM-C06-AC-07; CAPAM-BR-054)

### Requirement 8: CAPAM-REQ-N-004 (design note)

**Business need (CAPAM-C06-N-03):** The system shall send every date reply to 'CARD.DEMO.REPLY.DATE' as a 1000-character text message carrying the request's message and correlation identifiers, regardless of, and without using, any reply-to destination the request names.

**As built today:** The system shall put every date reply on the queue 'CARD.DEMO.REPLY.DATE' as a 1000-byte text message (format MQSTR, queue manager's character set) under the unit of work, carrying the request's message and correlation identifiers, regardless of any reply-to queue named in the request.

#### Acceptance criteria

1. The system shall put every date reply on the queue 'CARD.DEMO.REPLY.DATE' as a 1000-byte text message (format MQSTR, queue manager's character set) under the unit of work, carrying the request's message and correlation identifiers, regardless of any reply-to queue named in the request. (rules CAPAM-BR-056)
2. GIVEN request ReplyToQ: CLIENT.Q; request MsgId: M1; request CorrelId: C1 WHEN the Date Inquiry Service processes these inputs THEN The reply is written to 'CARD.DEMO.REPLY.DATE', not CLIENT.Q, with MsgId M1 and CorrelId C1. (CAPAM-C06-AC-08; CAPAM-BR-056)

### Requirement 9: CAPAM-REQ-F-053 (historical artifact)

**Business need (CAPAM-C06-N-03):** The system shall send every date reply to 'CARD.DEMO.REPLY.DATE' as a 1000-character text message carrying the request's message and correlation identifiers, regardless of, and without using, any reply-to destination the request names.

**As built today:** The system shall record the requester's reply-to queue name but never use it.

#### Acceptance criteria

1. The system shall record the requester's reply-to queue name but never use it. (rules CAPAM-BR-057)
2. GIVEN request ReplyToQ: CLIENT.Q WHEN the Date Inquiry Service processes these inputs THEN CLIENT.Q is saved internally but no message is sent to it. (CAPAM-C06-AC-09; CAPAM-BR-057)

### Requirement 10: CAPAM-REQ-F-054 (error handling)

**Business need (CAPAM-C06-N-04):** The system shall report on 'CARD.DEMO.ERROR', and then stop, any failure to start from its trigger ('CICS RETRIEVE'), open its queues ('INP MQOPEN ERR', 'OUT MQOPEN ERR'), read a request ('INP MQGET ERR:') or send a reply ('MQPUT ERR'). Each report holds the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name.

**As built today:** If putting the reply on 'CARD.DEMO.REPLY.DATE' fails, then the system shall write a diagnostic with 'MQPUT ERR', the MQ condition and reason codes and the queue name 'CARD.DEMO.REPLY.DATE' to 'CARD.DEMO.ERROR', close its queues and end without processing further requests.

#### Acceptance criteria

1. If putting the reply on 'CARD.DEMO.REPLY.DATE' fails, then the system shall write a diagnostic with 'MQPUT ERR', the MQ condition and reason codes and the queue name 'CARD.DEMO.REPLY.DATE' to 'CARD.DEMO.ERROR', close its queues and end without processing further requests. (rules CAPAM-BR-058)
2. GIVEN MQPUT condition code: 2; MQPUT reason code: 2053 WHEN the Date Inquiry Service processes these inputs THEN An error message containing 'MQPUT ERR', 02, 02053 and 'CARD.DEMO.REPLY.DATE' goes to 'CARD.DEMO.ERROR' and the service ends. (CAPAM-C06-AC-10; CAPAM-BR-058)

### Requirement 11: CAPAM-REQ-N-005 (side effect)

**Business need (CAPAM-C06-N-04):** The system shall report on 'CARD.DEMO.ERROR', and then stop, any failure to start from its trigger ('CICS RETRIEVE'), open its queues ('INP MQOPEN ERR', 'OUT MQOPEN ERR'), read a request ('INP MQGET ERR:') or send a reply ('MQPUT ERR'). Each report holds the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name.

**As built today:** When any queue open, read or reply fails, the system shall put a 1000-byte text message (format MQSTR) on 'CARD.DEMO.ERROR' under the unit of work holding the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name, then close its queues and end.

#### Acceptance criteria

1. When any queue open, read or reply fails, the system shall put a 1000-byte text message (format MQSTR) on 'CARD.DEMO.ERROR' under the unit of work holding the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name, then close its queues and end. (rules CAPAM-BR-059)
2. GIVEN failed step: reply put; condition code: 2; reason code: 2053 (queue full) WHEN the Date Inquiry Service processes these inputs THEN A message with 'MQPUT ERR', 02, 02053 and 'CARD.DEMO.REPLY.DATE' is put on 'CARD.DEMO.ERROR' and the transaction ends. (CAPAM-C06-AC-11; CAPAM-BR-059)

### Requirement 12: CAPAM-REQ-F-055 (error handling)

**Business need (CAPAM-C06-N-05):** The system shall write the error to the system log and stop when the error queue 'CARD.DEMO.ERROR' itself cannot be opened ('ERR MQOPEN ERR') or written ('MQPUT ERR').

**As built today:** If putting the diagnostic on 'CARD.DEMO.ERROR' itself fails, then the system shall write 'MQPUT ERR' with the codes and 'CARD.DEMO.ERROR' to the system log and end.

#### Acceptance criteria

1. If putting the diagnostic on 'CARD.DEMO.ERROR' itself fails, then the system shall write 'MQPUT ERR' with the codes and 'CARD.DEMO.ERROR' to the system log and end. (rules CAPAM-BR-060)
2. GIVEN put to CARD.DEMO.ERROR: fails, reason 2053 WHEN the Date Inquiry Service processes these inputs THEN 'MQPUT ERR' 02 02053 'CARD.DEMO.ERROR' is displayed to the log and the transaction ends. (CAPAM-C06-AC-12; CAPAM-BR-060)

## Screens and components

No screens: it runs as online.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CAPAM-BR-048 | Trigger message must be retrievable before processing | error handling | WHEN the date inquiry transaction starts, THE Date Inquiry Service SHALL first open the error queue 'CARD.DEMO.ERROR'; if that fails, it SHALL write 'ERR MQOPEN ERR' with the codes to the system log only and end. | high | app/app-vsam-mq/cbl/CODATE01.cbl:136, app/app-vsam-mq/cbl/CODATE01.cbl:238-271, app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:171-236 |
| CAPAM-BR-049 | Identify request queue and reply destination | design note | WHEN the transaction is started by an MQ trigger, THE Date Inquiry Service SHALL read requests from the queue named in the trigger message (MQTM-QNAME) and send replies to 'CARD.DEMO.REPLY.DATE'. | high | app/app-vsam-mq/cbl/CODATE01.cbl:136, app/app-vsam-mq/cbl/CODATE01.cbl:238-271, app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:171-236 |
| CAPAM-BR-050 | Identify request queue and reply destination | error handling | WHEN the trigger message cannot be retrieved (for example the transaction is started without one), THE Date Inquiry Service SHALL write 'CICS RETRIEVE' and 'RESP: <response code><second response code>END' to 'CARD.DEMO.ERROR' and end without reading any requests. | high | app/app-vsam-mq/cbl/CODATE01.cbl:136, app/app-vsam-mq/cbl/CODATE01.cbl:238-271, app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:171-236 |
| CAPAM-BR-051 | Identify request queue and reply destination | error handling | WHEN opening the input queue or the reply queue fails, THE Date Inquiry Service SHALL write 'INP MQOPEN ERR' or 'OUT MQOPEN ERR' with the condition and reason codes and the queue name to 'CARD.DEMO.ERROR' and end. | high | app/app-vsam-mq/cbl/CODATE01.cbl:136, app/app-vsam-mq/cbl/CODATE01.cbl:238-271, app/app-vsam-mq/cbl/CODATE01.cbl:140-159, app/app-vsam-mq/cbl/CODATE01.cbl:171-236 |
| CAPAM-BR-052 | Retrieve next date request | design note | WHEN the date inquiry service is running, THE Date Inquiry Service SHALL wait up to 5 seconds for each request message on its input queue, keep processing requests one at a time, commit after each one, and stop when no message arrives within the wait. | high | app/app-vsam-mq/cbl/CODATE01.cbl:163-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CAPAM-BR-053 | Retrieve next date request | error handling | WHEN reading the input queue fails for any reason other than no message being available, THE Date Inquiry Service SHALL write a diagnostic with 'INP MQGET ERR:', the condition and reason codes and the input queue name to 'CARD.DEMO.ERROR' and end. | high | app/app-vsam-mq/cbl/CODATE01.cbl:163-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CAPAM-BR-054 | Compose system date and time reply | formatting | WHEN a date request has been retrieved, THE Date Inquiry Reply SHALL build a reply text 'SYSTEM DATE : <MM-DD-YYYY>SYSTEM TIME : <time>' from the current system clock and send it | medium | app/app-vsam-mq/cbl/CODATE01.cbl:339-340,343-345,347-353,355-364, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CAPAM-BR-055 | Retrieve next date request | business rule | WHEN a request message is read from the input queue, THE Date Inquiry Service SHALL keep the request's message identifier and correlation identifier and reply with the text 'SYSTEM DATE : ' followed by the current date as MM-DD-YYYY and 'SYSTEM TIME : ' followed by the current time as HH:MM:SS; the request content itself is not used. | high | app/app-vsam-mq/cbl/CODATE01.cbl:163-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CAPAM-BR-056 | Send date reply to requester | design note | THE Date Inquiry Service SHALL put every reply on the queue 'CARD.DEMO.REPLY.DATE' as a 1000-byte text message (format MQSTR, queue manager's character set) under the unit of work, carrying the request's message and correlation identifiers, regardless of any reply-to queue named in the request. | high | app/app-vsam-mq/cbl/CODATE01.cbl:163-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CAPAM-BR-057 | Reply routing and correlation | historical artifact | THE Date Inquiry Service SHALL record the requester's reply-to queue name (SAVE-REPLY2Q) but never use it. | high | app/app-vsam-mq/cbl/CODATE01.cbl:163-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CAPAM-BR-058 | Send date reply to requester | error handling | WHEN putting the reply on 'CARD.DEMO.REPLY.DATE' fails, THE Date Inquiry Service SHALL write a diagnostic with 'MQPUT ERR', the MQ condition and reason codes and the queue name 'CARD.DEMO.REPLY.DATE' to the error queue 'CARD.DEMO.ERROR', close its queues and end without processing further requests. | high | app/app-vsam-mq/cbl/CODATE01.cbl:163-167, app/app-vsam-mq/cbl/CODATE01.cbl:274-280, app/app-vsam-mq/cbl/CODATE01.cbl:283-337, app/app-vsam-mq/cbl/CODATE01.cbl:339-364 |
| CAPAM-BR-059 | Error notification to the central error queue | side effect | WHEN any queue open, read or reply fails, THE Date Inquiry Service SHALL put a 1000-byte text message (format MQSTR) on 'CARD.DEMO.ERROR' under the unit of work holding the step, the error text, the 2-digit condition code, the 5-digit reason code and the queue name, then close its queues and end. | medium | app/app-vsam-mq/cbl/CODATE01.cbl:405-440, app/app-vsam-mq/cbl/CODATE01.cbl:58-67, app/app-vsam-mq/cbl/CODATE01.cbl:396-402, app/app-vsam-mq/cbl/CODATE01.cbl:442-454 |
| CAPAM-BR-060 | Error notification to the central error queue | error handling | WHEN putting the diagnostic on 'CARD.DEMO.ERROR' itself fails, THE Date Inquiry Service SHALL write 'MQPUT ERR' with the codes and 'CARD.DEMO.ERROR' to the system log and end. | medium | app/app-vsam-mq/cbl/CODATE01.cbl:405-440, app/app-vsam-mq/cbl/CODATE01.cbl:58-67, app/app-vsam-mq/cbl/CODATE01.cbl:396-402, app/app-vsam-mq/cbl/CODATE01.cbl:442-454 |

### Worked examples

- CAPAM-BR-048: open of CARD.DEMO.ERROR = fails, reason 2085 → 'ERR MQOPEN ERR' with 02085 and 'CARD.DEMO.ERROR' is displayed to the log and the transaction ends.
- CAPAM-BR-049: trigger queue name = CARD.DEMO.REQUEST.DATE → Requests are read from CARD.DEMO.REQUEST.DATE and replies go to 'CARD.DEMO.REPLY.DATE'.
- CAPAM-BR-051: open of CARD.DEMO.REPLY.DATE = fails, reason 2085 (unknown object) → 'OUT MQOPEN ERR' with 02 and 02085 and 'CARD.DEMO.REPLY.DATE' goes to 'CARD.DEMO.ERROR' and the transaction ends.
- CAPAM-BR-052: messages waiting on the input queue = 3 → Three replies are sent, each committed separately; after 5 seconds with no further message the service ends.
- CAPAM-BR-052: messages waiting on the input queue = 0 → The service waits 5 seconds, finds no message and ends without sending a reply.
- CAPAM-BR-053: MQGET condition code = 2; MQGET reason code = 2016 (get inhibited) → An error message containing 'INP MQGET ERR:', 02 and 02016 goes to 'CARD.DEMO.ERROR' and the service ends.
- CAPAM-BR-054: request message on the triggered input queue = none within the 5-second wait (MQRC-NO-MSG-AVAILABLE) → No reply is built; the program stops reading and terminates
- CAPAM-BR-056: request ReplyToQ = CLIENT.Q; request MsgId = M1; request CorrelId = C1 → The reply is written to 'CARD.DEMO.REPLY.DATE', not CLIENT.Q, with MsgId M1 and CorrelId C1.
- CAPAM-BR-057: request ReplyToQ = CLIENT.Q → CLIENT.Q is saved internally but no message is sent to it.
- CAPAM-BR-058: MQPUT condition code = 2; MQPUT reason code = 2053 → An error message containing 'MQPUT ERR', 02, 02053 and 'CARD.DEMO.REPLY.DATE' goes to 'CARD.DEMO.ERROR' and the service ends.
- CAPAM-BR-059: failed step = reply put; condition code = 2; reason code = 2053 (queue full) → A message with 'MQPUT ERR', 02, 02053 and 'CARD.DEMO.REPLY.DATE' is put on 'CARD.DEMO.ERROR' and the transaction ends.
- CAPAM-BR-060: put to CARD.DEMO.ERROR = fails, reason 2053 → 'MQPUT ERR' 02 02053 'CARD.DEMO.ERROR' is displayed to the log and the transaction ends.

## Decision tables

None.

## Design notes

- CAPAM-BR-049: The service is started for a named request queue (by a queue trigger or a listener's configuration) and always replies to 'CARD.DEMO.REPLY.DATE'.
- CAPAM-BR-052: A message consumer with a 5-second receive timeout that handles one request per transaction, commits after each, and ends when the timeout passes with no message.
- CAPAM-BR-056: The reply message contract: 1000-character text in the queue manager's character set, sent in the consuming transaction to 'CARD.DEMO.REPLY.DATE', with the request's message and correlation ids copied.

## Open questions

- SME-120: In the reply to a system date/time request, what exact format should the time use (separator character and precision)? (Business analyst) On CAPAM-BR-054, CAPAM-BR-051, CAPAM-BR-055, CAPAM-BR-058.
- SME-121: For the date/time request service, what should happen when no request arrives within the 5-second wait, or when reading the request fails? (Integration team) On CAPAM-BR-054, CAPAM-BR-051, CAPAM-BR-055, CAPAM-BR-058.
- SME-122: What is the name of the error queue that the date/time request service should send errors to? (Integration team) On CAPAM-BR-054, CAPAM-BR-051, CAPAM-BR-055, CAPAM-BR-058.
- SME-123: After replying to one date/time request, should the service keep reading further requests, or stop after one? (Integration team) On CAPAM-BR-054, CAPAM-BR-051, CAPAM-BR-055, CAPAM-BR-058.
- SME-124: How critical is the system date/time reply? Is it core to the system's purpose, or a rule that would be costly if wrong (top priority, P0)? (Business owner) On CAPAM-BR-054.
- SME-125: Should date/time replies go to the reply queue that the requester names, instead of the fixed queue CARD.DEMO.REPLY.DATE? Should the reply be matched to the request in the standard way, using the request's message ID as the reply's correlation ID? (Integration architect) On CAPAM-BR-057.
- SME-126: When a date/time request fails, the error notice is committed together with the failed work, and the request is consumed rather than put back on the queue. Is that how failed requests should be handled? (Business owner) On CAPAM-BR-060.
- DEF-030: Is this intended? On a RETRIEVE failure the second response code is moved onto itself instead of into its display field, so the diagnostic always shows 00000000 for it. (Subject-matter expert) On CAPAM-BR-050, CAPAM-BR-051.
- DEF-089: Confirm this is deliberate: The requester's reply-to queue is read and saved but ignored; replies always go to CARD.DEMO.REPLY.DATE, so a client listening on its own reply queue never receives an answer. (Subject-matter expert) On CAPAM-BR-055, CAPAM-BR-058, CAPAM-BR-057.
- DEF-171: Is this intended? The error message reuses the message descriptor from the last request or reply, so it carries that request's message and correlation identifiers rather than new ones. (Subject-matter expert) On CAPAM-BR-060.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).
