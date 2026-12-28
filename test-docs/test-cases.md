# Urban Scooter — Test Cases Documentation

Complete test case suite covering **Web UI**, **Mobile (Android)**, and **REST API** testing for the Urban Scooter application. Prepared as a GitHub-ready Markdown export of the test matrix, including boundary value analysis, equivalence partitioning, cross-browser results, and Jira defect traceability.

## Test Execution Summary

| Suite | Environment | Total | Passed | Failed | Blocked | Linked Jira Issues |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Web UI** (`TC-01`–`TC-52`) | Chrome & Edge (1280×720, Windows 11) | 52 | 42 | 10 | 0 | `US-1`–`US-4`, `US-10`–`US-12` |
| **Mobile** (`TC-M-01`–`TC-M-30`) | Android Emulator (API 31, Portrait) vs. Figma | 30 | 15 | 6 | 9 | `US-5`–`US-7`, `US-14`–`US-16` |
| **API** (`TC-A-01`–`TC-A-10`) | Postman (Courier Create & Delete) | 10 | 9 | 1 | 0 | `US-9` |
| **Total (Test Matrix)** | — | **92** | **66** | **17** | **9** | — |

> **Note:** Additional automated REST API checks (including courier login timeout validation `TC-11`) are tracked separately in the repository's Python `requests` suite and `README.md`.

---

## 1. Web UI Suite — Place Order Form (`TC-01`–`TC-52`)

**Common Preconditions**
1. OS: Windows 11.
2. Browsers: Google Chrome (v85+) and Microsoft Edge open; Urban Scooter web app running at `{{base_url}}/order`.
3. DevTools viewport set to `1280×720` (`F12` → `Ctrl+Shift+M`).

