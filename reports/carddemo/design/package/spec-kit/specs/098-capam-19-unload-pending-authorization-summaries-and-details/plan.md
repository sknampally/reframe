# Implementation plan: Unload pending authorization summaries and details to extract files (CAPAM-C19)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Also builds CAPAM-C20 Run the pending authorization database unload job**, which only move or prepare data for this capability: their business needs are built here.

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

- CIPAUDTY (working storage of PAUDBUNL): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBUNL): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBUNL): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBUNL): see data-contracts.md.

## Design notes

- CAPAM-BR-181: A scheduled extract job: open both outputs once, stream all summaries in key order until there are no more, close both outputs and end successfully. One ordered query or cursor replaces the database walk.
- CAPAM-BR-185: Each detail extract record is the authorization plus its parent account number, so the load job can find its summary. The legacy layout is fixed 206 bytes (packed 11-digit account number, then the 200-byte authorization). Keep that layout only if the legacy load or other consumers must read the file; otherwise use a self-describing format that carries the account ID.
- CAPAM-BR-186: Reaching the end of a summary's authorizations is the normal way to move to the next summary, not an error. Log it at information level ('CHILD SEG FLAG GE : Y') if the run log should match the legacy one.

## Decision tables

#### Handling of each pending authorization summary read

| Summary read status | Account number (PA-ACCT-ID) is a valid number | Unload action | Rule |
|---|---|---|---|
| blank (successful) | yes | Write the 100-byte summary to OUTFIL1 and unload all its details | CAPAM-BR-182 |
| blank (successful) | no | Skip the summary and its details without writing anything or giving a message; go on to the next summary | CAPAM-BR-183 |
| 'GB' (end of data) | not applicable | Close both extract files and end normally | CAPAM-BR-181 |
| any other status | not applicable | Display 'AUTH SUM GN FAILED :' and key, display 'IMSUNLOD ABENDING ...', end with return code 16 without closing files | CAPAM-BR-187 |

#### Handling of each authorization detail read under a summary

| Detail read status | Unload action | Rule |
|---|---|---|
| blank (successful) | Write one 206-byte record to OUTFIL2 with the parent account number and the 200-byte detail | CAPAM-BR-185 |
| 'GE' (no more details) | Display 'CHILD SEG FLAG GE : Y' and go on to the next summary | CAPAM-BR-186 |
| any other status | Display 'GNP CALL FAILED :' and key, display 'IMSUNLOD ABENDING ...', end with return code 16 without closing files | CAPAM-BR-188 |

