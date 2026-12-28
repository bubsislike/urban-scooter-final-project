# Urban Scooter — Bug Reports

Confirmed defects documented during QA testing across **Web UI**, **Mobile (Android)**, and **REST API** suites so reviewers can read every bug in full without Jira workspace access.

* **Related Docs:** [test-cases.md](./test-cases.md) · [test-execution-summary.md](./test-execution-summary.md)
* **QA Triage Workflow:** Ordered Selenium browser walkthroughs and screenshot evidence capture paired with manual smoke verification prior to filing in Jira.

## Defect Index

| Jira ID | Linked Test Case(s) | Suite | Summary | Severity | Status |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **US-1** | `TC-35` | Web UI | Blank required Address field shows no `Input_Error` styling or message | High | Open |
| **US-2** | `TC-41` | Web UI | Phone length validation off-by-one (accepts 11–13 chars instead of 10–12) | Medium | Open |
| **US-3** | `TC-45` | Web UI | Phone field accepts digits without the required leading `+` | Medium | Open |
| **US-4** | `TC-43` | Web UI | Phone field accepts 13 characters (exceeds 12-character max) | Medium | Open |
| **US-5** | `TC-M-01` *(blocks 9)* | Mobile | 2-hour deadline push notification never triggers at 9:59 p.m. | Critical | Open |
| **US-6** | `TC-M-08` | Mobile | Offline Login shows raw Android Toast instead of `"No Internet connection"` modal | High | Open |
| **US-7** | `TC-M-11` | Mobile | Offline modal dismisses via outside tap or Back button instead of only `"OK"` | Medium | Open |
| **US-9** | `TC-A-10` (`TC-16`) | REST API | `DELETE /api/v1/courier/` with missing ID returns `404` instead of `400` | Medium | Open |
| **US-10** | `TC-09`, `TC-20`, `TC-33` | Web UI | Cyrillic characters accepted in First Name, Last Name, and Address fields | Medium | Open |
| **US-11** | `TC-14` | Web UI | Last Name accepts more than 15 characters without validation error | Medium | Open |
| **US-12** | `TC-23` *(see note on `TC-34`)* | Web UI | Address 50-character upper boundary rejected instead of accepted | Medium | Open |
| **US-14** | `TC-M-28` | Mobile | Overdue delivery date renders in black instead of red | Low | Open |
| **US-15** | `TC-M-29` | Mobile | Blue `"My orders"` badge dot persists with zero active orders | Low | Open |
| **US-16** | `TC-M-30` | Mobile | Expanded order card omits `"any"` fallback when scooter color is blank | Low | Open |
| **TC-11** *(API)* | Python `requests` suite | REST API | `POST /api/v1/courier/login` hangs until timeout when password is omitted | High | Open |

---

## Web UI Defects (Chrome & Edge 1280×720)

All Web UI defects reproduced identically in **Google Chrome** and **Microsoft Edge** (`1280×720` viewport, Windows 11).

### US-1 — Blank Required Address Field Missing Validation Error
* **Linked Test Case:** `TC-35`
* **Steps to Reproduce:** Navigate to `{{base_url}}/order`. Leave **Address** empty, fill all other mandatory fields validly, and click **Next**.
* **Expected Result:** Form displays `Input_Error` red border and `'Enter a valid address'`; navigation is blocked.
* **Actual Result:** Empty required field did **not** apply `Input_Error` or display an error message (`Input_Error=False`).
* **Screenshot:** `screenshots/web-ui/us-1_address-blank-no-error.png` *(add screenshot file here)*

### US-2 — Phone Number Length Off-by-One Boundary Error
* **Linked Test Case:** `TC-41`
* **Steps to Reproduce:** On `{{base_url}}/order`, test boundary values 9, 10, 11, 12, and 13 characters with leading `+` in the **Phone** field.
* **Expected Result:** 10–12 characters accepted; 9 and 13 rejected.
* **Actual Result:** `'+12025550'` (9) and `'+120255501'` (10) rejected; `'+1202555019'` (11), `'+12025550199'` (12), and `'+120255501999'` (13) accepted.

### US-3 — Phone Number Accepted Without Leading `+`
* **Linked Test Case:** `TC-45`
* **Steps to Reproduce:** On `{{base_url}}/order`, enter `"12025550199"` (digits only, missing `+`) in **Phone** with valid data in other fields and click **Next**.
* **Expected Result:** Rejected with `Input_Error` and `'Enter a valid phone number.'`.
* **Actual Result:** Accepted without error (`Input_Error=False`, `navigated_to_renting=True`).

### US-4 — Phone Number Exceeding 12 Characters Accepted
* **Linked Test Case:** `TC-43`
* **Steps to Reproduce:** On `{{base_url}}/order`, enter `"+120255501999"` (13 chars) in **Phone** with valid remaining fields and click **Next**.
* **Expected Result:** Rejected with `Input_Error` and `'Enter a valid phone number.'`.
* **Actual Result:** Accepted without error.

### US-10 — Cyrillic Characters Accepted in Name and Address Fields
* **Linked Test Cases:** `TC-09` (First Name), `TC-20` (Last Name), `TC-33` (Address)
* **Steps to Reproduce:** On `{{base_url}}/order`, enter `'Иван'` (First Name), `'Петров'` (Last Name), or `'ул. Ленина, д. 10'` (Address) with valid data in remaining fields and click **Next**.
* **Expected Result:** Rejected with `Input_Error` styling and field-specific validation error.
* **Actual Result:** All three Cyrillic inputs passed validation (`Input_Error=False`, `navigated_to_renting=True`).

