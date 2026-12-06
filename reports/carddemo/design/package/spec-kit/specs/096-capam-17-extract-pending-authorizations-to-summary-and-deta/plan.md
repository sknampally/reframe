# Implementation plan: Extract pending authorizations to summary and detail files (CAPAM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C21 Run the pending authorization GSAM unload job**, which only move or prepare data for this capability: their business needs are built here.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

- CIPAUDTY (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.
- CIPAUSMY (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.
- IMSFUNCS (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.
- PADFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PASFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PAUTBPCB (working storage of DBUNLDGS, PAUDBUNL): see data-contracts.md.

## Design notes

- CAPAM-BR-157: A scheduled extract job that reads all pending authorization summaries in key order and, for each, its authorizations in stored order, streaming them to two output files. A single ordered query or cursor over the store replaces the database walk until end of data.

## Decision tables

#### Handling each summary read during extract

| Summary read status | Account ID numeric | Extract action | Rule |
|---|---|---|---|
| blank | Yes | Write summary and all its details | CAPAM-BR-158 |
| blank | No | Write neither summary nor details; continue | CAPAM-BR-159 |
| 'GB' | not checked | Stop reading summaries (end of database) | CAPAM-BR-157 |
| any other status | not checked | Display 'AUTH SUM GN FAILED :' and stop with return code 16 | CAPAM-BR-160 |

