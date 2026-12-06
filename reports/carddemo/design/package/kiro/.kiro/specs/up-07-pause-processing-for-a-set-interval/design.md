# Design: Pause processing for a set interval (UP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Pauses a batch run or a calling program for a set number of hundredths of a second before it carries on. It serves job schedules and programs that must wait before a later step. It must wait the full requested interval and then let processing continue normally.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-043 | Batch wait step pauses for a configured number of centiseconds | design note | WHEN the wait batch step (COBSWAIT) runs, THE step SHALL read the first 8 characters of its input card as a whole number of hundredths of a second, pause the job for that long using the system interval timer, and then end normally. | medium | app/cbl/COBSWAIT.cbl:30-40, app/asm/MVSWAIT.asm:17-28, app/maclib/ASMWAIT.mac:17-20, app/jcl/WAITSTEP.jcl:19-27 |
| UP-BR-044 | Start timer for requested delay | design note | WHEN a calling program asks for a delay, THE Interval Delay Service (MVSWAIT) SHALL take the delay value the caller passes, in hundredths of a second, and suspend processing for that interval before returning control with return code 0. | medium | app/asm/MVSWAIT.asm:17-28, app/maclib/ASMWAIT.mac:17-20, app/cbl/COBSWAIT.cbl:36-38, app/jcl/WAITSTEP.jcl:20-26 |

### Worked examples

- UP-BR-043: SYSIN wait value = 00000500 → The step pauses for 5 seconds and ends normally.
- UP-BR-043: SYSIN card = 00003600 VALUE IN CENTISECONDS → Only '00003600' is read; the step pauses for 36 seconds and ends normally.
- UP-BR-044: delay value = 00003600 → processing waits 36 seconds, then returns to the caller with return code 0

## Decision tables

None.

## Design notes

- UP-BR-043: A scheduler wait or delay step configured with a duration (the legacy input gives it as up to 8 digits of hundredths of a second); most workflow schedulers provide this natively.
- UP-BR-044: A non-blocking sleep or timer for the given number of hundredths of a second, returning success when it elapses.

## Open questions

- SME-090: Which scheduled batch jobs use the wait step, and why (for example, to wait for online files to close)? Should the wait time be validated or capped? (Batch operations / job scheduling lead) On UP-BR-043.
- SME-259: The wait utility accepts any delay value without checks. Should the new service check that the delay is within limits, and reject zero, negative or very large values? (Application architecture team) On UP-BR-044.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).