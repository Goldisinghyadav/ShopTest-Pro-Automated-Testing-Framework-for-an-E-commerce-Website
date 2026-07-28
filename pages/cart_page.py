import time
from pages.base_page import BasePage
from locators.locators import CartPageLocators

class CartPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Synchronize: Wait for Continue Shopping button to ensure cart loads
        self.wait.wait_for_element_visible(CartPageLocators.CONTINUE_SHOPPING_BUTTON)
        # React Hydration Synchronization
        time.sleep(0.3)

    def get_cart_item_names(self):
        if not self.is_element_displayed(CartPageLocators.CART_ITEM):
            self.logger.info("No items found in cart list")
            return []
        elements = self.find_elements(CartPageLocators.CART_ITEM_NAME)
        names = [el.text for el in elements]
        self.logger.info(f"Cart item names: {names}")
        return names

    def remove_product_from_cart(self, product_name):
        self.logger.info(f"Removing product from cart page: '{product_name}'")
        locator = CartPageLocators.REMOVE_BTN_BY_NAME(product_name)
        self.js_click(locator)

    def click_continue_shopping(self):
        self.logger.info("Clicking Continue Shopping")
        self.js_click(CartPageLocators.CONTINUE_SHOPPING_BUTTON)

    def click_checkout(self):
        self.logger.info("Clicking Checkout button")
        self.js_click(CartPageLocators.CHECKOUT_BUTTON)

    def is_cart_empty(self):
        """
        Waits for all cart items to disappear from the DOM.
        """
        try:
            self.wait.wait_for_element_invisible(CartPageLocators.CART_ITEM)
            self.logger.info("Cart is successfully verified as empty")
            return True
        except Exception:
            empty = not self.is_element_displayed(CartPageLocators.CART_ITEM)
            self.logger.info(f"Checking if cart is empty fallback: {empty}")
            return empty
