"""Page Object covering Sections 26–29 (Keyboard, Slider, Date Picker, Resizable)."""

from __future__ import annotations

from playwright.sync_api import Page

from pages.base_page import BasePage


class WidgetsPage(BasePage):
    """Keyboard actions, range slider, date picker, and resizable element widgets."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

        # Section 26: Keyboard Actions
        self.keyboard_input = page.get_by_test_id("keyboard-input")
        self.keyboard_result = page.get_by_test_id("keyboard-result")
        self.arrow_counter = page.get_by_test_id("arrow-counter")

        # Section 27: Slider
        self.slider_input = page.get_by_test_id("slider-input")
        self.slider_result = page.get_by_test_id("slider-result")

        # Section 28: Date Picker
        self.date_input = page.get_by_test_id("date-input")
        self.date_result = page.get_by_test_id("date-result")

        # Section 29: Resizable Element
        self.resizable_box = page.get_by_test_id("resizable-box")

    # Section 26 actions
    def press_keys(self, keys: list[str]) -> None:
        self.scroll_center(self.keyboard_input)
        for key in keys:
            self.keyboard_input.press(key)

    # Section 27 actions
    def set_slider_value(self, value: int | str) -> None:
        self.scroll_center(self.slider_input).fill(str(value))

    # Section 28 actions
    def pick_date(self, iso_date: str) -> None:
        """Select a date in ISO ``YYYY-MM-DD`` format."""
        self.scroll_center(self.date_input).fill(iso_date)

    def clear_date(self) -> None:
        """Clear the date picker back to an empty value."""
        self.scroll_center(self.date_input).fill("")

    def is_date_valid(self) -> bool:
        """Return native HTML5 validity state of the date input."""
        return bool(self.date_input.evaluate("el => el.checkValidity()"))

    # Section 29 actions
    def resize_box_by(self, dx: float, dy: float) -> tuple[dict[str, float], dict[str, float]]:
        """Drag the bottom-right resize handle by ``(dx, dy)`` pixels.

        Returns ``(before_box, after_box)`` bounding rectangles.
        """
        self.scroll_center(self.resizable_box)
        before = self.resizable_box.bounding_box()
        assert before is not None, "Resizable box bounding box was not available"

        start_x = before["x"] + before["width"] - 3
        start_y = before["y"] + before["height"] - 3
        self.page.mouse.move(start_x, start_y)
        self.page.mouse.down()
        self.page.mouse.move(start_x + dx, start_y + dy, steps=10)
        self.page.mouse.up()

        after = self.resizable_box.bounding_box()
        assert after is not None, "Resizable box bounding box missing after resize"
        return before, after
