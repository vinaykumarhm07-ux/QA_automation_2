"""Page Object Model package for the Automation Practice Playground."""

from pages.base_page import BasePage
from pages.dynamic_data_page import DynamicDataPage
from pages.forms_page import FormsPage
from pages.interactions_page import InteractionsPage
from pages.locators_dom_page import LocatorsDomPage
from pages.widgets_page import WidgetsPage

__all__ = [
    "BasePage",
    "DynamicDataPage",
    "FormsPage",
    "InteractionsPage",
    "LocatorsDomPage",
    "WidgetsPage",
]
