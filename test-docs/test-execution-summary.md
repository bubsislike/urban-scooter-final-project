# Urban Scooter — Test Execution Summary

Executive summary of QA test execution across **Web UI**, **Mobile (Android)**, and **REST API** suites for the Urban Scooter application (`urban-scooter-final-project`).

* **Project:** Urban Scooter — End-to-End QA Automation & Testing Suite
* **Test Matrix Version:** 1.2
* **QA Engineer:** Gregory Kaloyerakis
* **Test Execution Date:** November 2026
* **Related Docs:** [test-cases.md](./test-cases.md) · [bug-reports.md](./bug-reports.md)

## 1. Execution Metrics Overview

### Core Test Matrix Results (92 Test Cases)

| Suite | Environment | Total | Passed | Failed | Blocked | Pass Rate (Total) | Linked Defects |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Web UI** (`TC-01`–`TC-52`) | Chrome & Edge (1280×720, Windows 11) | 52 | 42 | 10 | 0 | 80.8% | `US-1`–`US-4`, `US-10`–`US-12` |
| **Mobile** (`TC-M-01`–`TC-M-30`) | Android Emulator (API 31, Portrait) vs. Figma | 30 | 15 | 6 | 9 | 50.0% *(71.4% executed)* | `US-5`–`US-7`, `US-14`–`US-16` |
| **REST API** (`TC-A-01`–`TC-A-10`) | Postman (`POST` / `DELETE /api/v1/courier`) | 10 | 9 | 1 | 0 | 90.0% | `US-9` |
| **Combined Total** | — | **92** | **66** | **17** | **9** | **71.7%** | **14 Jira Tickets** |

> **Note on Python `requests` API Suite:** Separate from the 10-case Postman matrix (`TC-A-01`–`TC-A-10`), the repository's automated Python `requests` suite executes **16 checks** (**14 passed, 2 failed**), adding coverage for `POST /api/v1/courier/login` (capturing the missing-password timeout defect **TC-11**) alongside the `DELETE /api/v1/courier/` missing-ID defect (**TC-16** / `US-9`).

## 2. Suite-by-Suite Findings

### Web UI — Place Order Form (`TC-01`–`TC-52`)

* **Result:** 42 passed, 10 failed across both **Google Chrome** and **Microsoft Edge** at `1280×720`.
* **Browser Parity:** Zero browser-specific divergences; every defect reproduced identically in Chrome and Edge.
* **Key Defects Found:**
  * `US-1` (`TC-35`): Blank required Address field does not trigger `Input_Error` styling or error message.
  * `US-2` (`TC-41`): Phone number length validation has an off-by-one boundary error (accepts 11–13 chars instead of 10–12).
  * `US-3` (`TC-45`): Phone number accepts digits without the required leading `+`.
  * `US-4` (`TC-43`): Phone number accepts 13 characters (exceeds 12-character limit).
  * `US-10` (`TC-09`, `TC-20`, `TC-33`): Non-Latin / Cyrillic characters are not rejected in First Name, Last Name, or Address fields.
  * `US-11` (`TC-14`): Last Name accepts > 15 characters without validation error.
  * `US-12` (`TC-23`, `TC-34`): Address 50-character upper boundary is rejected at 50 chars instead of accepted.
* **Follow-Up / QA Notes:**
  * **`TC-34` (Address auto-trimming):** Flagged for re-run; the recorded `'A...'` output appears copied from the length-boundary check (`TC-25`) rather than leading/trailing space trimming.
  * **Minor UI Copy Variance:** Several passing negative checks display `'Enter a valid name'` instead of `'Enter a correct name'` / `'Enter a valid last name'`, and `'Enter a valid number'` instead of `'Enter a valid address'`.

### Mobile — Android Courier App (`TC-M-01`–`TC-M-30`)

* **Result:** 15 passed, 6 failed, 9 blocked.
* **Core Blocker:** Push notification service failed to trigger at the 2-hour deadline threshold (`TC-M-01` / `US-5`), blocking **9 downstream notification tests** (`TC-M-03`–`TC-M-07`, `TC-M-19`–`TC-M-22`).
* **Additional Defects Found:**
  * `US-6` (`TC-M-08`): Offline Login screen displays a raw Android Toast (`Unable to resolve host...`) instead of the `"No Internet connection"` modal.
  * `US-7` (`TC-M-11`): Offline modal dismisses on outside tap or Android Back button instead of restricting dismissal to `"OK"`.
  * `US-14` (`TC-M-28`): Overdue delivery date renders in black instead of red.
  * `US-15` (`TC-M-29`): Blue `"My orders"` badge dot persists when zero active orders exist.
  * `US-16` (`TC-M-30`): Expanded order card omits the `"any"` fallback when scooter color preference is blank.
* **What Passed:** Order acceptance, completion confirmation/cancellation, Figma layout compliance for collapsed/expanded order cards and offline modal, connectivity recovery, and all interactive screen controls (`TC-M-23`–`TC-M-27`).

### REST API — Courier Management (`TC-A-01`–`TC-A-10` + Python Suite)

* **Result (Postman Matrix):** 9 passed, 1 failed (`TC-A-10` / `US-9`).
* **Standout Backend Defects:**
  * `US-9` (`TC-A-10` / `TC-16`): `DELETE /api/v1/courier/` with no ID returns `404 Not Found` instead of `400 Bad Request` (`"Not enough data to delete a courier."`).
  * **`TC-11` (Python `requests` suite):** `POST /api/v1/courier/login` hangs until timeout when password is omitted instead of returning `400 Bad Request`.

## 3. QA Workflow & Release Recommendation

* **Verification Approach:** Automated Selenium browser walkthroughs and screenshot evidence capture are paired with manual smoke verification prior to filing defects in Jira to minimize false positives.
* **Release Readiness:** **Hold / Conditional No-Go** for production release until the following high-priority items are resolved and re-tested:
  1. Push notification trigger failure (`US-5`) unblocking 9 mobile test cases.
  2. Login API timeout on missing password (`TC-11`) and missing-ID DELETE error handling (`US-9`).
  3. Order form validation defects (`US-1`, `US-2`, `US-3`, `US-4`, `US-10`, `US-11`, `US-12`).
  4. Re-execution of `TC-34` (Address whitespace trimming) to confirm accurate evidence.
