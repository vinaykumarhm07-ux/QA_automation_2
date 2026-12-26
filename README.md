# Playwright + Python POM Automation Showcase

![Smoke Tests](https://github.com/vinaykumarhm07-ux/QA_automation_2/actions/workflows/smoke.yml/badge.svg)
![Regression Tests](https://github.com/vinaykumarhm07-ux/QA_automation_2/actions/workflows/regression.yml/badge.svg)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Python-2EAD33?logo=playwright&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-POM-0A9EDC?logo=pytest&logoColor=white)

End-to-end UI test automation suite covering **all 30 sections** of the [Automation Practice Playground](https://www.sreenidhirajakrishnan.com/practice), built with **Python**, **Playwright**, and **pytest** using the **Page Object Model (POM)**.

---

## Key Engineering Highlights

- **100% Playground Coverage (30 / 30 sections, 63 test cases):** Forms, buttons, dropdowns, locators, iFrames, open Shadow DOM, dynamic waits, AJAX, tables, native dialogs, modals, drag & drop, hover menus, tooltips, file upload/download, scroll, multiple tabs, auth simulation, stale elements, dynamic lists, network delays, flaky controls, keyboard, slider, date picker (valid, boundary, clear & invalid inputs), and resizable elements.
- **Sticky-Header & SPA-Safe Base Page:** Uses `wait_until="domcontentloaded"` (instead of `networkidle`) plus `scroll_center()` helpers so the site's sticky top navigation header never intercepts pointer events.
- **Web-First Assertions Only:** Zero arbitrary `time.sleep()` or `wait_for_timeout()` calls—relies on Playwright's auto-retrying `expect(...)` assertions throughout.
- **Shadow DOM & Stale Element Nuances:**
  - **Section 12 (Shadow DOM):** Playwright natively pierces open shadow roots without manual `shadowRoot` JavaScript.
  - **Section 22 (Stale Element):** Explicitly contrasts a raw `ElementHandle` (which becomes detached after DOM replacement, mirroring Selenium's `StaleElementReferenceException`) with Playwright's auto-re-querying `Locator`.
- **Deterministic Handling of Flaky Controls (Section 25):** Includes both a deterministic single-run contract check and a bounded retry recovery demo (`@pytest.mark.flaky_demo`).
- **Separate CI Pipelines & Bounded Parallelism:**
  - **`smoke.yml`** — fast PR & push gate running `pytest -m smoke -n 2`
  - **`regression.yml`** — full 30-section suite running `pytest -m regression -n 4` on `main`, nightly (`03:00 UTC`), and manual dispatch
  - Uses native **Node.js 24** actions (`@v7`) and pinned `requirements.txt` versions for reproducibility.
- **Clear Test Result Outputs & Visual Replay:** Every CI run records a `.webm` video and full Playwright trace for **every test** (plus failure screenshots), writes four consolidated artifacts under `reports/` (xdist-safe via controller hooks), and publishes the Markdown summary straight into GitHub Actions Step Summary:
  - `reports/test-results.md` — concise human-readable summary & per-test table
  - `reports/test-results.json` — machine-readable JSON results
  - `reports/junit.xml` — standard JUnit XML
  - `reports/report.html` — self-contained HTML report
  - `reports/videos/` — `.webm` video recordings for every test
  - `reports/traces/` — interactive Playwright `trace.zip` files (replay at https://trace.playwright.dev)

---

## Project Structure

```text
QA_automation_2/
├── .github/workflows/
│   ├── smoke.yml                         # Fast smoke pipeline (-m smoke -n 2)
│   └── regression.yml                    # Full regression pipeline (-m regression -n 4)
├── pages/
│   ├── base_page.py                      # Navigation, section helper, scroll_center()
│   ├── forms_page.py                     # Sections 01–04
│   ├── locators_dom_page.py              # Sections 05, 11, 12, 18, 22, 30
│   ├── dynamic_data_page.py              # Sections 06–08, 23–25
│   ├── interactions_page.py              # Sections 09–10, 13–17, 19–21
│   └── widgets_page.py                   # Sections 26–29
├── tests/
│   ├── test_01_forms_and_inputs.py       # Sections 01–04
│   ├── test_02_locators_and_dom.py       # Sections 05, 11, 12, 18, 22, 30
│   ├── test_03_dynamic_and_data.py       # Sections 06–08, 23–25
│   ├── test_04_interactions_and_flows.py # Sections 09–10, 13–17, 19–21
│   └── test_05_widgets.py                # Sections 26–29 (incl. date boundaries & invalid inputs)
├── test_data/
│   └── sample_upload.txt                 # Fixture file for Section 16 upload test
├── conftest.py                           # Fixtures, failure hooks, Markdown/JSON result writers
├── pytest.ini                            # Markers, HTML & JUnit XML report settings
└── requirements.txt                      # Pinned dependencies for reproducibility
```

---

## 30 / 30 Section Coverage Matrix

| # | Section | Page Object | Test Module |
|---|---------|-------------|-------------|
| 01 | Basic Form Elements (fill, submit, reset) | `FormsPage` | `test_01_forms_and_inputs.py` |
| 02 | Button Interactions (single, double, right, disabled, 3s delay, relabel) | `FormsPage` | `test_01_forms_and_inputs.py` |
| 03 | Checkboxes & Radio Buttons (select-all, radios, reveal text) | `FormsPage` | `test_01_forms_and_inputs.py` |
| 04 | Dropdowns (standard, multi, custom div, dynamic state) | `FormsPage` | `test_01_forms_and_inputs.py` |
| 05 | Locator Practice (all 9 strategies + XPath axes) | `LocatorsDomPage` | `test_02_locators_and_dom.py` |
| 06 | Dynamic Content (delayed appear, disappear, text, counter, inject) | `DynamicDataPage` | `test_03_dynamic_and_data.py` |
| 07 | Waits & Synchronisation (spinner, delayed text, progress bar, AJAX) | `DynamicDataPage` | `test_03_dynamic_and_data.py` |
| 08 | Table Automation (pagination, sort asc/desc, search filter) | `DynamicDataPage` | `test_03_dynamic_and_data.py` |
| 09 | Alerts (alert, confirm ok/cancel, prompt accept/cancel) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 10 | Modals (close via X, Close button, overlay click) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 11 | iFrame (form submission inside `srcdoc` iframe) | `LocatorsDomPage` | `test_02_locators_and_dom.py` |
| 12 | Shadow DOM (open shadow root input & submit) | `LocatorsDomPage` | `test_02_locators_and_dom.py` |
| 13 | Drag & Drop (native HTML5 drag-and-drop) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 14 | Hover Menu (reveal & verify submenu items) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 15 | Tooltip (hover reveal & text verification) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 16 | File Upload (`set_input_files`) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 17 | File Download (`expect_download` + filename & content check) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 18 | Hidden Elements (`display:none` + reveal) | `LocatorsDomPage` | `test_02_locators_and_dom.py` |
| 19 | Scroll Testing (1200px spacer scroll into viewport) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 20 | Multiple Windows (new tab lifecycle) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 21 | Authentication Simulation (invalid & valid login) | `InteractionsPage` | `test_04_interactions_and_flows.py` |
| 22 | Stale Element Simulation (`ElementHandle` vs. `Locator`) | `LocatorsDomPage` | `test_02_locators_and_dom.py` |
| 23 | Dynamic List (add & remove items) | `DynamicDataPage` | `test_03_dynamic_and_data.py` |
| 24 | Network Delay Simulation (`Idle` → `loading...` → `Response received`) | `DynamicDataPage` | `test_03_dynamic_and_data.py` |
| 25 | Random Fail / Flaky Elements (contract check + bounded retry) | `DynamicDataPage` | `test_03_dynamic_and_data.py` |
| 26 | Keyboard Actions (keys & ArrowUp/ArrowDown counter) | `WidgetsPage` | `test_05_widgets.py` |
| 27 | Slider (range input updates live value) | `WidgetsPage` | `test_05_widgets.py` |
| 28 | Date Picker (valid, 8 boundary dates, clear, 6 invalid inputs) | `WidgetsPage` | `test_05_widgets.py` |
| 29 | Resizable Element (mouse drag corner handle) | `WidgetsPage` | `test_05_widgets.py` |
| 30 | Complex DOM Structure (XPath axes & CSS combinators) | `LocatorsDomPage` | `test_02_locators_and_dom.py` |

---

## Getting Started

```bash
git clone https://github.com/vinaykumarhm07-ux/QA_automation_2.git
cd QA_automation_2
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

### Run Tests

```bash
# Smoke suite (bounded 2 workers)
pytest -m smoke -n 2

# Full regression suite across all 30 sections (bounded 4 workers)
pytest -m regression -n 4

# Record videos and full Playwright traces for every test (same as CI)
PW_TRACE=always pytest -m smoke -n 2 --video=on --output=reports/videos

# Save traces on failure only
PW_TRACE=1 pytest -m regression -n 4

# Replay a trace locally (or drag the .zip onto https://trace.playwright.dev)
playwright show-trace reports/traces/<test_name>_trace.zip

# Watch live on your own computer in a visible browser window
pytest -m smoke --headed --slowmo 300

# Lint
ruff check .
```

### Clear Result Output Files & Visual Replay

Every CI run generates consolidated outputs in `reports/` (retained for 7 days in GitHub Actions artifacts):
- `reports/test-results.md` — Markdown summary with pass rate, duration, and per-test table
- `reports/test-results.json` — structured JSON summary
- `reports/junit.xml` — JUnit XML report
- `reports/report.html` — self-contained HTML report
- `reports/videos/` — `.webm` video recordings for every test
- `reports/traces/` — interactive Playwright `trace.zip` files for every test (open in [Trace Viewer](https://trace.playwright.dev))
- `reports/screenshots/` — failure screenshots (created only when a test fails)

---

## License

MIT License — see [LICENSE](LICENSE).
