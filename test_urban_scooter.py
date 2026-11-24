import os
import csv
import time
from selenium import webdriver
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://cnt-50b865f4-9987-4b88-974b-022b722906f3.containerhub.tripleten-services.com"
ORDER_URL = f"{BASE_URL}/order"

DESKTOP = os.path.join(os.path.expanduser("~"), "Desktop")
SCREENSHOT_DIR = os.path.join(DESKTOP, "Failed Sprint 9 Task 1 screenshots")
RESULTS_CSV = os.path.join(DESKTOP, "task1_chrome_results.csv")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def create_chrome_driver():
    opts = ChromeOptions()
    opts.add_argument("--window-size=1296,840")
    opts.add_argument("--disable-gpu")
    driver = webdriver.Chrome(options=opts)

    # Set exact 1280x720 inner viewport via standard W3C window sizing
    driver.get("about:blank")
    deltas = driver.execute_script(
        "return [window.outerWidth - window.innerWidth, window.outerHeight - window.innerHeight];"
    )
    driver.set_window_size(1280 + int(deltas[0]), 720 + int(deltas[1]))
    return driver


def get_form_elements(driver):
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//input")))
    try:
        cookie_btn = driver.find_element(By.ID, "rcc-confirm-button")
        if cookie_btn.is_displayed():
            cookie_btn.click()
    except Exception:
        pass

    inputs = driver.find_elements(By.XPATH, "//form//input | //div[contains(@class,'Order_Form')]//input")
    if len(inputs) < 5:
        inputs = driver.find_elements(By.TAG_NAME, "input")

    next_btn = driver.find_element(By.XPATH, "//button[contains(text(),'Next')]")
    return inputs[0], inputs[1], inputs[2], inputs[3], inputs[4], next_btn


def select_subway(driver, subway_input, query: str, pick_first: bool = True):
    subway_input.click()
    subway_input.clear()
    if not query:
        return []
    subway_input.send_keys(query)
    time.sleep(0.4)
    options = driver.find_elements(
        By.XPATH,
        "//div[contains(@class,'select-search__select')]//button | //li[contains(@class,'select-search__row')]//button",
    )
    visible_texts = [o.text.strip() for o in options if o.is_displayed()]
    if pick_first and options:
        options[0].click()
        time.sleep(0.2)
    return visible_texts


def has_input_error(input_el) -> bool:
    try:
        cls = input_el.get_attribute("class") or ""
        if "Input_Error" in cls:
            return True
        parent_cls = input_el.find_element(By.XPATH, "./..").get_attribute("class") or ""
        return "Input_Error" in parent_cls
    except Exception:
        return False


def get_error_text(input_el) -> str:
    try:
        err = input_el.find_element(
            By.XPATH, "./following-sibling::div[contains(@class,'Input_ErrorMessage')]"
        )
        return err.text.strip()
    except Exception:
        return ""


def advanced_to_renting(driver) -> bool:
    try:
        body_text = driver.find_element(By.TAG_NAME, "body").text
        return any(k in body_text for k in ("Renting", "About rent", "Rental period", "Scooter color"))
    except Exception:
        return False


def fill_base_valid(driver, overrides=None):
    overrides = overrides or {}
    driver.get(ORDER_URL)
    fn, ln, addr, sub, ph, next_btn = get_form_elements(driver)

    vals = {
        "fn": overrides.get("fn", "Christian"),
        "ln": overrides.get("ln", "Henderson"),
        "addr": overrides.get("addr", "123 Main Street"),
        "sub": overrides.get("sub", "Pershing Square"),
        "pick_sub": overrides.get("pick_sub", True),
        "ph": overrides.get("ph", "+12025550199"),
    }

    if vals["fn"]:
        fn.send_keys(vals["fn"])
    if vals["ln"]:
        ln.send_keys(vals["ln"])
    if vals["addr"]:
        addr.send_keys(vals["addr"])
    sub_options = select_subway(driver, sub, vals["sub"], pick_first=vals["pick_sub"]) if vals["sub"] else []
    if vals["ph"]:
        ph.send_keys(vals["ph"])

    return fn, ln, addr, sub, ph, next_btn, sub_options


