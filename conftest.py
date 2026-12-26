"""Shared pytest fixtures and xdist-safe result summary reporting."""

from __future__ import annotations

import json
import logging
import os
import time
from collections.abc import Generator
from datetime import UTC, datetime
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
REPORTS_DIR = Path(os.getenv("REPORTS_DIR", str(PROJECT_ROOT / "reports")))

_OUTCOME_PRIORITY = {"passed": 1, "skipped": 2, "xfailed": 2, "xpassed": 3, "failed": 4, "error": 5}
_SESSION_START_TIME = 0.0
_SESSION_START_ISO = ""
_COLLECTED_RESULTS: dict[str, dict[str, object]] = {}


def _is_controller(config: pytest.Config) -> bool:
    """Return True for the main pytest process (False on xdist workers)."""
    return not hasattr(config, "workerinput")


def pytest_sessionstart(session: pytest.Session) -> None:
    """Reset consolidated results state on the controller process."""
    global _SESSION_START_TIME, _SESSION_START_ISO
    if _is_controller(session.config):
        _SESSION_START_TIME = time.monotonic()
        _SESSION_START_ISO = datetime.now(UTC).isoformat(timespec="seconds")
        _COLLECTED_RESULTS.clear()


def pytest_runtest_logreport(report: pytest.TestReport) -> None:
    """Capture final per-test outcomes (xdist automatically forwards to controller)."""
    outcome: str | None = None
    if report.when == "call":
        if getattr(report, "wasxfail", False):
            outcome = "xpassed" if report.passed else "xfailed"
        elif report.passed:
            outcome = "passed"
        elif report.failed:
            outcome = "failed"
        elif report.skipped:
            outcome = "skipped"
    elif report.when == "setup":
        if report.failed:
            outcome = "error"
        elif report.skipped:
            outcome = "skipped"
    elif report.when == "teardown" and report.failed:
        outcome = "error"

    if outcome is None:
        return

    nodeid = report.nodeid
    existing = _COLLECTED_RESULTS.get(nodeid)
    duration = float(existing["duration_s"]) + report.duration if existing else report.duration
    error_message = ""
    if report.failed:
        longrepr = getattr(report, "longreprtext", "") or str(report.longrepr)
        error_message = longrepr.strip().splitlines()[-1][:300] if longrepr.strip() else "Failed"

    if existing is None or _OUTCOME_PRIORITY[outcome] >= _OUTCOME_PRIORITY[str(existing["status"])]:
        _COLLECTED_RESULTS[nodeid] = {
            "test": nodeid,
            "status": outcome,
            "duration_s": round(duration, 2),
            "error": error_message or (str(existing["error"]) if existing else ""),
        }
    else:
        existing["duration_s"] = round(duration, 2)


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Write clear Markdown and JSON result summary files after the run completes."""
    if not _is_controller(session.config):
        return

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    results = sorted(_COLLECTED_RESULTS.values(), key=lambda r: str(r["test"]))
    counts = {
        "total": len(results),
        "passed": sum(1 for r in results if r["status"] == "passed"),
        "failed": sum(1 for r in results if r["status"] in {"failed", "error"}),
        "skipped": sum(1 for r in results if r["status"] in {"skipped", "xfailed"}),
        "xpassed": sum(1 for r in results if r["status"] == "xpassed"),
    }
    duration_s = round(time.monotonic() - _SESSION_START_TIME, 2)
    pass_rate = round((counts["passed"] / counts["total"] * 100), 1) if counts["total"] else 0.0
    suite_label = os.getenv("SUITE_NAME", "Playwright QA Suite")
    finished_iso = datetime.now(UTC).isoformat(timespec="seconds")

    payload = {
        "suite": suite_label,
        "target_url": PRACTICE_URL,
        "started_at": _SESSION_START_ISO,
        "finished_at": finished_iso,
        "duration_s": duration_s,
        "exit_code": int(exitstatus),
        "summary": {**counts, "pass_rate_pct": pass_rate},
        "results": results,
    }
    json_path = REPORTS_DIR / "test-results.json"
    json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    status_icon = {
        "passed": "PASS",
        "failed": "FAIL",
        "error": "ERROR",
        "skipped": "SKIP",
        "xfailed": "XFAIL",
        "xpassed": "XPASS",
    }
    lines = [
        f"# {suite_label} — Test Results",
        "",
        f"- **Target:** {PRACTICE_URL}",
        f"- **Run UTC:** `{_SESSION_START_ISO}` → `{finished_iso}`",
        f"- **Duration:** `{duration_s:.2f}s`",
        (
            f"- **Result:** **{counts['passed']}/{counts['total']} passed ({pass_rate}%)** | "
            f"Failed: **{counts['failed']}** | Skipped: **{counts['skipped']}**"
        ),
        "",
    ]

    failures = [r for r in results if r["status"] in {"failed", "error"}]
    if failures:
        lines.extend(["## Failures", ""])
        for row in failures:
            lines.append(f"- `{row['test']}` — {row['error']}")
        lines.append("")

    lines.extend(
        [
            "## Per-Test Breakdown",
            "",
            "| Status | Test | Duration |",
            "|--------|------|----------|",
        ]
    )
    for row in results:
        label = status_icon.get(str(row["status"]), str(row["status"]).upper())
        lines.append(f"| {label} | `{row['test']}` | {row['duration_s']:.2f}s |")
    lines.append("")

    if (REPORTS_DIR / "videos").exists() or (REPORTS_DIR / "traces").exists():
        lines.extend(
            [
                "## Visual Replay",
                "",
                "- **Videos:** Download the workflow artifact and play `.webm` files under `videos/`.",
                (
                    "- **Traces:** Open any `.zip` under `traces/` at https://trace.playwright.dev "
                    "or run `playwright show-trace reports/traces/<file>_trace.zip`."
                ),
                "",
            ]
        )

    md_path = REPORTS_DIR / "test-results.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    """Configure consistent desktop viewport and enable downloads."""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 900},
        "accept_downloads": True,
    }


def _safe_artifact_name(nodeid: str) -> str:
    """Convert a pytest nodeid into a cross-platform-safe filename stem."""
    return (
        nodeid.replace("/", "_")
        .replace("::", "__")
        .replace("[", "_")
        .replace("]", "")
        .replace(" ", "_")
    )


@pytest.fixture(autouse=True)
def capture_trace_on_failure(
    request: pytest.FixtureRequest,
    context: BrowserContext,
    page: Page,
) -> Generator[None, None, None]:
    """Record Playwright traces and failure screenshots.

    ``PW_TRACE`` modes:
      - ``0`` / ``off`` (default): disabled
      - ``1`` / ``on-failure`` / ``retain-on-failure``: save trace on failure only
      - ``always`` / ``on``: save trace for every test (full visual replay)
    """
    trace_mode = os.getenv("PW_TRACE", "0").strip().lower()
    save_always = trace_mode in {"always", "on"}
    save_on_failure = save_always or trace_mode in {"1", "on-failure", "retain-on-failure"}
    tracing_enabled = save_on_failure

    if tracing_enabled:
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield

    rep_setup = getattr(request.node, "rep_setup", None)
    rep_call = getattr(request.node, "rep_call", None)
    failed = bool((rep_setup and rep_setup.failed) or (rep_call and rep_call.failed))
    safe_name = _safe_artifact_name(request.node.nodeid)

    if failed:
        screenshots_dir = REPORTS_DIR / "screenshots"
        screenshots_dir.mkdir(parents=True, exist_ok=True)
        try:
            page.screenshot(path=str(screenshots_dir / f"{safe_name}.png"), full_page=False)
        except PlaywrightError as exc:
            logging.getLogger(__name__).warning("Could not capture failure screenshot: %s", exc)

    if tracing_enabled:
        if save_always or failed:
            traces_dir = REPORTS_DIR / "traces"
            traces_dir.mkdir(parents=True, exist_ok=True)
            context.tracing.stop(path=str(traces_dir / f"{safe_name}_trace.zip"))
        else:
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
