# Requirements: Navigate the Update User screen (USPM-C08)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Administration · User Security Profile Management · runs as online · risk high

## Introduction

Defines what each action on the Update User screen does: look up, clear, save and stay, save and exit, and cancel. Administrators use it to move through updates without losing their way. Cancel must never save, and Save & Exit must always leave the screen.

**User story:** As an administrator, I want each key on the Update User screen to do a defined action, so that I can look up, save, clear or leave the screen.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **USPM-C08-N-01**: The system shall let the administrator look up a user, clear the form, or save changes and stay on the Update User screen. (restates USPM-REQ-F-069)
- **USPM-C08-N-02**: The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved. (restates USPM-REQ-F-070, USPM-REQ-F-071)
- **USPM-C08-N-03**: The system shall offer Cancel, which returns to the Admin menu without saving, wherever the administrator came from. (restates USPM-REQ-F-072)

## Requirements

### Requirement 1: USPM-REQ-F-069 (business rule)

**Business need (USPM-C08-N-01):** The system shall let the administrator look up a user, clear the form, or save changes and stay on the Update User screen.

**As built today:** When the administrator presses Enter, PF4 or PF5 on the Update User screen, the system shall look up the entered user on Enter, clear all fields on PF4, and save the changes and stay on the screen on PF5.

#### Acceptance criteria

1. When the administrator presses Enter, PF4 or PF5 on the Update User screen, the system shall look up the entered user on Enter, clear all fields on PF4, and save the changes and stay on the screen on PF5. (rules USPM-BR-080, USPM-BR-081)
2. GIVEN Key: PF4 WHEN the screen processes these inputs THEN User ID, names, password and user type are cleared, cursor on User ID (USPM-C08-AC-01; USPM-BR-080) *Legacy interaction: Enter, PF4, PF5, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Key: PF5; Last Name: changed WHEN the screen processes these inputs THEN The user is saved and the screen stays with the confirmation message (USPM-C08-AC-02; USPM-BR-080) *Legacy interaction: Enter, PF4, PF5, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: USPM-REQ-F-070 (legacy interaction)

**Business need (USPM-C08-N-02):** The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved.

**As built today:** When the administrator presses PF3 (Save & Exit), the system shall try to save the changes exactly as PF5 does and then return to the calling screen, or to the Admin menu (COADM01C) when there is no calling screen.

#### Acceptance criteria

1. When the administrator presses PF3 (Save & Exit), the system shall try to save the changes exactly as PF5 does and then return to the calling screen, or to the Admin menu (COADM01C) when there is no calling screen. (rules USPM-BR-082, USPM-BR-081)
2. GIVEN Update User was opened from the user list for USER0002 (first name 'John'), and the administrator has changed First Name to 'Jon' WHEN the administrator chooses Save & Exit THEN USER0002 is saved with first name 'Jon' and the user list is shown (USPM-C08-AC-04; USPM-BR-082, USPM-BR-081)
3. GIVEN Update User was opened with no calling screen recorded, and USER0002's First Name has been changed to 'Jon' WHEN the administrator chooses Save & Exit THEN USER0002 is saved with first name 'Jon' and the Admin menu is shown (USPM-C08-AC-05; USPM-BR-082)

### Requirement 3: USPM-REQ-F-071 (error handling)

**Business need (USPM-C08-N-02):** The system shall offer Save & Exit, which saves as Save does and then returns to the screen the administrator came from, or to the Admin menu when there is none. If the save is refused, it still leaves the screen and nothing is saved.

**As built today:** If PF3 is pressed and the save is refused (a required field is blank, nothing was changed, or the file update fails), then the system shall still return to the calling screen, so the changes are not saved and the error message is not seen.

#### Acceptance criteria

1. If PF3 is pressed and the save is refused (a required field is blank, nothing was changed, or the file update fails), then the system shall still return to the calling screen, so the changes are not saved and the error message is not seen. (rules USPM-BR-083)
2. GIVEN First Name: changed; Password: blank; Key: PF3 WHEN the Update User screen processes these inputs THEN 'Password can NOT be empty...' is never seen; the screen exits and the change is lost (USPM-C08-AC-03; USPM-BR-083) *Legacy interaction: PF3. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: USPM-REQ-F-072 (legacy interaction)

**Business need (USPM-C08-N-03):** The system shall offer Cancel, which returns to the Admin menu without saving, wherever the administrator came from.

**As built today:** When the administrator presses PF12 (Cancel) on the Update User screen, the system shall return to the Admin menu (COADM01C) without saving, whichever screen the administrator came from.

#### Acceptance criteria

1. When the administrator presses PF12 (Cancel) on the Update User screen, the system shall return to the Admin menu (COADM01C) without saving, whichever screen the administrator came from. (rules USPM-BR-084)
2. GIVEN Update User was opened from the user list for USER0002 (first name 'John'), and First Name has been changed to 'Jon' WHEN the administrator chooses Cancel THEN the Admin menu is shown and USER0002 still has first name 'John' (USPM-C08-AC-06; USPM-BR-084)