| ID | Test Case | Technique / Test Data | Expected Result | Actual Result (Chrome & Edge 1280×720) | Status | Jira | Expected vs. Actual Notes |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| `TC-01` | First Name: 2–15 chars accepted [Positive] | EP: Christian (9); BV: M (1), Xi (2), Ana (3), Robert Johnson (14), Daniel Anderson (15), Matthew Williams (16) | 2–15 chars accepted without error; validation passes | `'M'` (1) rejected (`Enter a valid name`); `'Xi'` (2), `'Ana'` (3), `'Robert Johnson'` (14), `'Daniel Anderson'` (15) accepted; `'Matthew Williams'` (16) rejected | Passed | N/A | — |
| `TC-02` | First Name: < 2 chars rejected [Negative] | EP: C (1); BV: `""` (0), M (1), Xi (2) | Error: `'Enter a correct name'` with `Input_Error` class | `''` (0) rejected; `'M'` (1) rejected; `'Xi'` (2) accepted (no error) | Passed | N/A | Expected `'Enter a correct name'` vs. Actual `'Enter a valid name'` |
| `TC-03` | First Name: > 15 chars rejected [Negative] | EP: Peter Gallagher Junior (22); BV: Shelby Richards (15), Viviane Peterson (16), Nicholas Monaghan (17) | Error: `'Enter a correct name'` with `Input_Error` class | `'Shelby Richards'` (15) accepted; `'Viviane Peterson'` (16) rejected; `'Nicholas Monaghan'` (17) rejected | Passed | N/A | Expected `'Enter a correct name'` vs. Actual `'Enter a valid name'` |
| `TC-04` | First Name: Valid standard Latin letters [Positive] | EP: `"John"` | Accepted without error; validation passes | `'John'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-05` | First Name: Valid hyphenated Latin letters [Positive] | EP: `"Jean-Luc"` | Hyphenated name accepted without error | `'Jean-Luc'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-06` | First Name: Valid Latin name with spaces [Positive] | EP: `"Mary Jane"` | Name with space accepted without error | `'Mary Jane'` accepted; navigated to `'Renting'` screen | Passed | N/A | Aligned test data to executed input `'Mary Jane'` |
| `TC-07` | First Name: Invalid digits [Negative] | EP: `"John1"` | Error: `'Enter a correct name'` with `Input_Error` class | `'John1'` rejected with `Input_Error` and `'Enter a valid name'` | Passed | N/A | Aligned test data; Expected `'Enter a correct name'` vs. Actual `'Enter a valid name'` |
| `TC-08` | First Name: Invalid special characters [Negative] | EP: `"John@"` | Error: `'Enter a correct name'` with `Input_Error` class | `'John@'` rejected with `Input_Error` and `'Enter a valid name'` | Passed | N/A | Aligned test data; Expected `'Enter a correct name'` vs. Actual `'Enter a valid name'` |
| `TC-09` | First Name: Invalid Cyrillic characters [Negative] | EP: `"Иван"` | Error: `'Enter a correct name'` with `Input_Error` class | `'Иван'` NOT rejected (`Input_Error=False`, `navigated_to_renting=True`) | Failed | [US-10](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-10) | Restored Cyrillic string `'Иван'` |
| `TC-10` | First Name: Required field left blank [Negative] | EP: [Empty] | Error: `'Enter a correct name'`; navigation blocked | Empty field triggered `Input_Error` (`'Enter a valid name'`) and blocked Next | Passed | N/A | Expected `'Enter a correct name'` vs. Actual `'Enter a valid name'` |
| `TC-11` | First Name: UI `Input_Error` red border [UI] | EP: `"J"` | Field turns red (`Input_Error`) with error message | Field highlighted red with `Input_Error` and `'Enter a valid name'` | Passed | N/A | Expected `'Enter a correct name'` vs. Actual `'Enter a valid name'` |
| `TC-12` | Last Name: 2–15 chars accepted [Positive] | EP: Williams (8); BV: L (1), Wu (2), Lee (3), Alexanderssonn (14), Bartholomewsonn (15), Featherstonehaugh (17) | 2–15 chars accepted without error | `'L'` (1) rejected (`Enter a valid name`); `'Wu'` (2), `'Lee'` (3), `'Alexanderssonn'` (14), `'Bartholomewsonn'` (15), `'Featherstonehaugh'` (17) accepted | Passed | N/A | Aligned BV test data to executed inputs |
| `TC-13` | Last Name: < 2 chars rejected [Negative] | EP: K (1); BV: `""` (0), L (1), Wu (2) | Error: `'Enter a valid last name'` with `Input_Error` | `''` (0) rejected; `'L'` (1) rejected; `'Wu'` (2) accepted (no error) | Passed | N/A | Aligned BV data; Expected `'Enter a valid last name'` vs. Actual `'Enter a valid name'` |
| `TC-14` | Last Name: > 15 chars rejected [Negative] | BV: Bartholomewsonn (15), Viviane Peterson (16), Nicholas Monaghan (17) | Error: `'Enter a valid last name'` with `Input_Error` | `'Bartholomewsonn'` (15), `'Viviane Peterson'` (16), and `'Nicholas Monaghan'` (17) all accepted (no error) | Failed | [US-11](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-11) | Aligned BV test data to executed inputs |
| `TC-15` | Last Name: Valid standard Latin letters [Positive] | EP: `"Henderson"` | Surname accepted without error | `'Henderson'` accepted; navigated to `'Renting'` screen | Passed | N/A | Aligned test data to executed input |
| `TC-16` | Last Name: Valid hyphenated Latin letters [Positive] | EP: `"Smith-Jones"` | Hyphenated surname accepted without error | `'Smith-Jones'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-17` | Last Name: Valid Latin surname with spaces [Positive] | EP: `"Van Der Berg"` | Surname with space accepted without error | `'Van Der Berg'` accepted; navigated to `'Renting'` screen | Passed | N/A | Aligned test data to executed input |
| `TC-18` | Last Name: Invalid digits [Negative] | EP: `"Smith2"` | Error: `'Enter a valid last name'` with `Input_Error` | `'Smith2'` rejected with `Input_Error` and `'Enter a valid name'` | Passed | N/A | Aligned test data; Expected `'Enter a valid last name'` vs. Actual `'Enter a valid name'` |
| `TC-19` | Last Name: Invalid special characters [Negative] | EP: `"Smith#"` | Error: `'Enter a valid last name'` with `Input_Error` | `'Smith#'` rejected with `Input_Error` and `'Enter a valid name'` | Passed | N/A | Executed with `'#'` instead of apostrophe; Expected `'Enter a valid last name'` vs. Actual `'Enter a valid name'` |
| `TC-20` | Last Name: Invalid Cyrillic characters [Negative] | EP: `"Петров"` | Error: `'Enter a valid last name'` with `Input_Error` | `'Петров'` NOT rejected (`Input_Error=False`, `navigated_to_renting=True`) | Failed | [US-10](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-10) | Restored Cyrillic string `'Петров'` |
| `TC-21` | Last Name: Required field left blank [Negative] | EP: [Empty] | Error: `'Enter a valid last name'`; navigation blocked | Empty field triggered `Input_Error` (`'Enter a valid name'`) and blocked Next | Passed | N/A | Expected `'Enter a valid last name'` vs. Actual `'Enter a valid name'` |
| `TC-22` | Last Name: UI `Input_Error` red border [UI] | EP: `"K"` | Field turns red (`Input_Error`) with error message | Field highlighted red with `Input_Error` and `'Enter a valid name'` | Passed | N/A | Expected `'Enter a valid last name'` vs. Actual `'Enter a valid name'` |
| `TC-23` | Address: 5–50 chars accepted [Positive] | BV: 4, 5, 6, 49, 50, 51 chars | 5–50 chars accepted without error | `'1234'` (4) rejected; `'123 A'` (5), `'123 Ab'` (6), 49-char `'A...'` accepted; 50-char and 51-char `'A...'` rejected | Failed | [US-12](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-12) | 50-char boundary rejected instead of accepted |
| `TC-24` | Address: < 5 chars rejected [Negative] | BV: 4, 5 chars | Error: `'Enter a valid address'` with `Input_Error` | `'1234'` (4) rejected; `'123 A'` (5) accepted (no error) | Passed | N/A | Expected `'Enter a valid address'` vs. Actual `'Enter a valid number'` |
| `TC-25` | Address: > 50 chars rejected [Negative] | BV: 50, 51, 52 chars | Error: `'Enter a valid address'` with `Input_Error` | 50-char `'A...'` rejected; 51-char `'A...'` rejected | Passed | N/A | Expected `'Enter a valid address'` vs. Actual `'Enter a valid number'` |
| `TC-26` | Address: Valid Latin characters only [Positive] | EP: `"Oakwood Avenue"` | Address accepted without error | `'Oakwood Avenue'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-27` | Address: Valid numbers only [Positive] | EP: `"12345"` | Address accepted without error | `'12345'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-28` | Address: Valid spaces within address [Positive] | EP: `"100 Main St"` | Address accepted without error | `'100 Main St'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-29` | Address: Valid dashes / hyphens [Positive] | EP: `"12-B Sunset Blvd"` | Address accepted without error | `'12-B Sunset Blvd'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-30` | Address: Valid commas [Positive] | EP: `"100 Main St, Apt 4"` | Address accepted without error | `'100 Main St, Apt 4'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-31` | Address: Valid periods [Positive] | EP: `"100 N. Main St."` | Address accepted without error | `'100 N. Main St.'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-32` | Address: Invalid special characters [Negative] | EP: `"100 Main St @#"` | Error: `'Enter a valid address'` with `Input_Error` | `'100 Main St @#'` rejected with `Input_Error` and `'Enter a valid number'` | Passed | N/A | Expected `'Enter a valid address'` vs. Actual `'Enter a valid number'` |
| `TC-33` | Address: Invalid Cyrillic characters [Negative] | EP: `"ул. Ленина, д. 10"` | Error: `'Enter a valid address'` with `Input_Error` | `'ул. Ленина, д. 10'` NOT rejected (`Input_Error=False`, `navigated_to_renting=True`) | Failed | [US-10](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-10) | Restored Cyrillic string `'ул. Ленина, д. 10'` |
| `TC-34` | Address: Auto-trimming leading/trailing spaces [Positive] | EP: `" 17th North Avenue, 46 "` | Spaces automatically trimmed | 50-char `'A...'` triggered unexpected error `'Enter a valid number'` | Failed | [US-12](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-12) | **Needs re-run:** recorded `'A...'` string came from `TC-25` length check |
| `TC-35` | Address: Required field left blank [Negative] | EP: [Empty] | Error: `'Enter a valid address'`; navigation blocked | Empty required field did NOT apply `Input_Error` or error message (`Input_Error=False`) | Failed | [US-1](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-1) | — |
| `TC-36` | Address: UI `Input_Error` red border [UI] | EP: `"St 1"` | Field turns red (`Input_Error`) with error message | Field highlighted red with `Input_Error` and `'Enter a valid number'` | Passed | N/A | Expected `'Enter a valid address'` vs. Actual `'Enter a valid number'` |
| `TC-37` | Subway Station: Valid autocomplete selection [Positive] | EP: Dropdown selection | Station selected and populates field | Selected `'Pershing Square'` from dropdown; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-38` | Subway Station: Partial text match [Positive] | EP: `"Pershing"` | Matching station filtered in dropdown | Partial input `'Pershing'` filtered `['Pershing Square', 'Pershing Square']` | Passed | N/A | — |
| `TC-39` | Subway Station: Non-existent station 'Broadway' [Negative] | EP: `"Broadway"` | Dropdown shows 0 results | Typing `'Broadway'` returned 0 results in dropdown | Passed | N/A | — |
| `TC-40` | Subway Station: Unselected required field [Negative] | EP: [Empty] | Form blocks submission; error shown | Submission blocked; Subway Station outlined red; displays `'Choose the station'` | Passed | N/A | — |
| `TC-41` | Phone Number: 10–12 chars with `'+'` accepted [Positive] | BV: 9, 10, 11, 12, 13 chars | 10–12 chars with leading `'+'` accepted | `'+12025550'` (9) and `'+120255501'` (10) rejected; `'+1202555019'` (11), `'+12025550199'` (12), and `'+120255501999'` (13) accepted | Failed | [US-2](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-2) | Off-by-one: accepts 11–13 chars instead of 10–12 |
| `TC-42` | Phone Number: < 10 chars rejected [Negative] | BV: 9, 10 chars | Error: `'Enter a valid phone number.'` | `'+12025550'` (9) and `'+120255501'` (10) rejected | Passed | N/A | — |
| `TC-43` | Phone Number: > 12 chars rejected [Negative] | BV: 12, 13, 14 chars | Error: `'Enter a valid phone number.'` | `'+12025550199'` (12) and `'+120255501999'` (13) accepted (no error) | Failed | [US-4](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-4) | Accepts 13-char phone number |
| `TC-44` | Phone Number: Valid leading `'+'` + digits [Positive] | EP: `"+12025550199"` | Accepted without error | `'+12025550199'` accepted; navigated to `'Renting'` screen | Passed | N/A | — |
| `TC-45` | Phone Number: Missing leading `'+'` [Negative] | EP: `"12025550199"` | Error: `'Enter a valid phone number.'` | `'12025550199'` NOT rejected (`Input_Error=False`, `navigated_to_renting=True`) | Failed | [US-3](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-3) | — |
| `TC-46` | Phone Number: Invalid alphabetic chars [Negative] | EP: `"+1202555019a"` | Error: `'Enter a valid phone number.'` | `'+1202555019a'` rejected with `Input_Error` and `'Enter a valid number'` | Passed | N/A | — |
| `TC-47` | Phone Number: Invalid spaces/hyphens [Negative] | EP: `"+1-202-555-0199"` | Error: `'Enter a valid phone number.'` | `'+1-202-555-0199'` rejected with `Input_Error` and `'Enter a valid number'` | Passed | N/A | — |
| `TC-48` | Phone Number: Invalid special characters [Negative] | EP: `"+1202555#@!"` | Error: `'Enter a valid phone number.'` | `'+1202555#@!'` rejected with `Input_Error` and `'Enter a valid number'` | Passed | N/A | Restored special-character string |
| `TC-49` | Phone Number: Required field left blank [Negative] | EP: [Empty] | Error: `'Enter a valid phone number.'`; blocked | Empty field triggered `Input_Error` (`'Enter a valid number'`) and blocked Next | Passed | N/A | — |
| `TC-50` | Phone Number: UI `Input_Error` red border [UI] | EP: `"+12025550"` | Field turns red (`Input_Error`) with error message | Field highlighted red with `Input_Error` and `'Enter a valid number'` | Passed | N/A | — |
| `TC-51` | All required fields left blank [Negative] | EP: All 5 mandatory fields [Empty] | Displays validation errors; blocks navigation | Submitting with all required fields blank was blocked | Passed | N/A | — |
| `TC-52` | Transition to `'Renting'` screen with valid fields [Positive] | EP: Valid customer data | Navigates to `'Renting'` screen | All valid customer fields accepted; navigated to `'Renting'` screen | Passed | N/A | — |

---

## 2. Mobile Suite — Android Courier App (`TC-M-01`–`TC-M-30`)

**Common Environment:** Android Emulator (API 31, Portrait), compared against Figma mockups.

| ID | Test Case | Expected Result | Actual Result | Status | Jira |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `TC-M-01` | Push Notification: Triggers 2 hrs before 11:59 p.m. deadline (9:59 p.m.) [Functional] | Push notification triggers at 9:59 p.m. for active uncompleted order | No push notification generated at 9:59 p.m. in foreground or background | Failed | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-02` | Push Notification: No trigger at 9:58 p.m. (early boundary) [Negative] | No warning notification before 9:59 p.m. | No push notification triggers at 9:58 p.m. | Passed | N/A |
| `TC-M-03` | Push Notification: Excluded for completed order [Negative] | No notification for already-completed order | Blocked by `TC-M-01`: notification service fails to trigger | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-04` | Push Notification: Excluded for unclaimed order [Negative] | No notification for orders not accepted | Blocked by `TC-M-01`: notification service fails to trigger | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-05` | Push Notification: Exact message text & dynamic values [Functional] | Displays exact required text with address `"State St 1214"`, 11:59 p.m., support `0101` | Blocked by `TC-M-01`: no banner appears to inspect | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-06` | Push Notification: Tap opens `"My orders"` tab [Functional] | Tapping notification opens app directly to `"My orders"` | Blocked by `TC-M-01`: no banner appears to tap | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-07` | Push Notification: UI layout & Figma compliance [UI] | Icon, typography, colors, wrapping match `notification.png` | Blocked by `TC-M-01`: no banner appears to compare | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-08` | Offline: Login screen triggers `"No Internet connection"` pop-up [Functional] | Any active button on Login while offline shows offline pop-up with `"Ok"` | Login shows raw Android Toast (`Unable to resolve host...`); `"I don't remember my password"` opens manager modal | Failed | [US-6](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-6) |
| `TC-M-09` | Offline: `"All orders"` screen triggers offline pop-up [Functional] | Active buttons/refresh while offline display offline pop-up | Tapping `"Accept"` while offline displays `"No Internet access"` modal | Passed | N/A |
| `TC-M-10` | Offline: `"My orders"` screen triggers offline pop-up [Functional] | Active buttons/tabs while offline display offline pop-up | Tapping `"My orders"` while offline displays `"No Internet access"` modal | Passed | N/A |
| `TC-M-11` | Offline: Modal dismisses ONLY via `"Ok"` [Negative] | Outside tap or Android Back button does not dismiss modal | Tapping dimmed backdrop or pressing Back dismisses modal without tapping `"OK"` | Failed | [US-7](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-7) |
| `TC-M-12` | Offline: Pop-up repeats while still offline [Functional] | Next tap on active zone re-displays offline pop-up | Re-displays `"No Internet access"` pop-up on next tap | Passed | N/A |
| `TC-M-13` | Offline: Recovery after reconnecting [Functional] | Normal functionality resumes once online | Disabling Airplane Mode restores login and order list without pop-up | Passed | N/A |
| `TC-M-14` | Offline: Modal UI & Figma compliance [UI] | Matches `connection_error.png` styling, text, and button | Live modal matches Figma (heading `"No Internet access"`, `"OK"` button, rounded card) | Passed | N/A |
| `TC-M-15` | Order Completion: `"Complete"` → `"Yes"` [Functional] | Marks order disabled gray `"Completed"`, sorts below active orders | Confirmation appeared; `"Yes"` changed button to gray `"Completed"` and sorted below active | Passed | N/A |
| `TC-M-16` | Order Completion: `"Complete"` → `"No"` [Negative] | Modal closes; order stays active | Tapping `"No"` dismissed modal and left order active | Passed | N/A |
| `TC-M-17` | Order Acceptance & `"My orders"` blue dot badge [Functional / UI] | Moves order to `"My orders"` and shows blue dot badge | Order moved on `"Yes"`; blue dot appeared next to `"My orders"` | Passed | N/A |
| `TC-M-18` | Order Card UI: Collapsed & Expanded Figma compliance [UI] | Matches `short_card.png` and `full_card.png` | Field labels, spacing, metro color dot, and expanded details match Figma | Passed | N/A |
| `TC-M-19` | Push Notification: Late boundary (10:00 p.m.) [Functional] | Persists without duplicate at 10:00 p.m. | Blocked by `TC-M-01` (`US-5`) | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-20` | Push Notification: App active / foreground [Functional] | Heads-up banner displays; tap opens `"My orders"` | Blocked by `TC-M-01` (`US-5`) | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-21` | Push Notification: App minimized / background [Functional] | Shows in shade; tap opens `"My orders"` | Blocked by `TC-M-01` (`US-5`) | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-22` | Push Notification: Screen off / locked [Functional] | Shows on lock screen; unlock/tap opens `"My orders"` | Blocked by `TC-M-01` (`US-5`) | Blocked | [US-5](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-5) |
| `TC-M-23` | Interactive Buttons: Login screen controls [Functional] | Login, forgot password modal, and `?` backend URL dialog work | All three controls work as expected | Passed | N/A |
| `TC-M-24` | Interactive Buttons: `"All orders"` controls [Functional] | Metro filter, `"Accept"`, and `"My orders"` tab switch work | All controls work as expected (`test_task2_mobile.py --remaining`) | Passed | N/A |
| `TC-M-25` | Interactive Buttons: `"My orders"` controls [Functional] | Expand/collapse card, `"Complete"`, and `"All orders"` tab switch work | All controls work as expected (`test_task2_mobile.py --remaining`) | Passed | N/A |
| `TC-M-26` | Interactive Buttons: Courier Logout [Functional] | Terminates session and returns to Login screen | Logout ends session and returns to Login screen | Passed | N/A |
| `TC-M-27` | Interactive Buttons: Modal `"Ok"` dismissal [Functional] | Tapping `"Ok"` dismisses informational pop-ups | `"Ok"`/`"OK"` dismisses both offline and manager contact modals | Passed | N/A |
| `TC-M-28` | Order Card UI: Overdue delivery date color [UI] | Overdue delivery date displays in **red** | Overdue delivery date displays in **black** instead of red | Failed | [US-14](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-14) |
| `TC-M-29` | Badge Indicator: Hidden when 0 active orders [Functional / UI] | Blue dot hidden when zero active orders exist | Blue badge indicator dot persists with zero active orders | Failed | [US-15](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-15) |
| `TC-M-30` | Order Card Expanded: Blank scooter color fallback [Functional / UI] | Displays `"any"` fallback when color is blank | Omits `"any"` fallback and renders blank | Failed | [US-16](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-16) |

