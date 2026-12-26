"""Shared pytest fixtures for Playwright QA automation tests."""

from __future__ import annotations

import logging
import os
from collections.abc import Generator
from pathlib import Path

import pytest
from playwright.sync_api import BrowserContext, Page
from playwright.sync_api import Error as PlaywrightError

from pages.dynamic_data_page import DynamicDataPage
from pages.forms_page import FormsPage
from pages.interactions_page import InteractionsPage
from pages.locators_dom_page import LocatorsDomPage
from pages.widgets_page import WidgetsPage

PRACTICE_URL = os.getenv("BASE_URL", "https://www.sreenidhirajakrishnan.com/practice")
PROJECT_ROOT = Path(__file__).resolve().parent
TEST_DATA_DIR = PROJECT_ROOT / "test_data"
REPORTS_DIR = PROJECT_ROOT / "reports"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    """Configure consistent desktop viewport and enable downloads."""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 900},
        "accept_downloads": True,
    }


@pytest.fixture(autouse=True)
def capture_trace_on_failure(
    request: pytest.FixtureRequest,
    context: BrowserContext,
    page: Page,
) -> Generator[None, None, None]:
    """Record a Playwright trace and screenshot whenever a test fails."""
    tracing_enabled = os.getenv("PW_TRACE", "0") == "1"
    if tracing_enabled:
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield

    rep_call = getattr(request.node, "rep_call", None)
    failed = bool(rep_call and rep_call.failed)

    if failed:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = request.node.nodeid.replace("/", "_").replace("::", "__")
        try:
            page.screenshot(path=str(REPORTS_DIR / f"{safe_name}.png"), full_page=False)
        except PlaywrightError as exc:
            logging.getLogger(__name__).warning("Could not capture failure screenshot: %s", exc)
        if tracing_enabled:
            context.tracing.stop(path=str(REPORTS_DIR / f"{safe_name}_trace.zip"))
    elif tracing_enabled:
        context.tracing.stop()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """Attach test phase outcome onto the pytest node for failure artifact hooks."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture
def practice_url() -> str:
    """Return the configured target playground URL."""
    return PRACTICE_URL


@pytest.fixture
def sample_upload_file() -> Path:
    """Return path to the test fixture file used for upload tests."""
    return TEST_DATA_DIR / "sample_upload.txt"


@pytest.fixture
def forms_page(page: Page, practice_url: str) -> FormsPage:
    """Opened page object covering Sections 01–04."""
    pom = FormsPage(page, practice_url)
    pom.open()
    return pom


@pytest.fixture
def locators_dom_page(page: Page, practice_url: str) -> LocatorsDomPage:
    """Opened page object covering Sections 05, 11, 12, 18, 22, and 30."""
    pom = LocatorsDomPage(page, practice_url)
    pom.open()
    return pom


@pytest.fixture
def dynamic_data_page(page: Page, practice_url: str) -> DynamicDataPage:
    """Opened page object covering Sections 06–08 and 23–25."""
    pom = DynamicDataPage(page, practice_url)
    pom.open()
    return pom


@pytest.fixture
def interactions_page(page: Page, practice_url: str) -> InteractionsPage:
    """Opened page object covering Sections 09–10, 13–17, and 19–21."""
    pom = InteractionsPage(page, practice_url)
    pom.open()
    return pom


@pytest.fixture
def widgets_page(page: Page, practice_url: str) -> WidgetsPage:
    """Opened page object covering Sections 26–29."""
    pom = WidgetsPage(page, practice_url)
    pom.open()
    return pom
