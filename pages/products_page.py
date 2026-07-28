import time
from pages.base_page import BasePage
from locators.locators import ProductsPageLocators

class ProductsPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Synchronize: Wait for products container to be visible
        self.wait.wait_for_element_visible(ProductsPageLocators.INVENTORY_CONTAINER)
        # React Hydration Synchronization
        time.sleep(0.3)

    def is_inventory_container_displayed(self):
        return self.is_element_displayed(ProductsPageLocators.INVENTORY_CONTAINER)

    def get_product_names(self):
        elements = self.find_elements(ProductsPageLocators.PRODUCT_NAME)
        names = [el.text for el in elements]
        self.logger.info(f"Retrieved {len(names)} product names from inventory")
        return names

    def get_product_prices(self):
        elements = self.find_elements(ProductsPageLocators.PRODUCT_PRICE)
        prices = [float(el.text.replace("$", "")) for el in elements]
        self.logger.info(f"Retrieved product prices: {prices}")
        return prices

    def sort_products_by(self, option_value):
        self.logger.info(f"Sorting products by: {option_value}")
        self.select_dropdown_by_value(ProductsPageLocators.SORT_DROPDOWN, option_value)

    def add_product_to_cart(self, product_name):
        self.logger.info(f"Adding product to cart: '{product_name}'")
        locator = ProductsPageLocators.ADD_TO_CART_BTN_BY_NAME(product_name)
        self.js_click(locator)

    def remove_product_from_cart(self, product_name):
        self.logger.info(f"Removing product from cart: '{product_name}'")
        locator = ProductsPageLocators.REMOVE_BTN_BY_NAME(product_name)
        self.js_click(locator)

    def get_cart_badge_count(self):
        time.sleep(0.3) # Allow DOM updates to settle
        if self.is_element_displayed(ProductsPageLocators.SHOPPING_CART_BADGE):
            badge_text = self.get_text(ProductsPageLocators.SHOPPING_CART_BADGE)
            count = int(badge_text)
            self.logger.info(f"Cart badge count: {count}")
            return count
        self.logger.info("Cart badge is not visible (empty)")
        return 0

    def go_to_cart(self):
        self.logger.info("Navigating to Cart Page")
        self.click(ProductsPageLocators.SHOPPING_CART_LINK)

    def open_product_details(self, product_name):
        self.logger.info(f"Opening product details for: '{product_name}'")
        locator = ProductsPageLocators.PRODUCT_LINK_BY_NAME(product_name)
        self.click(locator)

    def open_product_details_via_image(self, product_name):
        self.logger.info(f"Opening product details via image for: '{product_name}'")
        locator = ProductsPageLocators.PRODUCT_IMAGE_LINK_BY_NAME(product_name)
        self.click(locator)

    def verify_product_images(self):
        elements = self.find_elements(ProductsPageLocators.PRODUCT_IMAGE)
        image_srcs = [el.get_attribute("src") for el in elements]
        self.logger.info(f"Retrieved image sources: {image_srcs}")
        
        if len(set(image_srcs)) == 1 and len(image_srcs) > 1:
            self.logger.warning("Duplicate product images detected! Possible problem_user environment.")
            return False
            
        for src in image_srcs:
            if "sl-404" in src or not src:
                self.logger.warning(f"Broken product image detected: {src}")
                return False
        return True

    def logout(self):
        self.logger.info("Logging out from application")
        self.js_click(ProductsPageLocators.BURGER_MENU)
        time.sleep(0.5) # Sidebar menu transition lag
        self.js_click(ProductsPageLocators.LOGOUT_LINK)
