# Requirements: Validate yes/no indicators (APPA-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · Account Profile and Payment Administration · runs as online · risk medium

## Introduction

Ensures the account status and the primary card holder indicator always hold Y or N when an operator changes account details. It must never save either flag empty, as zero, or with any value other than Y or N.

**User story:** As an operator, I want Account Status and Primary Card Holder checked as Y or N, so that these flags always hold a valid value.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **APPA-C11-N-01**: The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.' (restates APPA-REQ-F-063, APPA-REQ-F-064)

## Requirements

### Requirement 1: APPA-REQ-F-063 (business rule)

**Business need (APPA-C11-N-01):** The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.'

**As built today:** If the user changes account details and Account Status or Primary Card Holder is blank, zero ('0'), or '*' or spaces on the screen, then the system shall flag an input error with '<field name> must be supplied.' (for example 'Account Status must be supplied.').

#### Acceptance criteria

1. If the user changes account details and Account Status or Primary Card Holder is blank, zero ('0'), or '*' or spaces on the screen, then the system shall flag an input error with '<field name> must be supplied.' (for example 'Account Status must be supplied.'). (rules APPA-BR-091)
2. GIVEN Account details are shown and the operator changes the details, leaving Account Status blank WHEN the changes are submitted THEN an input error is flagged with 'Account Status must be supplied.' (APPA-C11-AC-02; APPA-BR-091)
3. GIVEN Account details are shown and the operator changes the details, entering Primary Card Holder as '0' WHEN the changes are submitted THEN an input error is flagged with 'Primary Card Holder must be supplied.' (APPA-C11-AC-03; APPA-BR-091)
4. GIVEN Account details are shown and the operator changes the details, entering Account Status as '*' WHEN the changes are submitted THEN an input error is flagged with 'Account Status must be supplied.' (APPA-C11-AC-04; APPA-BR-091)

### Requirement 2: APPA-REQ-F-064 (business rule)

**Business need (APPA-C11-N-01):** The system shall accept Account Status and Primary Card Holder only as 'Y' or 'N', rejecting a missing value (blank, '0' or '*') with '<field name> must be supplied.' and any other value with '<field name> must be Y or N.'

**As built today:** If the user changes account details and Account Status or Primary Card Holder holds any value other than 'Y' or 'N', then the system shall flag an input error with '<field name> must be Y or N.', accepting 'Y' and 'N'.

#### Acceptance criteria

1. If the user changes account details and Account Status or Primary Card Holder holds any value other than 'Y' or 'N', then the system shall flag an input error with '<field name> must be Y or N.', accepting 'Y' and 'N'. (rules APPA-BR-092)
2. GIVEN Primary Card Holder: N WHEN the Account Update validation processes these inputs THEN Accepted; no error for this field. (APPA-C11-AC-01; APPA-BR-092) *Legacy interaction: Y or N. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
