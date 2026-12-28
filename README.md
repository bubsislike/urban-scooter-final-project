# Urban Scooter — Full-Stack QA Automation Suite

Automated Web UI, mobile environment, and REST API test suites for the **Urban Scooter** delivery application, built in Python to validate order form validation rules, Android emulator configuration, and courier API endpoints.

## Tech Stack
* **Language:** Python 3.13
* **Web UI Automation:** Selenium WebDriver, Pytest (parametrized tests, fixtures), webdriver-manager
* **API Automation:** Python requests
* **Mobile Environment:** Android Studio Emulator / ADB
* **Defect Tracking:** Jira

## Repository Structure
* `conftest.py` — Pytest configuration and shared fixture setup for browser test execution.
* `test_urban_scooter.py` — 42 automated Web UI tests (`TC-01`–`TC-42`) covering boundary value analysis, field validation (First Name, Last Name, Address auto-trim, Subway Station dropdown, Phone format), and multi-step navigation on the `/order` workflow.
* `task2_mobile_setup.py` — Automated environment and device configuration script for Android mobile testing.
* `run_api_tests.py` — 16-case REST API test runner (`TC-01`–`TC-16`) validating `POST /api/v1/courier`, `POST /api/v1/courier/login`, and `DELETE /api/v1/courier/:id` across positive, boundary, and negative scenarios.
* `requirements.txt` — Python package dependencies.

## Setup & Execution

1. **Clone the repository and create a virtual environment:**

        git clone https://github.com/bubsislike/urban-scooter-final-project.git
        cd urban-scooter-final-project
        python -m venv .venv

2. **Activate the virtual environment and install dependencies:**

        .\.venv\Scripts\Activate.ps1
        pip install -r requirements.txt

3. **Run the test suites:**

        pytest test_urban_scooter.py -v
        python run_api_tests.py

## Key Defects Uncovered by API Automation
Running `run_api_tests.py` (14 passed, 2 failed) isolated two backend validation defects logged in Jira:
1. **`POST /api/v1/courier/login` Server Hang (`TC-11`):** Omitting the mandatory `password` field causes the server to hang until client timeout instead of returning `400 Bad Request` (`{"code": 400, "message": "Not enough data to log in."}`).
2. **`DELETE /api/v1/courier/` Missing ID Status Mismatch (`TC-16`):** Sending a `DELETE` request without a courier `:id` path parameter returns `404 Not Found` instead of `400 Bad Request` (`{"code": 400, "message": "Not enough data to delete a courier."}`).

# Urban Scooter — QA Documentation & Test Artifacts

> Drop-in section for your `urban-scooter-final-project` `README.md` (or use as a standalone QA docs index).

All test cases, execution metrics, and confirmed defects are documented directly in this repository so reviewers can inspect full traceability without Jira workspace access:

* **[Test Execution Summary](./test-docs/test-execution-summary.md)** — Suite metrics, Chrome/Edge parity, Android API 31 emulator findings, and release recommendation.
* **[Full Test Matrix (92 Cases)](./test-docs/test-cases.md)** — Web UI (`TC-01`–`TC-52`), Android Courier App vs. Figma (`TC-M-01`–`TC-M-30`), and Postman REST API (`TC-A-01`–`TC-A-10`).
* **[Confirmed Bug Reports (15 Defects)](./test-docs/bug-reports.md)** — Severity-ranked defect log (`US-1`–`US-16` & `TC-11`), including 1 Critical blocker (`US-5`) and 3 High-severity defects (`US-1`, `US-6`, `TC-11`).

## Execution Snapshot

| Suite | Environment | Total | Passed | Failed | Blocked | Pass Rate | Linked Defects |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Web UI** (`TC-01`–`TC-52`) | Chrome & Edge (1280×720, Windows 11) | 52 | 42 | 10 | 0 | 80.8% | `US-1`–`US-4`, `US-10`–`US-12` |
| **Mobile** (`TC-M-01`–`TC-M-30`) | Android Emulator (API 31, Portrait) vs. Figma | 30 | 15 | 6 | 9 | 50.0% *(71.4% executed)* | `US-5`–`US-7`, `US-14`–`US-16` |
| **REST API** (`TC-A-01`–`TC-A-10`) | Postman (`POST` / `DELETE /api/v1/courier`) | 10 | 9 | 1 | 0 | 90.0% | `US-9` |
| **Python `requests` API Suite** | Automated (`pytest`) | **16** | **14** | **2** | **0** | **87.5%** | `US-9` (`TC-16`), `TC-11` |

## Defect Triage Workflow

Ordered Selenium browser walkthroughs and screenshot evidence capture are paired with manual smoke verification prior to filing in Jira to eliminate false positives.



# Urban Scooter — QA Documentation & Test Artifacts

> Drop-in section for your `urban-scooter-final-project` `README.md` (or use as a standalone QA docs index).

All test cases, execution metrics, and confirmed defects are documented directly in this repository so reviewers can inspect full traceability without Jira workspace access:

* **[Test Execution Summary](./test-docs/test-execution-summary.md)** — Suite metrics, Chrome/Edge parity, Android API 31 emulator findings, and release recommendation.
* **[Full Test Matrix (92 Cases)](./test-docs/test-cases.md)** — Web UI (`TC-01`–`TC-52`), Android Courier App vs. Figma (`TC-M-01`–`TC-M-30`), and Postman REST API (`TC-A-01`–`TC-A-10`).
* **[Confirmed Bug Reports (15 Defects)](./test-docs/bug-reports.md)** — Severity-ranked defect log (`US-1`–`US-16` & `TC-11`), including 1 Critical blocker (`US-5`) and 3 High-severity defects (`US-1`, `US-6`, `TC-11`).

## Execution Snapshot

| Suite | Environment | Total | Passed | Failed | Blocked | Pass Rate | Linked Defects |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Web UI** (`TC-01`–`TC-52`) | Chrome & Edge (1280×720, Windows 11) | 52 | 42 | 10 | 0 | 80.8% | `US-1`–`US-4`, `US-10`–`US-12` |
| **Mobile** (`TC-M-01`–`TC-M-30`) | Android Emulator (API 31, Portrait) vs. Figma | 30 | 15 | 6 | 9 | 50.0% *(71.4% executed)* | `US-5`–`US-7`, `US-14`–`US-16` |
| **REST API** (`TC-A-01`–`TC-A-10`) | Postman (`POST` / `DELETE /api/v1/courier`) | 10 | 9 | 1 | 0 | 90.0% | `US-9` |
| **Python `requests` API Suite** | Automated (`pytest`) | **16** | **14** | **2** | **0** | **87.5%** | `US-9` (`TC-16`), `TC-11` |

## Defect Triage Workflow

Ordered Selenium browser walkthroughs and screenshot evidence capture are paired with manual smoke verification prior to filing in Jira to eliminate false positives.

