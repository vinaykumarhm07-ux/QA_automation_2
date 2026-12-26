"""Page Object covering Sections 05, 11, 12, 18, 22, and 30 (Locators & DOM)."""

from __future__ import annotations

from playwright.sync_api import ElementHandle, Page

from pages.base_page import BasePage


class LocatorsDomPage(BasePage):
    """Locator strategies, iFrame, Shadow DOM, Hidden, Stale, and Complex DOM interactions."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

        # Section 5: Locator Practice
        sec5 = self.section(5)
        self.by_id = page.locator("#locator-by-id")
        self.by_class = sec5.locator(".locator-by-class")
        self.by_name = sec5.locator('[name="locator-name"]')
        self.by_testid = page.get_by_test_id("locator-by-testid")
        self.by_aria_label = sec5.locator('[aria-label="locator-by-aria"]')
        self.by_placeholder = page.get_by_placeholder("locator-by-placeholder")
        self.by_exact_text = sec5.get_by_text("ExactTextTarget", exact=True)
        self.by_partial_text = sec5.get_by_text("PartialMatch", exact=False)
        self.by_css_only = sec5.locator('[data-css="css-only-target"]')

        # Section 5 XPath axes tree
        self.xpath_leaf_from_grandparent = sec5.locator(
            'xpath=.//*[@id="xpath-grandparent"]//span[@id="xpath-leaf"]'
        )
        self.xpath_child1_sibling_of_child2 = sec5.locator(
            'xpath=.//*[@id="xpath-child-2"]/preceding-sibling::div[@id="xpath-child-1"]'
        )

        # Section 11: iFrame
        self.iframe = page.frame_locator('[data-testid="practice-iframe"]')
        self.iframe_input = self.iframe.locator("#iframe-input")
        self.iframe_submit_btn = self.iframe.locator("#iframe-btn")
        self.iframe_result = self.iframe.locator("#iframe-result")

        # Section 12: Shadow DOM (Playwright pierces open shadow roots natively)
        self.shadow_host = page.locator("practice-shadow-box")
        self.shadow_input = page.locator("#shadow-input")
        self.shadow_submit_btn = page.locator("#shadow-btn")
        self.shadow_result = page.locator("#shadow-result")

        # Section 18: Hidden Elements
        self.css_hidden_btn = page.get_by_test_id("css-hidden-btn")
        self.reveal_hidden_btn = page.get_by_test_id("reveal-btn")
        self.revealed_element = page.get_by_test_id("revealed-element")

        # Section 22: Stale Element Simulation
        self.stale_target = page.get_by_test_id("stale-target")
        self.stale_refresh_btn = page.get_by_test_id("stale-refresh-btn")

        # Section 30: Complex DOM Structure
        self.dom_grandparent = page.get_by_test_id("dom-grandparent")
        self.dom_parent_1 = page.get_by_test_id("dom-parent-1")
        self.dom_parent_2 = page.get_by_test_id("dom-parent-2")
        self.dom_child_1a = page.get_by_test_id("dom-child-1a")
        self.dom_child_1b = page.get_by_test_id("dom-child-1b")
        self.dom_leaves = self.dom_grandparent.locator('[data-leaf="true"]')
        self.dom_list_items = self.dom_parent_2.locator("ul > li")
        self.dom_parent2_via_xpath = page.locator(
            'xpath=//*[@id="dom-parent-1"]/following-sibling::article[@id="dom-parent-2"]'
        )
        self.dom_child1b_via_css = page.locator("#dom-child-1a + #dom-child-1b")
        self.dom_ancestor_from_leaf = page.locator(
            'xpath=//*[@data-testid="dom-leaf-1a"]/ancestor::section[@id="dom-grandparent"]'
        )

    # Section 11 actions
    def submit_in_iframe(self, text: str) -> None:
        self.scroll_center(self.section(11))
        self.iframe_input.fill(text)
        self.iframe_submit_btn.click()

    # Section 12 actions
    def submit_in_shadow_dom(self, text: str) -> None:
        self.scroll_center(self.section(12))
        self.shadow_input.fill(text)
        self.shadow_submit_btn.click()

    # Section 18 actions
    def reveal_hidden_element(self) -> None:
        self.scroll_center(self.reveal_hidden_btn).click()

    # Section 22 actions
    def replace_stale_element(self) -> None:
        self.scroll_center(self.stale_refresh_btn).click()

    def get_stale_target_handle(self) -> ElementHandle | None:
        """Capture a raw DOM ElementHandle to contrast with auto-re-querying Locators."""
        self.scroll_center(self.section(22))
        return self.stale_target.element_handle()
