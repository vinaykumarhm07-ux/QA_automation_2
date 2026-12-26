"""Sections 01–04: Basic Forms, Button Interactions, Checkboxes/Radios, and Dropdowns."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from pages.forms_page import FormsPage


@pytest.mark.regression
class TestFormsAndInputs:
    """Covers Sections 1 through 4."""

    # --- Section 1: Basic Form Elements ---
    @pytest.mark.smoke
    def test_section_01_fill_and_submit_basic_form(self, forms_page: FormsPage) -> None:
        forms_page.fill_basic_form(
            name="Vinay Kumar",
            password="SecurePassword123!",
            email="vinay@example.com",
            phone="9876543210",
            bio="QA Automation Engineer practising Playwright with Python POM.",
        )
        forms_page.submit_basic_form()
        expect(forms_page.form_result).to_have_text("Form submitted successfully")

    def test_section_01_reset_basic_form_clears_fields(self, forms_page: FormsPage) -> None:
        forms_page.fill_basic_form(
            name="Vinay",
            password="secret",
            email="test@example.com",
            phone="1234567890",
            bio="Temporary bio",
        )
        forms_page.reset_basic_form()
        expect(forms_page.text_input).to_have_value("")
        expect(forms_page.password_input).to_have_value("")
        expect(forms_page.email_input).to_have_value("")
        expect(forms_page.phone_input).to_have_value("")
        expect(forms_page.bio_textarea).to_have_value("")

    # --- Section 2: Button Interactions ---
    @pytest.mark.smoke
    def test_section_02_click_variants(self, forms_page: FormsPage) -> None:
        forms_page.perform_single_click()
        expect(forms_page.single_click_result).to_have_text("Single clicked!")

        forms_page.perform_double_click()
        expect(forms_page.double_click_result).to_have_text("Double clicked!")

        forms_page.perform_right_click()
        expect(forms_page.right_click_result).to_have_text(
            "Right click captured (context menu blocked)"
        )

    def test_section_02_disabled_button_is_not_enabled(self, forms_page: FormsPage) -> None:
        expect(forms_page.disabled_btn).to_be_disabled()

    def test_section_02_delayed_button_enables_after_timer(self, forms_page: FormsPage) -> None:
        expect(forms_page.delayed_enable_btn).to_be_disabled()
        forms_page.start_delayed_enable_timer()
        expect(forms_page.delayed_enable_btn).to_be_enabled(timeout=6_000)
        expect(forms_page.delayed_enable_btn).to_have_text("Now Enabled")

    def test_section_02_self_relabelling_button(self, forms_page: FormsPage) -> None:
        expect(forms_page.relabel_btn).to_have_text("Original Label")
        forms_page.click_relabel_button()
        expect(forms_page.relabel_btn).to_have_text("Clicked Label")

    # --- Section 3: Checkboxes & Radio Buttons ---
    def test_section_03_select_all_controls_child_checkboxes(self, forms_page: FormsPage) -> None:
        forms_page.toggle_select_all(checked=True)
        for checkbox in forms_page.option_checkboxes:
            expect(checkbox).to_be_checked()

        forms_page.toggle_select_all(checked=False)
        for checkbox in forms_page.option_checkboxes:
            expect(checkbox).not_to_be_checked()

    def test_section_03_radio_group_updates_result(self, forms_page: FormsPage) -> None:
        expect(forms_page.radio_result).to_have_text("Selected: none")
        forms_page.choose_radio_one()
        expect(forms_page.radio_one).to_be_checked()
        expect(forms_page.radio_result).to_have_text("Selected: one")

        forms_page.choose_radio_two()
        expect(forms_page.radio_two).to_be_checked()
        expect(forms_page.radio_result).to_have_text("Selected: two")

    def test_section_03_checkbox_reveals_hidden_text(self, forms_page: FormsPage) -> None:
        expect(forms_page.revealed_checkbox_text).to_be_hidden()
        forms_page.set_reveal_checkbox(checked=True)
        expect(forms_page.revealed_checkbox_text).to_be_visible()
        expect(forms_page.revealed_checkbox_text).to_have_text("Hidden text is now visible!")

    # --- Section 4: Dropdowns ---
    def test_section_04_standard_select(self, forms_page: FormsPage) -> None:
        forms_page.select_standard_option("green")
        expect(forms_page.standard_select).to_have_value("green")
        expect(forms_page.standard_select_result).to_have_text("Selected: green")

    def test_section_04_multi_select(self, forms_page: FormsPage) -> None:
        forms_page.select_multiple_options(["java", "python"])
        expect(forms_page.multi_select_result).to_contain_text("java")
        expect(forms_page.multi_select_result).to_contain_text("python")

    @pytest.mark.parametrize("option_key,expected_label", [("alpha", "Alpha"), ("beta", "Beta"), ("gamma", "Gamma")])
    def test_section_04_custom_div_dropdown(
        self, forms_page: FormsPage, option_key: str, expected_label: str
    ) -> None:
        forms_page.select_custom_dropdown_option(option_key)
        expect(forms_page.custom_dropdown_toggle).to_have_text(expected_label)
        expect(forms_page.custom_dropdown_result).to_have_text(f"Selected: {expected_label}")

    def test_section_04_dynamic_state_select(self, forms_page: FormsPage) -> None:
        forms_page.select_dynamic_tool("Playwright")
        expect(forms_page.dynamic_select_result).to_have_text("Selected: Playwright")
