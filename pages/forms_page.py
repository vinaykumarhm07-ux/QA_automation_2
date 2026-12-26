"""Page Object covering Sections 01–04: Forms, Buttons, Checkboxes/Radios, Dropdowns."""

from __future__ import annotations

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class FormsPage(BasePage):
    """Interactions for Basic Form Elements, Buttons, Checkboxes/Radios, and Dropdowns."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

        # Section 1: Basic Form Elements
        self.text_input = page.get_by_test_id("text-input")
        self.password_input = page.get_by_test_id("password-input")
        self.email_input = page.get_by_test_id("email-input")
        self.phone_input = page.get_by_test_id("phone-input")
        self.bio_textarea = page.get_by_test_id("textarea-input")
        self.form_submit_btn = page.get_by_test_id("form-submit")
        self.form_reset_btn = page.get_by_test_id("form-reset")
        self.form_result = page.get_by_test_id("form-result")

        # Section 2: Button Interactions
        self.single_click_btn = page.get_by_test_id("single-click-btn")
        self.double_click_btn = page.get_by_test_id("double-click-btn")
        self.right_click_btn = page.get_by_test_id("right-click-btn")
        self.disabled_btn = page.get_by_test_id("disabled-btn")
        self.single_click_result = page.get_by_test_id("single-click-result")
        self.double_click_result = page.get_by_test_id("double-click-result")
        self.right_click_result = page.get_by_test_id("right-click-result")
        self.start_delay_btn = page.get_by_test_id("start-delay-btn")
        self.delayed_enable_btn = page.get_by_test_id("delayed-enable-btn")
        self.relabel_btn = page.get_by_test_id("relabel-btn")

        # Section 3: Checkboxes & Radio Buttons
        self.select_all_checkbox = page.get_by_test_id("select-all")
        self.option_a_checkbox = page.get_by_test_id("check-a")
        self.option_b_checkbox = page.get_by_test_id("check-b")
        self.option_c_checkbox = page.get_by_test_id("check-c")
        self.radio_one = page.get_by_test_id("radio-1")
        self.radio_two = page.get_by_test_id("radio-2")
        self.radio_result = page.get_by_test_id("radio-result")
        self.reveal_checkbox = page.get_by_test_id("reveal-checkbox")
        self.revealed_checkbox_text = page.get_by_test_id("revealed-text")

        # Section 4: Dropdowns
        self.standard_select = page.get_by_test_id("standard-select")
        self.standard_select_result = page.get_by_test_id("standard-select-result")
        self.multi_select = page.get_by_test_id("multi-select")
        self.multi_select_result = page.get_by_test_id("multi-select-result")
        self.custom_dropdown_toggle = page.get_by_test_id("custom-dropdown-toggle")
        self.custom_dropdown_menu = page.get_by_test_id("custom-dropdown-menu")
        self.custom_dropdown_result = page.get_by_test_id("custom-dropdown-result")
        self.dynamic_select = page.get_by_test_id("dynamic-select")
        self.dynamic_select_result = page.get_by_test_id("dynamic-select-result")

    # Section 1 actions
    def fill_basic_form(
        self,
        *,
        name: str,
        password: str,
        email: str,
        phone: str,
        bio: str,
    ) -> None:
        self.scroll_center(self.section(1))
        self.text_input.fill(name)
        self.password_input.fill(password)
        self.email_input.fill(email)
        self.phone_input.fill(phone)
        self.bio_textarea.fill(bio)

    def submit_basic_form(self) -> None:
        self.scroll_center(self.form_submit_btn).click()

    def reset_basic_form(self) -> None:
        self.scroll_center(self.form_reset_btn).click()

    # Section 2 actions
    def perform_single_click(self) -> None:
        self.scroll_center(self.single_click_btn).click()

    def perform_double_click(self) -> None:
        self.scroll_center(self.double_click_btn).dblclick()

    def perform_right_click(self) -> None:
        self.scroll_center(self.right_click_btn).click(button="right")

    def start_delayed_enable_timer(self) -> None:
        self.scroll_center(self.start_delay_btn).click()

    def click_relabel_button(self) -> None:
        self.scroll_center(self.relabel_btn).click()

    # Section 3 actions
    @property
    def option_checkboxes(self) -> list[Locator]:
        return [self.option_a_checkbox, self.option_b_checkbox, self.option_c_checkbox]

    def toggle_select_all(self, *, checked: bool) -> None:
        self.scroll_center(self.select_all_checkbox).set_checked(checked)

    def choose_radio_one(self) -> None:
        self.scroll_center(self.radio_one).check()

    def choose_radio_two(self) -> None:
        self.scroll_center(self.radio_two).check()

    def set_reveal_checkbox(self, *, checked: bool) -> None:
        self.scroll_center(self.reveal_checkbox).set_checked(checked)

    # Section 4 actions
    def select_standard_option(self, value: str) -> None:
        self.scroll_center(self.standard_select).select_option(value=value)

    def select_multiple_options(self, values: list[str]) -> None:
        self.scroll_center(self.multi_select).select_option(value=values)

    def select_custom_dropdown_option(self, option_key: str) -> None:
        """Open the custom div dropdown and pick an option ('alpha', 'beta', or 'gamma')."""
        self.scroll_center(self.custom_dropdown_toggle).click()
        self.page.get_by_test_id(f"custom-option-{option_key.lower()}").click()

    def select_dynamic_tool(self, tool_name: str) -> None:
        self.scroll_center(self.dynamic_select).select_option(value=tool_name)
