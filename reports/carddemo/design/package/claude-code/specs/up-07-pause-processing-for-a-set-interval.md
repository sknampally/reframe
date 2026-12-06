# Pause processing for a set interval (UP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Pauses a batch run or a calling program for a set number of hundredths of a second before it carries on. It serves job schedules and programs that must wait before a later step. It must wait the full requested interval and then let processing continue normally.

**User story:** As a batch job or calling program, I want to pause for a given number of hundredths of a second, so that later steps run only after the required delay.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C07-N-01**: The system shall be able to pause a batch run or a calling program for a requested number of hundredths of a second and then let it continue normally (return code 0). (restates UP-REQ-F-040, UP-REQ-F-041)

## Requirements

### Requirement 1: UP-REQ-F-040 (design note)

**Business need (UP-C07-N-01):** The system shall be able to pause a batch run or a calling program for a requested number of hundredths of a second and then let it continue normally (return code 0).

**As built today:** When the wait batch step (COBSWAIT) runs, the system shall read the first 8 characters of its input card as a whole number of hundredths of a second, pause the job for that long using the system interval timer, and then end normally.

#### Acceptance criteria

1. When the wait batch step (COBSWAIT) runs, the system shall read the first 8 characters of its input card as a whole number of hundredths of a second, pause the job for that long using the system interval timer, and then end normally. (rules UP-BR-043)
2. GIVEN SYSIN wait value: 00000500 WHEN the step processes these inputs THEN The step pauses for 5 seconds and ends normally. (UP-C07-AC-01; UP-BR-043)
3. GIVEN SYSIN card: 00003600 VALUE IN CENTISECONDS WHEN the step processes these inputs THEN Only '00003600' is read; the step pauses for 36 seconds and ends normally. (UP-C07-AC-02; UP-BR-043)

### Requirement 2: UP-REQ-F-041 (design note)

**Business need (UP-C07-N-01):** The system shall be able to pause a batch run or a calling program for a requested number of hundredths of a second and then let it continue normally (return code 0).

**As built today:** When a calling program asks for a delay, the system shall take the delay value the caller passes, in hundredths of a second, and suspend processing for that interval before returning control with return code 0.

#### Acceptance criteria

1. When a calling program asks for a delay, the system shall take the delay value the caller passes, in hundredths of a second, and suspend processing for that interval before returning control with return code 0. (rules UP-BR-044)
2. GIVEN delay value: 00003600 WHEN the Interval Delay Service (MVSWAIT) processes these inputs THEN processing waits 36 seconds, then returns to the caller with return code 0 (UP-C07-AC-03; UP-BR-044)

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
