# Playwright + Python POM Automation Showcase

![Playwright QA Suite](https://github.com/vinaykumarhm07-ux/QA_automation_2/actions/workflows/ci.yml/badge.svg)
![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Python-2EAD33?logo=playwright&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-POM-0A9EDC?logo=pytest&logoColor=white)

End-to-end UI test automation suite covering **all 30 sections** of the [Automation Practice Playground](https://www.sreenidhirajakrishnan.com/practice), built with **Python**, **Playwright**, and **pytest** using the **Page Object Model (POM)**.

---

## Key Engineering Highlights

- **100% Playground Coverage (30 / 30 sections):** Forms, buttons, dropdowns, locators, iFrames, open Shadow DOM, dynamic waits, AJAX, tables, native dialogs, modals, drag & drop, hover menus, tooltips, file upload/download, scroll, multiple tabs, auth simulation, stale elements, dynamic lists, network delays, flaky controls, keyboard, slider, date picker, and resizable elements.
- **Sticky-Header & SPA-Safe Base Page:** Uses `wait_until="domcontentloaded"` (instead of `networkidle`) plus `scroll_center()` helpers so the site's sticky top navigation header never intercepts pointer events.
- **Web-First Assertions Only:** Zero arbitrary `time.sleep()` or `wait_for_timeout()` calls—relies on Playwright's auto-retrying `expect(...)` assertions throughout.
- **Shadow DOM & Stale Element Nuances:**
  - **Section 12 (Shadow DOM):** Playwright natively pierces open shadow roots without manual `shadowRoot` JavaScript.
  - **Section 22 (Stale Element):** Explicitly contrasts a raw `ElementHandle` (which becomes detached after DOM replacement, mirroring Selenium's `StaleElementReferenceException`) with Playwright's auto-re-querying `Locator`.
- **Deterministic Handling of Flaky Controls (Section 25):** Includes both a deterministic single-run contract check and a bounded retry recovery demo (`@pytest.mark.flaky_demo`).
- **Observability & CI:** Generates a self-contained HTML report (`reports/report.html`), captures failure screenshots and optional Playwright traces (`PW_TRACE=1`), lints with `ruff`, and runs on every push via GitHub Actions.

---

## Project Structure

```text
QA_automation_2/
├── .github/workflows/ci.yml              # GitHub Actions CI (lint + parallel run + artifacts)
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
│   └── test_05_widgets.py                # Sections 26–29
├── test_data/
│   └── sample_upload.txt                 # Fixture file for Section 16 upload test
├── conftest.py                           # Fixtures, viewport/download config, failure hooks
├── pytest.ini                            # Markers & self-contained HTML report settings
└── requirements.txt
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
| 28 | Date Picker (ISO date selection & echo) | `WidgetsPage` | `test_05_widgets.py` |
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
# Run full suite (all 30 sections)
pytest

# Run in parallel with pytest-xdist
pytest -n auto

# Run smoke subset
pytest -m smoke

# Run with Playwright traces enabled on failure
PW_TRACE=1 pytest -n auto

# Run headed or on another browser
pytest --headed --browser firefox

# Lint
ruff check .
```

After a run, open `reports/report.html` in a browser to inspect the self-contained HTML test report.

---

## License

MIT License — see [LICENSE](LICENSE).
