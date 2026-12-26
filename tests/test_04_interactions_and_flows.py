"""Sections 09–10, 13–17, and 19–21: Dialogs, Modals, Drag/Drop, Hover, Tooltip, Files, Scroll, Windows, Auth."""

from __future__ import annotations

from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.interactions_page import InteractionsPage


@pytest.mark.regression
@pytest.mark.interactions
class TestInteractionsAndFlows:
    """Covers Sections 9, 10, 13–17, and 19–21."""

    # --- Section 9: Alerts ---
    def test_section_09_alert_confirm_and_prompt_dialogs(
        self, interactions_page: InteractionsPage
    ) -> None:
        alert_info = interactions_page.trigger_alert()
        assert alert_info["type"] == "alert"
        assert alert_info["message"] == "This is a practice alert"
        expect(interactions_page.alert_result).to_have_text("Alert was shown and dismissed")

        confirm_ok = interactions_page.trigger_confirm(accept=True)
        assert confirm_ok["type"] == "confirm"
        expect(interactions_page.alert_result).to_have_text("Confirm result: OK")

        confirm_cancel = interactions_page.trigger_confirm(accept=False)
        assert confirm_cancel["type"] == "confirm"
        expect(interactions_page.alert_result).to_have_text("Confirm result: Cancel")

        prompt_accept = interactions_page.trigger_prompt("Playwright User")
        assert prompt_accept["type"] == "prompt"
        expect(interactions_page.alert_result).to_have_text("Prompt value: Playwright User")

        prompt_cancel = interactions_page.trigger_prompt(None)
        assert prompt_cancel["type"] == "prompt"
        expect(interactions_page.alert_result).to_have_text("Prompt value: (cancelled)")

    # --- Section 10: Modals ---
    def test_section_10_modal_close_via_x_button_and_overlay(
        self, interactions_page: InteractionsPage
    ) -> None:
        # Close via X
        interactions_page.open_modal()
        expect(interactions_page.modal_box).to_be_visible()
        interactions_page.close_modal_via_x()
        expect(interactions_page.modal_overlay).to_have_count(0)

        # Close via Close button
        interactions_page.open_modal()
        expect(interactions_page.modal_box).to_be_visible()
        interactions_page.close_modal_via_button()
        expect(interactions_page.modal_overlay).to_have_count(0)

        # Close via Overlay click
        interactions_page.open_modal()
        expect(interactions_page.modal_box).to_be_visible()
        interactions_page.close_modal_via_overlay()
        expect(interactions_page.modal_overlay).to_have_count(0)

    # --- Section 13: Drag & Drop ---
    @pytest.mark.smoke
    def test_section_13_drag_and_drop(self, interactions_page: InteractionsPage) -> None:
        expect(interactions_page.drop_result).to_have_text("Nothing dropped")
        interactions_page.drag_source_to_drop_zone()
        expect(interactions_page.drop_result).to_have_text("Item dropped successfully")

    # --- Section 14: Hover Menu ---
    def test_section_14_hover_menu_reveals_submenu(
        self, interactions_page: InteractionsPage
    ) -> None:
        expect(interactions_page.hover_submenu).to_be_hidden()
        interactions_page.hover_menu()
        expect(interactions_page.hover_submenu).to_be_visible()
        expect(interactions_page.submenu_items).to_have_text(
            ["Submenu item 1", "Submenu item 2", "Submenu item 3"]
        )

    # --- Section 15: Tooltip ---
    def test_section_15_tooltip_appears_on_hover(
        self, interactions_page: InteractionsPage
    ) -> None:
        expect(interactions_page.tooltip_bubble).to_be_hidden()
        interactions_page.hover_tooltip()
        expect(interactions_page.tooltip_bubble).to_be_visible()
        expect(interactions_page.tooltip_bubble).to_have_text("This is the tooltip text")

    # --- Section 16: File Upload ---
    def test_section_16_file_upload(
        self, interactions_page: InteractionsPage, sample_upload_file: Path
    ) -> None:
        expect(interactions_page.file_upload_result).to_have_text("No file selected")
        interactions_page.upload_file(sample_upload_file)
        expect(interactions_page.file_upload_result).to_contain_text(sample_upload_file.name)

    # --- Section 17: File Download ---
    def test_section_17_file_download(self, interactions_page: InteractionsPage) -> None:
        download = interactions_page.download_practice_file()
        assert download.suggested_filename == "practice.txt"
        downloaded_path = download.path()
        assert downloaded_path is not None
        assert Path(downloaded_path).read_text(encoding="utf-8") == "This is a practice download file."
        expect(interactions_page.download_result).to_have_text("Download triggered: practice.txt")

    # --- Section 19: Scroll Testing ---
    def test_section_19_scroll_target_into_view(
        self, interactions_page: InteractionsPage
    ) -> None:
        interactions_page.scroll_to_target()
        expect(interactions_page.scroll_target).to_be_in_viewport()
        expect(interactions_page.scroll_target).to_have_text("You scrolled to me")

    # --- Section 20: Multiple Windows ---
    def test_section_20_open_and_close_new_tab(
        self, interactions_page: InteractionsPage
    ) -> None:
        expect(interactions_page.window_result).to_have_text("No window opened")
        new_tab = interactions_page.open_new_tab()
        try:
            assert new_tab in interactions_page.page.context.pages
            assert new_tab != interactions_page.page
        finally:
            new_tab.close()
        expect(interactions_page.window_result).to_have_text("New window/tab opened")

    # --- Section 21: Authentication Simulation ---
    def test_section_21_login_invalid_credentials(
        self, interactions_page: InteractionsPage
    ) -> None:
        interactions_page.login("wrong_user", "wrong_pass")
        expect(interactions_page.auth_error).to_have_text("Invalid credentials")
        expect(interactions_page.auth_dashboard).to_have_count(0)

    @pytest.mark.smoke
    def test_section_21_login_valid_credentials(
        self, interactions_page: InteractionsPage
    ) -> None:
        interactions_page.login("admin", "admin123")
        expect(interactions_page.auth_dashboard).to_be_visible()
        expect(interactions_page.auth_dashboard).to_have_text("Dashboard: login successful")
