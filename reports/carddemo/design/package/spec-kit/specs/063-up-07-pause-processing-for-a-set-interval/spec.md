# Feature specification: Pause processing for a set interval

**Feature:** UP-C07 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C07)

As a batch job or calling program, I want to pause for a given number of hundredths of a second, so that later steps run only after the required delay.

Pauses a batch run or a calling program for a set number of hundredths of a second before it carries on. It serves job schedules and programs that must wait before a later step. It must wait the full requested interval and then let processing continue normally.

**Acceptance scenarios:**

1. **Given** SYSIN wait value: 00000500, **when** the step processes these inputs, **then** The step pauses for 5 seconds and ends normally. (UP-C07-AC-01)
2. **Given** SYSIN card: 00003600 VALUE IN CENTISECONDS, **when** the step processes these inputs, **then** Only '00003600' is read; the step pauses for 36 seconds and ends normally. (UP-C07-AC-02)
3. **Given** delay value: 00003600, **when** the Interval Delay Service (MVSWAIT) processes these inputs, **then** processing waits 36 seconds, then returns to the caller with return code 0 (UP-C07-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C07-N-01**: The system shall be able to pause a batch run or a calling program for a requested number of hundredths of a second and then let it continue normally (return code 0). (restates UP-REQ-F-040, UP-REQ-F-041)

## Requirements

### Functional requirements

- **UP-REQ-F-040** (design note): The system shall be able to pause a batch run or a calling program for a requested number of hundredths of a second and then let it continue normally (return code 0). *As built today:* When the wait batch step (COBSWAIT) runs, the system shall read the first 8 characters of its input card as a whole number of hundredths of a second, pause the job for that long using the system interval timer, and then end normally. Rules: UP-BR-043.
- **UP-REQ-F-041** (design note): The system shall be able to pause a batch run or a calling program for a requested number of hundredths of a second and then let it continue normally (return code 0). *As built today:* When a calling program asks for a delay, the system shall take the delay value the caller passes, in hundredths of a second, and suspend processing for that interval before returning control with return code 0. Rules: UP-BR-044.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-043 | Batch wait step pauses for a configured number of centiseconds | design note | WHEN the wait batch step (COBSWAIT) runs, THE step SHALL read the first 8 characters of its input card as a whole number of hundredths of a second, pause the job for that long using the system interval timer, and then end normally. | medium | app/cbl/COBSWAIT.cbl:30-40, app/asm/MVSWAIT.asm:17-28, app/maclib/ASMWAIT.mac:17-20, app/jcl/WAITSTEP.jcl:19-27 |
| UP-BR-044 | Start timer for requested delay | design note | WHEN a calling program asks for a delay, THE Interval Delay Service (MVSWAIT) SHALL take the delay value the caller passes, in hundredths of a second, and suspend processing for that interval before returning control with return code 0. | medium | app/asm/MVSWAIT.asm:17-28, app/maclib/ASMWAIT.mac:17-20, app/cbl/COBSWAIT.cbl:36-38, app/jcl/WAITSTEP.jcl:20-26 |

### Key entities

None found in the source.

### Needs clarification

- SME-090: Which scheduled batch jobs use the wait step, and why (for example, to wait for online files to close)? Should the wait time be validated or capped? (Batch operations / job scheduling lead) On UP-BR-043.
- SME-259: The wait utility accepts any delay value without checks. Should the new service check that the delay is within limits, and reject zero, negative or very large values? (Application architecture team) On UP-BR-044.

### Decision table gaps

None.
