# Implementation plan: Answer system date and time inquiries over the message queue (CAPAM-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as online.

## Data model

None found in the source.

## Design notes

- CAPAM-BR-049: The service is started for a named request queue (by a queue trigger or a listener's configuration) and always replies to 'CARD.DEMO.REPLY.DATE'.
- CAPAM-BR-052: A message consumer with a 5-second receive timeout that handles one request per transaction, commits after each, and ends when the timeout passes with no message.
- CAPAM-BR-056: The reply message contract: 1000-character text in the queue manager's character set, sent in the consuming transaction to 'CARD.DEMO.REPLY.DATE', with the request's message and correlation ids copied.

## Decision tables

None.
