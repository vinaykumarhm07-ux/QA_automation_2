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

    @pytest.mark.parametrize(
        "boundary_date",
        [
            "0001-01-01",  # minimum 4-digit year boundary
            "1900-01-01",  # non-leap century start
            "2000-01-01",  # Y2K boundary
            "2024-02-29",  # valid leap day
            "2026-12-31",  # year end
            "2027-01-01",  # year start
            "2099-12-31",  # far future standard boundary
            "9999-12-31",  # maximum 4-digit year boundary
        ],
    )
    def test_section_28_date_picker_accepts_boundary_dates(
        self, widgets_page: WidgetsPage, boundary_date: str
    ) -> None:
        widgets_page.pick_date(boundary_date)
        expect(widgets_page.date_input).to_have_value(boundary_date)
        expect(widgets_page.date_result).to_have_text(f"Chosen date: {boundary_date}")
        assert widgets_page.is_date_valid() is True

    def test_section_28_date_picker_clear_resets_result(
        self, widgets_page: WidgetsPage
    ) -> None:
        widgets_page.pick_date("2026-12-25")
        expect(widgets_page.date_result).to_have_text("Chosen date: 2026-12-25")

        widgets_page.clear_date()
        expect(widgets_page.date_input).to_have_value("")
        expect(widgets_page.date_result).to_have_text("Chosen date: none")

    @pytest.mark.parametrize(
        "invalid_date",
        [
            "not-a-date",  # non-date text
            "2026-13-45",  # out-of-range month and day
            "2026-00-10",  # zero month
            "2026-02-29",  # Feb 29 on a non-leap year
            "2026-02-30",  # impossible February date
            "2026-04-31",  # impossible April date
        ],
    )
    def test_section_28_date_picker_rejects_invalid_inputs(
        self, widgets_page: WidgetsPage, invalid_date: str
    ) -> None:
        # Seed a valid date first so we confirm invalid input clears rather than keeping stale state.
        widgets_page.pick_date("2026-12-25")
        expect(widgets_page.date_result).to_have_text("Chosen date: 2026-12-25")

        widgets_page.pick_date(invalid_date)
        expect(widgets_page.date_input).to_have_value("")
        expect(widgets_page.date_result).to_have_text("Chosen date: none")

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
