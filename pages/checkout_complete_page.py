import time
from pages.base_page import BasePage
from locators.locators import CheckoutCompleteLocators

class CheckoutCompletePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Synchronize: Wait for success header to load
        self.wait.wait_for_element_visible(CheckoutCompleteLocators.COMPLETE_HEADER)
        # React Hydration Synchronization
        time.sleep(0.3)

    def get_complete_header(self):
        return self.get_text(CheckoutCompleteLocators.COMPLETE_HEADER)

    def get_complete_text(self):
        return self.get_text(CheckoutCompleteLocators.COMPLETE_TEXT)

    def is_success_header_displayed(self):
        displayed = self.is_element_displayed(CheckoutCompleteLocators.COMPLETE_HEADER)
        self.logger.info(f"Checkout success header displayed: {displayed}")
        return displayed

    def click_back_home(self):
        self.logger.info("Clicking Back Home button")
        self.js_click(CheckoutCompleteLocators.BACK_HOME_BUTTON)