TEST_CASES = [
    ("TC-01", "fn", "valid_multi", ["M", "Xi", "Ana", "Robert Johnson", "Daniel Anderson", "Matthew Williams"]),
    ("TC-02", "fn", "invalid_multi", ["", "M", "Xi"]),
    ("TC-03", "fn", "invalid_multi", ["Shelby Richards", "Viviane Peterson", "Nicholas Monaghan"]),
    ("TC-04", "fn", "valid", "John"),
    ("TC-05", "fn", "valid", "Jean-Luc"),
    ("TC-06", "fn", "valid", "Mary Jane"),
    ("TC-07", "fn", "invalid", "John1"),
    ("TC-08", "fn", "invalid", "John@"),
    ("TC-09", "fn", "invalid", "   "),
    ("TC-10", "fn", "required", ""),
    ("TC-11", "fn", "error_ui", "C"),
    ("TC-12", "ln", "valid_multi", ["L", "Wu", "Lee", "Alexanderssonn", "Bartholomewsonn", "Featherstonehaugh"]),
    ("TC-13", "ln", "invalid_multi", ["", "L", "Wu"]),
    ("TC-14", "ln", "invalid_multi", ["Bartholomewsonn", "Viviane Peterson", "Nicholas Monaghan"]),
    ("TC-15", "ln", "valid", "Henderson"),
    ("TC-16", "ln", "valid", "Smith-Jones"),
    ("TC-17", "ln", "valid", "Van Der Berg"),
    ("TC-18", "ln", "invalid", "Smith2"),
    ("TC-19", "ln", "invalid", "Smith#"),
    ("TC-20", "ln", "invalid", "   "),
    ("TC-21", "ln", "required", ""),
    ("TC-22", "ln", "error_ui", "D"),
    ("TC-23", "addr", "valid_multi", ["1234", "123 A", "123 Ab", "A" * 49, "A" * 50, "A" * 51]),
    ("TC-24", "addr", "invalid_multi", ["1234", "123 A"]),
    ("TC-25", "addr", "invalid_multi", ["A" * 50, "A" * 51]),
    ("TC-26", "addr", "valid", "Oakwood Avenue"),
    ("TC-27", "addr", "valid", "12345"),
    ("TC-28", "addr", "valid", "100 Main St"),
    ("TC-29", "addr", "valid", "12-B Sunset Blvd"),
    ("TC-30", "addr", "valid", "100 Main St, Apt 4"),
    ("TC-31", "addr", "valid", "100 N. Main St."),
    ("TC-32", "addr", "invalid", "100 Main St @#"),
    ("TC-33", "addr", "invalid", "     "),
    ("TC-34", "addr", "valid", "A" * 50),
    ("TC-35", "addr", "required", ""),
    ("TC-36", "addr", "error_ui", "123"),
    ("TC-37", "sub", "subway_valid", "Pershing Square"),
    ("TC-38", "sub", "subway_partial", "Pershing"),
    ("TC-39", "sub", "subway_non_la", "Broadway"),
    ("TC-40", "sub", "required", ""),
    ("TC-41", "ph", "valid_multi", ["+12025550", "+120255501", "+1202555019", "+12025550199", "+120255501999"]),
    ("TC-42", "ph", "invalid_multi", ["+12025550", "+120255501"]),
    ("TC-43", "ph", "invalid_multi", ["+12025550199", "+120255501999"]),
    ("TC-44", "ph", "valid", "+12025550199"),
    ("TC-45", "ph", "invalid", "12025550199"),
    ("TC-46", "ph", "invalid", "+1202555019a"),
    ("TC-47", "ph", "invalid", "+1-202-555-0199"),
    ("TC-48", "ph", "invalid", "           "),
    ("TC-49", "ph", "required", ""),
    ("TC-50", "ph", "error_ui", "12345"),
    ("TC-51", "all", "all_blank", ""),
    ("TC-52", "all", "all_valid", ""),
    ("TC-53", "ln", "invalid", "Featherstonehaugh"),
]

