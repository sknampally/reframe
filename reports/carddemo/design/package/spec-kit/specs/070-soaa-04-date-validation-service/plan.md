# Implementation plan: Date validation service (SOAA-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md): Blazor (.NET); .NET serverless APIs on AWS (API Gateway and Lambda); Amazon Aurora PostgreSQL.

Runs as service.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as service. Also in its journeys, with nothing of this capability: Home (S-HOME), Transaction reports (S-TRANSACTION-REPORTS).

## Data model

None found in the source.

## Design notes

- SOAA-BR-046: A stateless date-validation function or library: given a date string and a format (for example 'YYYY-MM-DD'), it parses the date with the platform's calendar library and builds a new result on every call, keeping nothing between calls.
- SOAA-BR-048: Return the severity as a structured value next to the message, for example a valid flag or result code where zero means valid, so callers test that value instead of parsing the text.

## Decision tables

#### Calendar service feedback to result text

| Calendar service feedback | Result text | Rule |
|---|---|---|
| X'000309CB59C3C5C5' (2507, insufficient data) | 'Insufficient' | SOAA-BR-049 |
| X'000309CD59C3C5C5' (2509, invalid era) | 'Invalid Era ' | SOAA-BR-050 |
| X'000309D159C3C5C5' (2513, unsupported range) | 'Unsupp. Range ' | SOAA-BR-051 |
| X'000309D559C3C5C5' (invalid month) | 'Invalid month ' | SOAA-BR-052 |
| X'000309D659C3C5C5' (bad mask) | 'Bad Pic String ' | SOAA-BR-053 |
| X'000309D859C3C5C5' (non-numeric data) | 'Nonnumeric data' | SOAA-BR-054 |
| X'000309D959C3C5C5' (year-in-era zero) | 'YearInEra is 0 ' | SOAA-BR-055 |
| Any unrecognised feedback | 'Date is invalid' | SOAA-BR-056 |
| Valid date | **Gap:** R54 names 'valid' as a recognised outcome, but no rule gives the result text returned for a valid date. | |
| Bad date value | **Gap:** R54 names 'bad date value' as a recognised outcome, but no rule gives its feedback code or result text. | |

