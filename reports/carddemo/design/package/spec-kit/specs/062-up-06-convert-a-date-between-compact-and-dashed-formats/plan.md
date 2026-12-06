# Implementation plan: Convert a date between compact and dashed formats (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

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

None found in the source.

## Design notes

- UP-BR-037: Expose the conversion as a pure function returning only the converted date; where a fixed 20-character field must be kept for compatibility, write only its leading 10 or 8 characters.

## Decision tables

#### Date conversion request routing

| Input date type | Output type | Routine result | Rule |
|---|---|---|---|
| '1' (YYYYMMDD) | '2' | Reject with 'INVALID INPUT'; output date not written | UP-BR-039 |
| '1' (YYYYMMDD) | Any other than '2' | Write YYYY-MM-DD in first 10 characters of output date | UP-BR-035 |
| '2' (YYYY-MM-DD) | '1' | Reject with 'INVALID INPUT'; output date not written | UP-BR-040 |
| '2' (YYYY-MM-DD) | Any other than '1' | Write YYYYMMDD in first 8 characters of output date | UP-BR-036 |
| Anything other than '1' or '2' | Any | Reject with 'INVALID INPUT'; output date unchanged; return code 0 | UP-BR-038 |