RANGES = {"fn": (2, 15), "ln": (2, 15), "addr": (5, 50), "ph": (10, 12)}


def run_single_test(driver, tc_id: str, field: str, mode: str, data):
    fmap = {"fn": 0, "ln": 1, "addr": 2, "sub": 3, "ph": 4}

    if mode == "valid":
        els = fill_base_valid(driver, {field: data})
        els[5].click()
        time.sleep(0.3)
        passed = advanced_to_renting(driver)
        actual = (
            f"Passed: Input '{data}' accepted; navigated to 'Renting' screen without error."
            if passed
            else f"Failed: Input '{data}' triggered unexpected error '{get_error_text(els[fmap[field]])}'."
        )

    elif mode == "invalid":
        els = fill_base_valid(driver, {field: data})
        els[5].click()
        time.sleep(0.3)
        target = els[fmap[field]]
        blocked = not advanced_to_renting(driver)
        err_flag = has_input_error(target) if blocked else False
        err_msg = get_error_text(target) if blocked else ""
        passed = blocked and err_flag
        actual = (
            f"Passed: Input '{data}' rejected with Input_Error and message '{err_msg}'."
            if passed
            else f"Failed: Input '{data}' was NOT rejected (Input_Error={err_flag}, navigated_to_renting={not blocked})."
        )

    elif mode == "valid_multi":
        lo, hi = RANGES[field]
        notes, passed = [], True
        for val in data:
            els = fill_base_valid(driver, {field: val})
            els[5].click()
            time.sleep(0.25)
            target = els[fmap[field]]
            ok = advanced_to_renting(driver)
            notes.append(f"'{val}' ({len(val)}): {'Accepted' if ok else 'Rejected (' + get_error_text(target) + ')'}")
            if lo <= len(val) <= hi and not ok:
                passed = False
        actual = ("Passed: " if passed else "Failed: ") + "; ".join(notes)

    elif mode == "invalid_multi":
        lo, hi = RANGES[field]
        notes, passed = [], True
        for val in data:
            els = fill_base_valid(driver, {field: val})
            els[5].click()
            time.sleep(0.25)
            target = els[fmap[field]]
            blocked = not advanced_to_renting(driver)
            rejected = blocked and has_input_error(target)
            notes.append(f"'{val}' ({len(val)}): {'Rejected' if rejected else 'Accepted (No error)'}")
            if (len(val) < lo or len(val) > hi) and not rejected:
                passed = False
        actual = ("Passed: " if passed else "Failed: ") + "; ".join(notes)

    elif mode == "required":
        els = fill_base_valid(driver, {field: ""})
        els[5].click()
        time.sleep(0.3)
        target = els[fmap[field]]
        blocked = not advanced_to_renting(driver)
        err_flag = has_input_error(target) if blocked else False
        err_msg = get_error_text(target) if blocked else ""
        passed = blocked and err_flag
        actual = (
            f"Passed: Empty required field triggered Input_Error ('{err_msg}') and blocked Next."
            if passed
            else f"Failed: Empty required field did NOT apply Input_Error or error message (Input_Error={err_flag})."
        )

    elif mode == "error_ui":
        els = fill_base_valid(driver, {field: data})
        els[5].click()
        time.sleep(0.3)
        target = els[fmap[field]]
        blocked = not advanced_to_renting(driver)
        err_flag = has_input_error(target) if blocked else False
        err_msg = get_error_text(target) if blocked else ""
        passed = blocked and err_flag and bool(err_msg)
        actual = (
            f"Passed: Field highlighted red with Input_Error class and displayed '{err_msg}'."
            if passed
            else f"Failed: Missing Input_Error class or error message (Input_Error={err_flag}, msg='{err_msg}')."
        )

    elif mode == "subway_valid":
        els = fill_base_valid(driver, {"sub": data, "pick_sub": True})
        els[5].click()
        time.sleep(0.3)
        passed = advanced_to_renting(driver)
        actual = (
            f"Passed: Selected '{data}' from dropdown; navigated to 'Renting' screen."
            if passed
            else f"Failed: Could not submit with valid subway station '{data}'."
        )

    elif mode == "subway_partial":
        els = fill_base_valid(driver, {"sub": data, "pick_sub": True})
        matched = els[6]
        passed = len(matched) > 0
        actual = (
            f"Passed: Partial input '{data}' filtered dropdown options: {matched}."
            if passed
            else f"Failed: Partial input '{data}' returned no matching LA stations."
        )

    elif mode == "subway_non_la":
        els = fill_base_valid(driver, {"sub": data, "pick_sub": False})
        matched = els[6]
        passed = len(matched) == 0
        actual = (
            f"Passed: Typing non-LA station '{data}' returned 0 results in dropdown."
            if passed
            else f"Failed: Typing non-LA station '{data}' returned unexpected dropdown results: {matched}."
        )

    elif mode == "all_blank":
        els = fill_base_valid(driver, {"fn": "", "ln": "", "addr": "", "sub": "", "ph": ""})
        els[5].click()
        time.sleep(0.3)
        passed = not advanced_to_renting(driver)
        actual = (
            "Passed: Submitting with all required fields blank was blocked."
            if passed
            else "Failed: Form allowed navigation with all required fields blank."
        )

    elif mode == "all_valid":
        els = fill_base_valid(driver)
        els[5].click()
        time.sleep(0.3)
        passed = advanced_to_renting(driver)
        actual = (
            "Passed: All valid customer fields accepted; navigated to 'Renting' screen."
            if passed
            else "Failed: Valid order form submission did not navigate to 'Renting' screen."
        )

    else:
        passed, actual = False, "Unknown test mode"

    if not passed:
        driver.save_screenshot(os.path.join(SCREENSHOT_DIR, f"{tc_id}_Chrome.png"))

    return tc_id, passed, actual


