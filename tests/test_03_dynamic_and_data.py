"""Sections 06–08 and 23–25: Dynamic Content, Waits, Table, Dynamic List, Network Delay, Flaky."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.dynamic_data_page import DynamicDataPage


@pytest.mark.regression
@pytest.mark.dynamic
class TestDynamicAndData:
    """Covers Sections 6, 7, 8, 23, 24, and 25."""

    # --- Section 6: Dynamic Content ---
    def test_section_06_element_appears_after_delay(
        self, dynamic_data_page: DynamicDataPage
    ) -> None:
        expect(dynamic_data_page.appears_later).to_be_visible(timeout=6_000)
        expect(dynamic_data_page.appears_later).to_have_text("I appeared after 2 seconds")

    def test_section_06_disappear_change_text_counter_and_inject(
        self, dynamic_data_page: DynamicDataPage
    ) -> None:
        dynamic_data_page.click_disappear()
        expect(dynamic_data_page.disappear_btn).to_be_hidden()

        expect(dynamic_data_page.changing_text).to_have_text("Original text")
        dynamic_data_page.click_change_text()
        expect(dynamic_data_page.changing_text).to_have_text("Text has changed!")

        expect(dynamic_data_page.counter_result).to_have_text("Counter: 0")
        dynamic_data_page.click_increment(times=3)
        expect(dynamic_data_page.counter_result).to_have_text("Counter: 3")

        dynamic_data_page.click_load_content()
        expect(dynamic_data_page.injected_list_items).to_have_text(
            ["Injected item 1", "Injected item 2", "Injected item 3"],
            timeout=6_000,
        )

    # --- Section 7: Waits & Synchronisation ---
    def test_section_07_waits_and_ajax(self, dynamic_data_page: DynamicDataPage) -> None:
        expect(dynamic_data_page.loaded_message).to_have_text("Loaded", timeout=10_000)
        expect(dynamic_data_page.delayed_text).to_have_text("Delayed text appeared", timeout=10_000)
        expect(dynamic_data_page.progress_result).to_have_text("100%", timeout=10_000)

        expect(dynamic_data_page.ajax_result).to_have_text("No request sent")
        dynamic_data_page.send_ajax_request()
        expect(dynamic_data_page.ajax_result).to_have_text("AJAX result received", timeout=10_000)

    # --- Section 8: Table Automation ---
    @pytest.mark.smoke
    def test_section_08_table_pagination(self, dynamic_data_page: DynamicDataPage) -> None:
        expect(dynamic_data_page.prev_page_btn).to_be_disabled()
        expect(dynamic_data_page.page_indicator).to_have_text("Page 1 of 3")
        assert dynamic_data_page.visible_row_names() == ["Anita", "Bharath", "Chitra"]

        dynamic_data_page.go_next_page()
        expect(dynamic_data_page.page_indicator).to_have_text("Page 2 of 3")
        assert dynamic_data_page.visible_row_names() == ["Deepak", "Esha", "Farhan"]

        dynamic_data_page.go_next_page()
        expect(dynamic_data_page.page_indicator).to_have_text("Page 3 of 3")
        expect(dynamic_data_page.next_page_btn).to_be_disabled()
        assert dynamic_data_page.visible_row_names() == ["Gita", "Harish"]

        dynamic_data_page.go_prev_page()
        expect(dynamic_data_page.page_indicator).to_have_text("Page 2 of 3")

    def test_section_08_table_sort_and_filter(self, dynamic_data_page: DynamicDataPage) -> None:
        expect(dynamic_data_page.sort_name_btn).to_have_text("Sort Name (asc)")
        dynamic_data_page.toggle_sort_by_name()
        expect(dynamic_data_page.sort_name_btn).to_have_text("Sort Name (desc)")
        assert dynamic_data_page.visible_row_names() == ["Harish", "Gita", "Farhan"]

        dynamic_data_page.filter_table("Esha")
        expect(dynamic_data_page.table_rows).to_have_count(1)
        assert dynamic_data_page.visible_row_names() == ["Esha"]

    # --- Section 23: Dynamic List ---
    def test_section_23_add_and_remove_list_items(
        self, dynamic_data_page: DynamicDataPage
    ) -> None:
        expect(dynamic_data_page.dynamic_list_items).to_have_count(2)

        dynamic_data_page.add_list_item("Third item")
        expect(dynamic_data_page.dynamic_list_items).to_have_count(3)
        expect(dynamic_data_page.dynamic_list_items.nth(2)).to_contain_text("Third item")

        dynamic_data_page.remove_list_item_by_text("First item")
        expect(dynamic_data_page.dynamic_list_items).to_have_count(2)
        expect(dynamic_data_page.dynamic_list).not_to_contain_text("First item")
        expect(dynamic_data_page.dynamic_list).to_contain_text("Second item")
        expect(dynamic_data_page.dynamic_list).to_contain_text("Third item")

    # --- Section 24: Network Delay Simulation ---
    def test_section_24_network_delay_simulation(
        self, dynamic_data_page: DynamicDataPage
    ) -> None:
        expect(dynamic_data_page.network_result).to_have_text("Idle")
        dynamic_data_page.fetch_with_network_delay()
        expect(dynamic_data_page.network_result).to_have_text("loading...")
        expect(dynamic_data_page.network_result).to_have_text(
            "Response received", timeout=10_000
        )

    # --- Section 25: Random Fail (Flaky) Elements ---
    def test_section_25_flaky_action_returns_known_outcome(
        self, dynamic_data_page: DynamicDataPage
    ) -> None:
        valid_outcomes = {"Success (passed this run)", "Failure (flaked this run)"}
        dynamic_data_page.run_flaky_action()
        outcome = dynamic_data_page.flaky_result.inner_text().strip()
        assert outcome in valid_outcomes

    @pytest.mark.flaky_demo
    def test_section_25_flaky_action_recovers_with_retry(
        self, dynamic_data_page: DynamicDataPage
    ) -> None:
        """Demonstrate bounded retry recovery on a ~50/50 flaky control.

        Note: Playwright for Python does not expose JS/TS's ``expect(fn).toPass()``,
        so we use a deterministic bounded retry loop (25 attempts -> < 1 in 33M
        chance of failing purely by coincidence).
        """
        max_attempts = 25
        last_outcome = ""
        for _ in range(max_attempts):
            dynamic_data_page.run_flaky_action()
            last_outcome = dynamic_data_page.flaky_result.inner_text().strip()
            if last_outcome == "Success (passed this run)":
                break

        assert last_outcome == "Success (passed this run)", (
            f"Flaky action did not succeed within {max_attempts} attempts; last={last_outcome!r}"
        )
