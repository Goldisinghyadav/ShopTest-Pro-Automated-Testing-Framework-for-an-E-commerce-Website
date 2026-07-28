import re
import time
from pages.base_page import BasePage
from locators.locators import CheckoutOverviewLocators

class CheckoutOverviewPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Synchronize: Wait for Finish Button to load
        self.wait.wait_for_element_visible(CheckoutOverviewLocators.FINISH_BUTTON)
        # React Hydration Synchronization
        time.sleep(0.3)

    def get_item_names(self):
        elements = self.find_elements(CheckoutOverviewLocators.CART_ITEM_NAME)
        names = [el.text for el in elements]
        self.logger.info(f"Overview item names: {names}")
        return names

    def get_subtotal(self):
        text = self.get_text(CheckoutOverviewLocators.SUBTOTAL)
        match = re.search(r'\$(\d+\.\d+)', text)
        val = float(match.group(1)) if match else 0.0
        self.logger.info(f"Retrieved subtotal: {val}")
        return val

    def get_tax(self):
        text = self.get_text(CheckoutOverviewLocators.TAX)
        match = re.search(r'\$(\d+\.\d+)', text)
        val = float(match.group(1)) if match else 0.0
        self.logger.info(f"Retrieved tax: {val}")
        return val

    def get_total(self):
        text = self.get_text(CheckoutOverviewLocators.TOTAL)
        match = re.search(r'\$(\d+\.\d+)', text)
        val = float(match.group(1)) if match else 0.0
        self.logger.info(f"Retrieved total: {val}")
        return val

    def click_finish(self):
        self.logger.info("Clicking Finish order button")
        self.js_click(CheckoutOverviewLocators.FINISH_BUTTON)

    def click_cancel(self):
        self.logger.info("Clicking Cancel checkout overview")
        self.js_click(CheckoutOverviewLocators.CANCEL_BUTTON)

    def verify_order_calculations(self, expected_item_prices):
        subtotal = self.get_subtotal()
        tax = self.get_tax()
        total = self.get_total()

        expected_subtotal = round(sum(expected_item_prices), 2)
        expected_total = round(expected_subtotal + tax, 2)

        self.logger.info(f"Verifying values. Expected Subtotal: {expected_subtotal}, Actual: {subtotal}")
        self.logger.info(f"Expected Total (Subtotal+Tax): {expected_total}, Actual: {total}")

        subtotal_match = (expected_subtotal == subtotal)
        total_match = (expected_total == total)

        return subtotal_match and total_match