if __name__ == "__main__":
    print(f"Running 53 Task 1 test cases in Google Chrome (1280x720) against:\n{ORDER_URL}\n")
    driver = create_chrome_driver()
    results = {}
    try:
        for tc_id, field, mode, data in TEST_CASES:
            try:
                _, passed, actual = run_single_test(driver, tc_id, field, mode, data)
            except Exception as exc:
                passed = False
                actual = f"Failed: Unexpected error ({type(exc).__name__}: {exc})"
                driver.save_screenshot(os.path.join(SCREENSHOT_DIR, f"{tc_id}_Chrome.png"))
            results[tc_id] = actual
            print(f"[Chrome] {tc_id}: {'PASS' if passed else 'FAIL'} -> {actual}")
    finally:
        driver.quit()

    with open(RESULTS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Actual Result in Chrome 1280x720"])
        for tc_id, _, _, _ in TEST_CASES:
            writer.writerow([tc_id, results[tc_id]])

    print(f"\nDone! Chrome results saved to: {RESULTS_CSV}")
    print(f"Failure screenshots saved to: {SCREENSHOT_DIR}")
    with open(RESULTS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Actual Result in Chrome 1280x720"])
        for tc_id, _, _, _ in TEST_CASES:
            writer.writerow([tc_id, results[tc_id]])

    passed_count = sum(1 for v in results.values() if v.startswith("Passed:"))
    failed_count = len(results) - passed_count
    print(f"\nSummary (Chrome 1280x720): {passed_count} passed, {failed_count} failed out of {len(TEST_CASES)} total.")

    print(f"\nDone! Chrome results saved to: {RESULTS_CSV}")
    print(f"Failure screenshots saved to: {SCREENSHOT_DIR}")