### US-11 — Last Name Accepts More Than 15 Characters
* **Linked Test Case:** `TC-14`
* **Steps to Reproduce:** On `{{base_url}}/order`, test Last Name boundary values `'Bartholomewsonn'` (15), `'Viviane Peterson'` (16), and `'Nicholas Monaghan'` (17).
* **Expected Result:** 16- and 17-character values rejected with `Input_Error`.
* **Actual Result:** All three values (15, 16, and 17 chars) were accepted without error.

### US-12 — Address 50-Character Boundary Rejected
* **Linked Test Case:** `TC-23` *(see QA note on `TC-34`)*
* **Steps to Reproduce:** On `{{base_url}}/order`, enter a 50-character string in **Address** with valid data in remaining fields and click **Next**.
* **Expected Result:** 5–50 characters accepted without error.
* **Actual Result:** 49 characters accepted; **50 characters rejected** with `'Enter a valid number'`.
* **QA Note (`TC-34`):** Re-run leading/trailing space trimming separately—the recorded `'A...'` output in `TC-34` came from the length-boundary check (`TC-25`).

---

## Mobile Defects (Android Emulator API 31, Portrait)

### US-5 — 2-Hour Delivery Deadline Push Notification Fails to Trigger *(Critical Blocker)*
* **Linked Test Case:** `TC-M-01` *(blocks `TC-M-03`–`TC-M-07`, `TC-M-19`–`TC-M-22` — 9 cases total)*
* **Steps to Reproduce:** Accept an uncompleted order due today (`11:59 p.m.`). Disable automatic time on Android API 31 emulator and advance clock from `9:58 p.m.` to `9:59 p.m.` (foreground or background).
* **Expected Result:** Push notification fires at `9:59 p.m.` warning 2 hours remain before `11:59 p.m.`.
* **Actual Result:** No push notification is generated in foreground or background.

### US-6 — Offline Login Screen Shows Raw Android Toast
* **Linked Test Case:** `TC-M-08`
* **Steps to Reproduce:** Turn on Airplane Mode on Login screen. Enter valid credentials and tap **Login**; then tap **"I don't remember my password"**.
* **Expected Result:** `"No Internet connection"` pop-up modal appears with `"Ok"` button.
* **Actual Result:** Tapping **Login** displays raw Android Toast (`Unable to resolve host...`), and tapping forgot password opens the `"Contact the manager: 0101"` modal.

### US-7 — Offline Modal Dismisses Without Tapping "OK"
* **Linked Test Case:** `TC-M-11`
* **Steps to Reproduce:** Trigger the `"No Internet access"` modal while offline. Tap the dimmed backdrop outside the modal or press the Android Back button.
* **Expected Result:** Modal remains open until `"Ok"` is tapped.
* **Actual Result:** Outside tap and Android Back button both dismiss the modal.

### US-14 — Overdue Delivery Date Displays in Black Instead of Red
* **Linked Test Case:** `TC-M-28`
* **Steps to Reproduce:** View an accepted, uncompleted overdue order card in **"My orders"**.
* **Expected Result:** Overdue delivery date text renders in **red**.
* **Actual Result:** Delivery date text renders in **black**.

### US-15 — Blue "My orders" Badge Dot Persists With Zero Active Orders
* **Linked Test Case:** `TC-M-29`
* **Steps to Reproduce:** Complete all active orders (or log in with zero accepted orders) and inspect the **"My orders"** tab header.
* **Expected Result:** Blue badge indicator dot is hidden.
* **Actual Result:** Blue badge indicator dot remains visible.

### US-16 — Expanded Order Card Omits "any" Fallback for Blank Scooter Color
* **Linked Test Case:** `TC-M-30`
* **Steps to Reproduce:** Expand an order card where the customer left scooter color preference blank.
* **Expected Result:** Color field displays `"any"`.
* **Actual Result:** Color field displays blank.

---

## REST API Defects

### US-9 — `DELETE /api/v1/courier/` Missing ID Returns 404 Instead of 400
* **Linked Test Case:** `TC-A-10` (Postman) / `TC-16` (Python `requests` suite)
* **Steps to Reproduce:** Send `DELETE {{base_url}}/api/v1/courier/` with no trailing courier ID and empty body.
* **Expected Result:** `400 Bad Request` — `{"code": 400, "message": "Not enough data to delete a courier."}`
* **Actual Result:** `404 Not Found` — `{"code": 404, "message": "Not Found."}`

### TC-11 — `POST /api/v1/courier/login` Hangs Until Timeout on Missing Password
* **Source:** Automated Python `requests` suite (separate from the 10-case Postman matrix)
* **Steps to Reproduce:** Send `POST {{base_url}}/api/v1/courier/login` with a valid login and omitted password.
* **Expected Result:** `400 Bad Request` returned promptly.
* **Actual Result:** Request hangs until client timeout with no HTTP error response.

---

## Minor Observations (Non-Blocking UI Copy)

* **First Name / Last Name validation copy:** Passing negative cases expected `'Enter a correct name'` or `'Enter a valid last name'`, while the app consistently renders `'Enter a valid name'`.
* **Address validation copy:** Passing negative cases expected `'Enter a valid address'`, while the app renders `'Enter a valid number'`.
