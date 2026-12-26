"""Base Page Object containing navigation and resilient interaction helpers."""

from __future__ import annotations

from playwright.sync_api import Locator, Page


class BasePage:
    """Common utilities shared across all Automation Practice Playground pages."""

    DEFAULT_TIMEOUT_MS = 15_000

    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url
        self.page.set_default_timeout(self.DEFAULT_TIMEOUT_MS)

    def open(self) -> None:
        """Navigate to the playground and wait until all 30 sections are attached.

        Uses ``domcontentloaded`` instead of ``networkidle`` because the live site
        keeps background scripts/requests active after initial render.
        """
        self.page.goto(self.base_url, wait_until="domcontentloaded", timeout=60_000)
        self.page.locator("#section-30").wait_for(state="attached", timeout=30_000)

    def section(self, number: int) -> Locator:
        """Return the root locator for a numbered playground section (1–30)."""
        return self.page.locator(f"#section-{number}")

    def scroll_center(self, locator: Locator) -> Locator:
        """Scroll an element to the vertical center of the viewport.

        Prevents the site's sticky top navigation header from intercepting
        pointer events during clicks, hovers, and drags.
        """
        locator.evaluate(
            "el => el.scrollIntoView({ behavior: 'instant', block: 'center', inline: 'nearest' })"
        )
        return locator
