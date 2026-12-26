"""Sections 26–29: Keyboard Actions, Slider, Date Picker, and Resizable Element."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.widgets_page import WidgetsPage


@pytest.mark.regression
@pytest.mark.widgets
class TestWidgets:
    """Covers Sections 26 through 29."""

    # --- Section 26: Keyboard Actions ---
    def test_section_26_keyboard_keys_and_arrow_counter(
        self, widgets_page: WidgetsPage
    ) -> None:
        expect(widgets_page.keyboard_result).to_have_text("Last key: None")
        expect(widgets_page.arrow_counter).to_have_text("Arrow counter: 0")

        widgets_page.press_keys(["Enter", "ArrowUp", "ArrowUp", "ArrowDown"])
        expect(widgets_page.keyboard_result).to_have_text("Last key: ArrowDown")
        expect(widgets_page.arrow_counter).to_have_text("Arrow counter: 1")

    # --- Section 27: Slider ---
    @pytest.mark.parametrize("target_value", [25, 80, 100])
    def test_section_27_slider_updates_value(
        self, widgets_page: WidgetsPage, target_value: int
    ) -> None:
        widgets_page.set_slider_value(target_value)
        expect(widgets_page.slider_input).to_have_value(str(target_value))
        expect(widgets_page.slider_result).to_have_text(f"Value: {target_value}")

    # --- Section 28: Date Picker ---
    def test_section_28_date_picker_echoes_selected_date(
        self, widgets_page: WidgetsPage
    ) -> None:
        expect(widgets_page.date_result).to_have_text("Chosen date: none")
        widgets_page.pick_date("2026-12-25")
        expect(widgets_page.date_input).to_have_value("2026-12-25")
        expect(widgets_page.date_result).to_have_text("Chosen date: 2026-12-25")

    # --- Section 29: Resizable Element ---
    def test_section_29_resizable_element_grows_on_drag(
        self, widgets_page: WidgetsPage
    ) -> None:
        before, after = widgets_page.resize_box_by(dx=80, dy=60)
        assert after["width"] > before["width"] + 40, (
            f"Expected width to grow substantially: before={before['width']}, after={after['width']}"
        )
        assert after["height"] > before["height"] + 30, (
            f"Expected height to grow substantially: before={before['height']}, after={after['height']}"
        )
