"""Page Object covering Sections 06–08 and 23–25 (Dynamic UI, Waits, Table, List, Flaky)."""

from __future__ import annotations

from playwright.sync_api import Page

from pages.base_page import BasePage


class DynamicDataPage(BasePage):
    """Dynamic content, explicit waits, table automation, dynamic list, network delay, flaky."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

        # Section 6: Dynamic Content
        self.appears_later = page.get_by_test_id("appears-later")
        self.disappear_btn = page.get_by_test_id("disappear-btn")
        self.change_text_btn = page.get_by_test_id("change-text-btn")
        self.changing_text = page.get_by_test_id("changing-text")
        self.increment_btn = page.get_by_test_id("increment-btn")
        self.counter_result = page.get_by_test_id("counter-result")
        self.load_content_btn = page.get_by_test_id("load-content-btn")
        self.injected_list_items = page.get_by_test_id("injected-list").locator("li")

        # Section 7: Waits & Synchronisation
        self.loaded_message = page.get_by_test_id("loaded-message")
        self.delayed_text = page.get_by_test_id("delayed-text")
        self.progress_bar = page.get_by_test_id("progress-bar")
        self.progress_result = page.get_by_test_id("progress-result")
        self.ajax_btn = page.get_by_test_id("ajax-btn")
        self.ajax_result = page.get_by_test_id("ajax-result")

        # Section 8: Table Automation
        self.table_search = page.get_by_test_id("table-search")
        self.sort_name_btn = page.get_by_test_id("sort-name-btn")
        self.table = page.get_by_test_id("practice-table")
        self.table_rows = page.get_by_test_id("table-body").locator("tr")
        self.prev_page_btn = page.get_by_test_id("prev-page-btn")
        self.next_page_btn = page.get_by_test_id("next-page-btn")
        self.page_indicator = page.get_by_test_id("page-indicator")

        # Section 23: Dynamic List
        self.list_input = page.get_by_test_id("list-input")
        self.list_add_btn = page.get_by_test_id("list-add-btn")
        self.dynamic_list = page.get_by_test_id("dynamic-list")
        self.dynamic_list_items = self.dynamic_list.locator("li")

        # Section 24: Network Delay Simulation
        self.network_btn = page.get_by_test_id("network-btn")
        self.network_result = page.get_by_test_id("network-result")

        # Section 25: Random Fail (Flaky) Elements
        self.flaky_btn = page.get_by_test_id("flaky-btn")
        self.flaky_result = page.get_by_test_id("flaky-result")

    # Section 6 actions
    def click_disappear(self) -> None:
        self.scroll_center(self.disappear_btn).click()

    def click_change_text(self) -> None:
        self.scroll_center(self.change_text_btn).click()

    def click_increment(self, times: int = 1) -> None:
        btn = self.scroll_center(self.increment_btn)
        for _ in range(times):
            btn.click()

    def click_load_content(self) -> None:
        self.scroll_center(self.load_content_btn).click()

    # Section 7 actions
    def send_ajax_request(self) -> None:
        self.scroll_center(self.ajax_btn).click()

    # Section 8 actions
    def filter_table(self, query: str) -> None:
        self.scroll_center(self.table_search).fill(query)

    def toggle_sort_by_name(self) -> None:
        self.scroll_center(self.sort_name_btn).click()

    def go_next_page(self) -> None:
        self.scroll_center(self.next_page_btn).click()

    def go_prev_page(self) -> None:
        self.scroll_center(self.prev_page_btn).click()

    def visible_row_names(self) -> list[str]:
        return [name.strip() for name in self.table_rows.locator("td:first-child").all_text_contents()]

    # Section 23 actions
    def add_list_item(self, text: str) -> None:
        self.scroll_center(self.list_input).fill(text)
        self.list_add_btn.click()

    def remove_list_item_by_text(self, text: str) -> None:
        item = self.dynamic_list_items.filter(has_text=text)
        self.scroll_center(item).get_by_role("button", name="Remove").click()

    # Section 24 actions
    def fetch_with_network_delay(self) -> None:
        self.scroll_center(self.network_btn).click()

    # Section 25 actions
    def run_flaky_action(self) -> None:
        self.scroll_center(self.flaky_btn).click()
