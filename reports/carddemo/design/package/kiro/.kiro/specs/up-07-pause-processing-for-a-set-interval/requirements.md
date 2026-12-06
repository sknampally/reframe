# Requirements: Pause processing for a set interval (UP-C07)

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
