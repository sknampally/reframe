# Requirements: Convert a date between compact and dashed formats (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Converts a date between the compact form YYYYMMDD and the dashed form YYYY-MM-DD for other parts of the application. It serves programs that exchange dates in different formats. It must never convert a request whose date types are unknown or contradictory, and must not touch any part of the caller's output beyond the converted date.

**User story:** As a calling program, I want to convert a date between YYYYMMDD and YYYY-MM-DD, so that dates can be passed in the format each part of the system expects.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C06-N-01**: The system shall convert a date from YYYYMMDD to YYYY-MM-DD, and from YYYY-MM-DD to YYYYMMDD, when asked with input type '1' or '2' respectively. (restates UP-REQ-F-032, UP-REQ-F-033)
- **UP-C06-N-02**: The system shall change only the converted date (10 characters for YYYY-MM-DD, 8 for YYYYMMDD) in the caller's 20-character output, leaving the rest as the caller set it. (restates UP-REQ-F-034)
- **UP-C06-N-03**: The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1'). (restates UP-REQ-F-035, UP-REQ-F-036, UP-REQ-F-037)
- **UP-C06-N-04**: The system shall convert a date by character position only, without checking its separators, so a wrongly formatted input gives a wrongly formatted output rather than a rejection, as the current routine does. (restates UP-REQ-F-038, UP-REQ-F-039)

## Requirements

### Requirement 1: UP-REQ-F-032 (legacy interaction)

**Business need (UP-C06-N-01):** The system shall convert a date from YYYYMMDD to YYYY-MM-DD, and from YYYY-MM-DD to YYYYMMDD, when asked with input type '1' or '2' respectively.

**As built today:** When the input date type is '1' and the request passes validation, the system shall write the YYYYMMDD input date as YYYY-MM-DD in the first 10 characters of the output date (input characters 1-4, '-', 5-6, '-', 7-8) and return to the caller.

#### Acceptance criteria

1. When the input date type is '1' and the request passes validation, the system shall write the YYYYMMDD input date as YYYY-MM-DD in the first 10 characters of the output date (input characters 1-4, '-', 5-6, '-', 7-8) and return to the caller. (rules UP-BR-035)
2. GIVEN input type '1', output type '1' and input date '20261206' WHEN the conversion is requested THEN the first 10 characters of the output date are '2026-12-06' and control returns to the caller (UP-C06-AC-03; UP-BR-035)

### Requirement 2: UP-REQ-F-033 (legacy interaction)

**Business need (UP-C06-N-01):** The system shall convert a date from YYYYMMDD to YYYY-MM-DD, and from YYYY-MM-DD to YYYYMMDD, when asked with input type '1' or '2' respectively.

**As built today:** When the input date type is '2' and the request passes validation, the system shall write the YYYY-MM-DD input date as YYYYMMDD in the first 8 characters of the output date (input characters 1-4, 6-7, 9-10, dropping the separators) and return to the caller.

#### Acceptance criteria

1. When the input date type is '2' and the request passes validation, the system shall write the YYYY-MM-DD input date as YYYYMMDD in the first 8 characters of the output date (input characters 1-4, 6-7, 9-10, dropping the separators) and return to the caller. (rules UP-BR-036)
2. GIVEN input type '2', output type '2' and input date '2026-12-06' WHEN the conversion is requested THEN the first 8 characters of the output date are '20261206' and control returns to the caller (UP-C06-AC-04; UP-BR-036)

### Requirement 3: UP-REQ-F-034 (design note)

**Business need (UP-C06-N-02):** The system shall change only the converted date (10 characters for YYYY-MM-DD, 8 for YYYYMMDD) in the caller's 20-character output, leaving the rest as the caller set it.

**As built today:** The system shall leave the rest of the 20-character output date beyond the converted 10 (type '1') or 8 (type '2') characters as the caller set it.

#### Acceptance criteria

1. The system shall leave the rest of the 20-character output date beyond the converted 10 (type '1') or 8 (type '2') characters as the caller set it. (rules UP-BR-037)
2. GIVEN the caller's 20-character output date set to 20 'X' characters, input type '1', output type '1' and input date '20261206' WHEN the conversion is requested THEN the output date is '2026-12-06XXXXXXXXXX' (UP-C06-AC-05; UP-BR-037)
3. GIVEN the caller's 20-character output date set to 20 'X' characters, input type '2', output type '2' and input date '2026-12-06' WHEN the conversion is requested THEN the output date is '20261206XXXXXXXXXXXX' (UP-C06-AC-06; UP-BR-037)

