# Requirements: Answer account inquiries over the message queue (CAPAM-C05)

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
