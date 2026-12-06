# Requirements: Validate required numeric entries (APPA-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Checks that the FICO score, ZIP, funds transfer (EFT) account and each part of the SSN are present, all digits and not zero whenever an operator changes account details. It must never save any of them blank, with a non-digit character, or as zero.

**User story:** As an operator, I want FICO Score, Zip, EFT Account Id and SSN parts checked as non-zero numbers, so that these identifiers and scores are complete and usable.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C12-N-01**: The system shall treat a FICO score entered as '*' or left blank as not supplied, and otherwise take the entered score as the proposed new score. (restates APPA-REQ-F-065)
- **APPA-C12-N-02**: The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing. (restates APPA-REQ-F-066, APPA-REQ-F-067, APPA-REQ-F-068, APPA-REQ-F-069)

## Requirements

### Requirement 1: APPA-REQ-F-065 (design note)

**Business need (APPA-C12-N-01):** The system shall treat a FICO score entered as '*' or left blank as not supplied, and otherwise take the entered score as the proposed new score.

**As built today:** When the operator submits the account update screen, the system shall treat a FICO credit score of '*' or blank as not supplied and clear the staged new score, and otherwise keep the entered score as the new value.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall treat a FICO credit score of '*' or blank as not supplied and clear the staged new score, and otherwise keep the entered score as the new value. (rules APPA-BR-093)
2. GIVEN FICO score: 720 WHEN the account update screen processes these inputs THEN The new FICO score is staged as 720. (APPA-C12-AC-01; APPA-BR-093) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN FICO score: '*' WHEN the account update screen processes these inputs THEN The new FICO score is treated as not entered. (APPA-C12-AC-02; APPA-BR-093) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: APPA-REQ-F-066 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** If a required numeric entry (FICO Score, Zip, EFT Account Id, or a part of the SSN) is left empty or blank on the account update screen, then the system shall reject the changes, mark the field as blank and show '<field> must be supplied.' if no earlier message is showing.

#### Acceptance criteria

1. If a required numeric entry (FICO Score, Zip, EFT Account Id, or a part of the SSN) is left empty or blank on the account update screen, then the system shall reject the changes, mark the field as blank and show '<field> must be supplied.' if no earlier message is showing. (rules APPA-BR-094)
2. GIVEN Account details are shown, no other error message is showing, and the operator changes the details, leaving Zip blank WHEN the changes are submitted THEN the changes are rejected, Zip is marked as blank and 'Zip must be supplied.' is shown (APPA-C12-AC-05; APPA-BR-094)
3. GIVEN Account details are shown and an earlier field has already failed with its message showing, and the operator has left EFT Account Id blank WHEN the changes are submitted THEN the changes are rejected and EFT Account Id is marked as blank, but the earlier message stays shown instead of 'EFT Account Id must be supplied.' (APPA-C12-AC-06; APPA-BR-094)

### Requirement 3: APPA-REQ-F-067 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** If a required numeric entry has any character that is not a digit anywhere in its full length (5 for Zip, 10 for EFT Account Id, 3 for FICO Score), then the system shall reject the changes, mark the field invalid and show '<field> must be all numeric.' if no earlier message is showing.

#### Acceptance criteria

1. If a required numeric entry has any character that is not a digit anywhere in its full length (5 for Zip, 10 for EFT Account Id, 3 for FICO Score), then the system shall reject the changes, mark the field invalid and show '<field> must be all numeric.' if no earlier message is showing. (rules APPA-BR-095)
2. GIVEN Account details are shown, no other error message is showing, and the operator enters EFT Account Id '12345A7890' WHEN the changes are submitted THEN the changes are rejected, EFT Account Id is marked invalid and 'EFT Account Id must be all numeric.' is shown (APPA-C12-AC-07; APPA-BR-095)
3. GIVEN Account details are shown, no other error message is showing, and the operator enters Zip '1234 ' (only four digits across its 5-character length) WHEN the changes are submitted THEN the changes are rejected, Zip is marked invalid and 'Zip must be all numeric.' is shown (APPA-C12-AC-08; APPA-BR-095)

### Requirement 4: APPA-REQ-F-068 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** If a required numeric entry is all digits but its value is zero, then the system shall reject the changes, mark the field invalid and show '<field> must not be zero.' if no earlier message is showing.

#### Acceptance criteria

1. If a required numeric entry is all digits but its value is zero, then the system shall reject the changes, mark the field invalid and show '<field> must not be zero.' if no earlier message is showing. (rules APPA-BR-096)
2. GIVEN Account details are shown, no other error message is showing, and the operator enters Zip '00000' WHEN the changes are submitted THEN the changes are rejected, Zip is marked invalid and 'Zip must not be zero.' is shown (APPA-C12-AC-09; APPA-BR-096)

### Requirement 5: APPA-REQ-F-069 (business rule)

**Business need (APPA-C12-N-02):** The system shall accept the FICO score, ZIP, EFT account ID and each part of the SSN only when supplied, all digits across their full length (5 for ZIP, 10 for EFT Account Id, 3 for FICO Score) and not zero, rejecting the changes otherwise with '<field> must be supplied.', '<field> must be all numeric.' or '<field> must not be zero.' when no earlier message is showing.

**As built today:** When a required numeric entry is supplied, all digits and not zero, the system shall accept that field as valid.

#### Acceptance criteria

1. When a required numeric entry is supplied, all digits and not zero, the system shall accept that field as valid. (rules APPA-BR-097)
2. GIVEN EFT Account Id: 1234567890 WHEN the Account Update processes these inputs THEN Field accepted (APPA-C12-AC-03; APPA-BR-097)
3. GIVEN Zip: 10001 WHEN the Account Update processes these inputs THEN Field accepted (APPA-C12-AC-04; APPA-BR-097)
