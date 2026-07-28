from selenium.webdriver.common.by import By

class LoginPageLocators:
    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_CONTAINER = (By.CSS_SELECTOR, ".error-message-container.error")
    ERROR_CLOSE_BUTTON = (By.CLASS_NAME, "error-button")

class ProductsPageLocators:
    INVENTORY_CONTAINER = (By.CLASS_NAME, "inventory_container")
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_IMAGE = (By.CSS_SELECTOR, ".inventory_item_img img")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    SHOPPING_CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SHOPPING_CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    
    # Sidebar
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    
    # Dynamic XPath builders
    ADD_TO_CART_BTN_BY_NAME = lambda name: (By.XPATH, f"//div[text()='{name}']/ancestor::div[@class='inventory_item']//button[contains(@id, 'add-to-cart')]")
    REMOVE_BTN_BY_NAME = lambda name: (By.XPATH, f"//div[text()='{name}']/ancestor::div[@class='inventory_item']//button[contains(@id, 'remove')]")
    PRODUCT_LINK_BY_NAME = lambda name: (By.XPATH, f"//div[text()='{name}']")
    PRODUCT_IMAGE_LINK_BY_NAME = lambda name: (By.XPATH, f"//div[text()='{name}']/ancestor::div[@class='inventory_item']//div[@class='inventory_item_img']/a")

class CartPageLocators:
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BTN_BY_NAME = lambda name: (By.XPATH, f"//div[text()='{name}']/ancestor::div[@class='cart_item']//button[contains(@id, 'remove')]")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

class CheckoutPageLocators:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_CONTAINER = (By.CSS_SELECTOR, ".error-message-container")

class CheckoutOverviewLocators:
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")

class CheckoutCompleteLocators:
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
