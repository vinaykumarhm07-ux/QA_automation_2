"""Sections 05, 11, 12, 18, 22, and 30: Locators, iFrame, Shadow DOM, Hidden, Stale, Complex DOM."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.locators_dom_page import LocatorsDomPage


@pytest.mark.regression
@pytest.mark.dom
class TestLocatorsAndDom:
    """Covers Sections 5, 11, 12, 18, 22, and 30."""

    # --- Section 5: Locator Practice ---
    @pytest.mark.smoke
    def test_section_05_all_locator_strategies(self, locators_dom_page: LocatorsDomPage) -> None:
        expect(locators_dom_page.by_id).to_have_text("Find me by id")
        expect(locators_dom_page.by_class).to_have_text("Find me by class")
        expect(locators_dom_page.by_name).to_be_visible()
        expect(locators_dom_page.by_testid).to_have_text("Find me by data-testid")
        expect(locators_dom_page.by_aria_label).to_have_text("Find me by aria-label")
        expect(locators_dom_page.by_placeholder).to_be_visible()
        expect(locators_dom_page.by_exact_text).to_have_text("ExactTextTarget")
        expect(locators_dom_page.by_partial_text).to_contain_text("PartialMatch")
        expect(locators_dom_page.by_css_only).to_contain_text("css-only-target")

    def test_section_05_xpath_axes(self, locators_dom_page: LocatorsDomPage) -> None:
        expect(locators_dom_page.xpath_leaf_from_grandparent).to_have_text("leaf node")
        expect(locators_dom_page.xpath_child1_sibling_of_child2).to_contain_text("child 1")

    # --- Section 11: iFrame ---
    @pytest.mark.smoke
    def test_section_11_iframe_form_submission(self, locators_dom_page: LocatorsDomPage) -> None:
        message = "Hello inside iframe"
        locators_dom_page.submit_in_iframe(message)
        expect(locators_dom_page.iframe_result).to_have_text(f"Iframe button clicked: {message}")

    # --- Section 12: Shadow DOM ---
    @pytest.mark.smoke
    def test_section_12_shadow_dom_submission(self, locators_dom_page: LocatorsDomPage) -> None:
        message = "Pierced shadow root"
        expect(locators_dom_page.shadow_host).to_be_attached()
        locators_dom_page.submit_in_shadow_dom(message)
        expect(locators_dom_page.shadow_result).to_have_text(f"Submitted: {message}")

    # --- Section 18: Hidden Elements ---
    def test_section_18_css_hidden_and_reveal_element(
        self, locators_dom_page: LocatorsDomPage
    ) -> None:
        expect(locators_dom_page.css_hidden_btn).to_be_attached()
        expect(locators_dom_page.css_hidden_btn).to_be_hidden()

        expect(locators_dom_page.revealed_element).to_be_hidden()
        locators_dom_page.reveal_hidden_element()
        expect(locators_dom_page.revealed_element).to_be_visible()
        expect(locators_dom_page.revealed_element).to_have_text(
            "Previously hidden element is now visible!"
        )

    # --- Section 22: Stale Element Simulation ---
    def test_section_22_locator_auto_requeries_while_handle_detaches(
        self, locators_dom_page: LocatorsDomPage
    ) -> None:
        expect(locators_dom_page.stale_target).to_have_text("Stale target instance #0")

        # Raw ElementHandle mirrors Selenium's WebElement reference and becomes detached
        original_handle = locators_dom_page.get_stale_target_handle()
        assert original_handle is not None
        assert original_handle.evaluate("el => el.isConnected") is True

        locators_dom_page.replace_stale_element()
        expect(locators_dom_page.stale_target).to_have_text("Stale target instance #1")
        assert original_handle.evaluate("el => el.isConnected") is False

        # Playwright Locators transparently re-query the replaced node
        locators_dom_page.replace_stale_element()
        expect(locators_dom_page.stale_target).to_have_text("Stale target instance #2")

    # --- Section 30: Complex DOM Structure ---
    def test_section_30_complex_dom_axes_and_combinators(
        self, locators_dom_page: LocatorsDomPage
    ) -> None:
        expect(locators_dom_page.dom_grandparent).to_have_attribute("data-level", "grandparent")
        expect(locators_dom_page.dom_parent2_via_xpath).to_have_attribute(
            "data-testid", "dom-parent-2"
        )
        expect(locators_dom_page.dom_child1b_via_css).to_contain_text("child 1b")
        expect(locators_dom_page.dom_ancestor_from_leaf).to_have_attribute("id", "dom-grandparent")
        expect(locators_dom_page.dom_leaves).to_have_count(2)
        expect(locators_dom_page.dom_leaves).to_have_text(["leaf 1a", "leaf 1b"])
        expect(locators_dom_page.dom_list_items).to_have_text(
            ["list leaf 1", "list leaf 2", "list leaf 3"]
        )