### Requirement 4: UP-REQ-F-035 (legacy interaction)

**Business need (UP-C06-N-03):** The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1').

**As built today:** If the input date type is anything other than '1' (YYYYMMDD) or '2' (YYYY-MM-DD), then the system shall reject the request with the error message 'INVALID INPUT', leave the output date unchanged and return to the caller normally (return code 0).

#### Acceptance criteria

1. If the input date type is anything other than '1' (YYYYMMDD) or '2' (YYYY-MM-DD), then the system shall reject the request with the error message 'INVALID INPUT', leave the output date unchanged and return to the caller normally (return code 0). (rules UP-BR-038)
2. GIVEN input type '3' and an output date set by the caller WHEN the conversion is requested THEN the error message is 'INVALID INPUT', the output date is unchanged and the routine returns with return code 0 (UP-C06-AC-07; UP-BR-038)

### Requirement 5: UP-REQ-F-036 (business rule)

**Business need (UP-C06-N-03):** The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1').

**As built today:** If the input date type is '1' (YYYYMMDD) and the output type is '2', then the system shall reject the request with 'INVALID INPUT' and not write the output date.

#### Acceptance criteria

1. If the input date type is '1' (YYYYMMDD) and the output type is '2', then the system shall reject the request with 'INVALID INPUT' and not write the output date. (rules UP-BR-039)
2. GIVEN input date type: '1'; output type: '2' WHEN the date conversion routine processes these inputs THEN Error message 'INVALID INPUT'; output date not written (UP-C06-AC-01; UP-BR-039)

### Requirement 6: UP-REQ-F-037 (business rule)

**Business need (UP-C06-N-03):** The system shall reject with 'INVALID INPUT', leaving the output unchanged and still returning normally (return code 0), any request whose input type is not '1' or '2', or whose output type contradicts its input type ('1' with output '2', '2' with output '1').

**As built today:** If the input date type is '2' (YYYY-MM-DD) and the output type is '1', then the system shall reject the request with 'INVALID INPUT' and not write the output date.

#### Acceptance criteria

1. If the input date type is '2' (YYYY-MM-DD) and the output type is '1', then the system shall reject the request with 'INVALID INPUT' and not write the output date. (rules UP-BR-040)
2. GIVEN input date type: '2'; output type: '1' WHEN the date conversion routine processes these inputs THEN Error message 'INVALID INPUT'; output date not written (UP-C06-AC-02; UP-BR-040)

### Requirement 7: UP-REQ-F-038 (business rule)

**Business need (UP-C06-N-04):** The system shall convert a date by character position only, without checking its separators, so a wrongly formatted input gives a wrongly formatted output rather than a rejection, as the current routine does.

**As built today:** When the input date type is '1' and the input date has a dash in position 5, the system shall still convert it rather than reject it, giving a malformed output date.

#### Acceptance criteria

1. When the input date type is '1' and the input date has a dash in position 5, the system shall still convert it rather than reject it, giving a malformed output date. (rules UP-BR-041)
2. GIVEN input type '1', output type '1' and input date '2026-12-06' WHEN the conversion is requested THEN the request is not rejected and the first 10 characters of the output date are '2026--1-2-' (UP-C06-AC-08; UP-BR-041)

### Requirement 8: UP-REQ-F-039 (business rule)

**Business need (UP-C06-N-04):** The system shall convert a date by character position only, without checking its separators, so a wrongly formatted input gives a wrongly formatted output rather than a rejection, as the current routine does.

**As built today:** When the input date type is '2', the system shall convert whatever characters are in the input date without checking that it has dashes in positions 5 and 8.

#### Acceptance criteria

1. When the input date type is '2', the system shall convert whatever characters are in the input date without checking that it has dashes in positions 5 and 8. (rules UP-BR-042)
2. GIVEN input type '2', output type '2' and input date '2026/12/06' WHEN the conversion is requested THEN the request is not rejected and the first 8 characters of the output date are '20261206' (UP-C06-AC-09; UP-BR-042)
