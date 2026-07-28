import time
from pages.base_page import BasePage
from locators.locators import CheckoutPageLocators

class CheckoutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Synchronize: Wait for First Name field to load
        self.wait.wait_for_element_visible(CheckoutPageLocators.FIRST_NAME)
        # React Hydration Synchronization
        time.sleep(0.3)

    def enter_checkout_info(self, first_name, last_name, postal_code):
        self.logger.info(f"Filling checkout info: First Name='{first_name}', Last Name='{last_name}', Postal Code='{postal_code}'")
        self.enter_text(CheckoutPageLocators.FIRST_NAME, first_name)
        self.enter_text(CheckoutPageLocators.LAST_NAME, last_name)
        self.enter_text(CheckoutPageLocators.POSTAL_CODE, postal_code)

    def click_continue(self):
        self.logger.info("Clicking Continue")
        self.js_click(CheckoutPageLocators.CONTINUE_BUTTON)

    def click_cancel(self):
        self.logger.info("Clicking Cancel Checkout")
        self.js_click(CheckoutPageLocators.CANCEL_BUTTON)

    def get_error_message(self):
        self.logger.info("Retrieving checkout page error message")
        if self.is_element_displayed(CheckoutPageLocators.ERROR_CONTAINER):
            return self.get_text(CheckoutPageLocators.ERROR_CONTAINER)
        return ""