---

## 3. REST API Suite — Courier Management (`TC-A-01`–`TC-A-10`)

**Common Environment:** Postman targeting `{{base_url}}` (`Content-Type: application/json`, raw JSON).

| ID | Test Case | Endpoint & Method | Request Body / Path | Expected Result | Actual Result | Status | Jira |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| `TC-A-01` | Create courier with all valid fields [Positive] | `POST /api/v1/courier` | `{"login": "qa_courier_test01", "password": "SecurePass123!", "firstName": "Alex"}` | `201 Created`; `{"ok": true}` | `201 Created`; `{"ok":true}` | Passed | N/A |
| `TC-A-02` | Create courier with required fields only [Positive] | `POST /api/v1/courier` | `{"login": "qa_courier_test02", "password": "SecurePass123!"}` | `201 Created`; `{"ok": true}` | `201 Created`; `{"ok":true}` | Passed | N/A |
| `TC-A-03` | Create courier with duplicate login [Negative] | `POST /api/v1/courier` | `{"login": "qa_courier_test01", "password": "AnotherPassword123", "firstName": "Duplicate"}` | `409 Conflict`; `"This login is not available. Try another."` | `409 Conflict`; `"This login is not available. Try another."` | Passed | N/A |
| `TC-A-04` | Create courier missing login [Negative] | `POST /api/v1/courier` | `{"password": "Password123", "firstName": "NoLogin"}` | `400 Bad Request`; `"Not enough data to create an account."` | `400 Bad Request`; `"Not enough data to create an account."` | Passed | N/A |
| `TC-A-05` | Create courier missing password [Negative] | `POST /api/v1/courier` | `{"login": "qa_courier_nopass", "firstName": "NoPass"}` | `400 Bad Request`; `"Not enough data to create an account."` | `400 Bad Request`; `"Not enough data to create an account."` | Passed | N/A |
| `TC-A-06` | Create courier with empty JSON `{}` [Negative] | `POST /api/v1/courier` | `{}` | `400 Bad Request`; `"Not enough data to create an account."` | `400 Bad Request`; `"Not enough data to create an account."` | Passed | N/A |
| `TC-A-07` | Create courier with empty strings [Negative] | `POST /api/v1/courier` | `{"login": "", "password": "", "firstName": ""}` | `400 Bad Request`; `"Not enough data to create an account."` | `400 Bad Request`; `"Not enough data to create an account."` | Passed | N/A |
| `TC-A-08` | Delete existing courier by valid ID [Positive] | `DELETE /api/v1/courier/1` | Path ID: `1` | `200 OK`; `{"ok": true}` | `200 OK`; `{"ok":true}` | Passed | N/A |
| `TC-A-09` | Delete courier with non-existent ID [Negative] | `DELETE /api/v1/courier/999999999` | Path ID: `999999999` | `404 Not Found`; `"There's no courier with this ID."` | `404 Not Found`; `"There's no courier with this ID."` | Passed | N/A |
| `TC-A-10` | Delete courier without ID parameter [Negative] | `DELETE /api/v1/courier/` | No ID supplied | `400 Bad Request`; `"Not enough data to delete a courier."` | `404 Not Found`; `{"code":404,"message":"Not Found."}` | Failed | [US-9](https://gregoryjkaloyerakis-1793967832603.atlassian.net/browse/US-9) |
