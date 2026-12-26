"""Page Object covering Sections 09–10, 13–17, and 19–21 (Browser Interactions & Flows)."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from playwright.sync_api import Dialog, Download, Page

from pages.base_page import BasePage


class InteractionsPage(BasePage):
    """Alerts, Modals, Drag & Drop, Hover, Tooltip, Upload, Download, Scroll, Windows, Auth."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

        # Section 9: Alerts
        self.alert_btn = page.get_by_test_id("alert-btn")
        self.confirm_btn = page.get_by_test_id("confirm-btn")
        self.prompt_btn = page.get_by_test_id("prompt-btn")
        self.alert_result = page.get_by_test_id("alert-result")

        # Section 10: Modals
        self.open_modal_btn = page.get_by_test_id("open-modal-btn")
        self.modal_overlay = page.get_by_test_id("modal-overlay")
        self.modal_box = page.get_by_test_id("modal-box")
        self.modal_x_btn = page.get_by_test_id("modal-x")
        self.modal_close_btn = page.get_by_test_id("modal-close-btn")

        # Section 13: Drag & Drop
        self.drag_source = page.get_by_test_id("drag-source")
        self.drop_zone = page.get_by_test_id("drop-zone")
        self.drop_result = page.get_by_test_id("drop-result")

        # Section 14: Hover Menu
        self.hover_menu_trigger = page.get_by_test_id("hover-menu-trigger")
        self.hover_submenu = page.get_by_test_id("hover-submenu")
        self.submenu_items = self.hover_submenu.locator("li")

        # Section 15: Tooltip
        self.tooltip_trigger = page.get_by_test_id("tooltip-trigger")
        self.tooltip_bubble = page.get_by_test_id("tooltip-bubble")

        # Section 16: File Upload
        self.file_upload_input = page.get_by_test_id("file-upload")
        self.file_upload_result = page.get_by_test_id("file-upload-result")

        # Section 17: Download
        self.download_btn = page.get_by_test_id("download-btn")
        self.download_result = page.get_by_test_id("download-result")

        # Section 19: Scroll Testing
        self.scroll_spacer = page.get_by_test_id("scroll-spacer")
        self.scroll_target = page.get_by_test_id("scroll-target")

        # Section 20: Multiple Windows
        self.open_window_btn = page.get_by_test_id("open-window-btn")
        self.window_result = page.get_by_test_id("window-result")

        # Section 21: Authentication Simulation
        self.auth_username = page.get_by_test_id("auth-username")
        self.auth_password = page.get_by_test_id("auth-password")
        self.auth_login_btn = page.get_by_test_id("auth-login-btn")
        self.auth_error = page.get_by_test_id("auth-error")
        self.auth_dashboard = page.get_by_test_id("auth-dashboard")

    # Section 9 actions
    def _trigger_dialog(self, button, handler: Callable[[Dialog], None]) -> dict[str, str]:
        captured: dict[str, str] = {}

        def _on_dialog(dialog: Dialog) -> None:
            captured["type"] = dialog.type
            captured["message"] = dialog.message
            handler(dialog)

        self.page.once("dialog", _on_dialog)
        self.scroll_center(button).click()
        return captured

    def trigger_alert(self) -> dict[str, str]:
        return self._trigger_dialog(self.alert_btn, lambda d: d.accept())

    def trigger_confirm(self, *, accept: bool) -> dict[str, str]:
        return self._trigger_dialog(
            self.confirm_btn, lambda d: d.accept() if accept else d.dismiss()
        )

    def trigger_prompt(self, text: str | None) -> dict[str, str]:
        return self._trigger_dialog(
            self.prompt_btn, lambda d: d.accept(text) if text is not None else d.dismiss()
        )

    # Section 10 actions
    def open_modal(self) -> None:
        self.scroll_center(self.section(10))
        self.scroll_center(self.open_modal_btn).click()

    def close_modal_via_x(self) -> None:
        # The site places the fixed overlay inside a transformed card container,
        # so centering the section and forcing the click avoids sticky-header overlap.
        self.scroll_center(self.section(10))
        self.modal_x_btn.click(force=True)

    def close_modal_via_button(self) -> None:
        self.scroll_center(self.section(10))
        self.modal_close_btn.click(force=True)

    def close_modal_via_overlay(self) -> None:
        self.scroll_center(self.section(10))
        box = self.modal_overlay.bounding_box()
        assert box is not None, "Modal overlay bounding box was not available"
        self.modal_overlay.click(position={"x": 10, "y": box["height"] / 2}, force=True)

    # Section 13 actions
    def drag_source_to_drop_zone(self) -> None:
        self.scroll_center(self.section(13))
        self.drag_source.drag_to(self.drop_zone, force=True)

    # Section 14 actions
    def hover_menu(self) -> None:
        self.scroll_center(self.hover_menu_trigger).hover()

    # Section 15 actions
    def hover_tooltip(self) -> None:
        self.scroll_center(self.tooltip_trigger).hover()

    # Section 16 actions
    def upload_file(self, file_path: Path) -> None:
        self.scroll_center(self.file_upload_input).set_input_files(str(file_path))

    # Section 17 actions
    def download_practice_file(self) -> Download:
        self.scroll_center(self.download_btn)
        with self.page.expect_download() as download_info:
            self.download_btn.click()
        return download_info.value

    # Section 19 actions
    def scroll_to_target(self) -> None:
        self.scroll_target.scroll_into_view_if_needed()

    # Section 20 actions
    def open_new_tab(self) -> Page:
        self.scroll_center(self.open_window_btn)
        with self.page.context.expect_page() as page_info:
            self.open_window_btn.click()
        new_page = page_info.value
        new_page.wait_for_load_state("domcontentloaded")
        return new_page

    # Section 21 actions
    def login(self, username: str, password: str) -> None:
        self.scroll_center(self.section(21))
        self.auth_username.fill(username)
        self.auth_password.fill(password)
        self.auth_login_btn.click()
