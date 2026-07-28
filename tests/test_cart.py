import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from utilities.config_reader import ConfigReader
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

@pytest.fixture(scope="function")
def logged_in_cart_test_setup(driver):
    """
    Sets up a logged-in session and returns the ProductsPage.
    """
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(ConfigReader.get_username(), ConfigReader.get_password())
    products_page = ProductsPage(driver)
    yield products_page

@pytest.mark.cart
@pytest.mark.regression
@pytest.mark.smoke
def test_verify_cart(logged_in_cart_test_setup, driver):
    """
    Test Case: Verify Cart
    Verifies that added products are displayed correctly on the cart page.
    """
    logger.info("Starting test_verify_cart")
    products_page = logged_in_cart_test_setup
    
    # Add items
    products_page.add_product_to_cart("Sauce Labs Backpack")
    products_page.add_product_to_cart("Sauce Labs Bike Light")
    
    # Go to cart
    products_page.go_to_cart()
    cart_page = CartPage(driver)
    
    # Verify items are in the cart
    cart_items = cart_page.get_cart_item_names()
    assert len(cart_items) == 2, f"Expected 2 items in cart, but found {len(cart_items)}"
    assert "Sauce Labs Backpack" in cart_items, "Sauce Labs Backpack not found in cart"
    assert "Sauce Labs Bike Light" in cart_items, "Sauce Labs Bike Light not found in cart"

@pytest.mark.cart
@pytest.mark.regression
def test_update_cart(logged_in_cart_test_setup):
    """
    Test Case: Update Cart
    Verifies cart status changes when elements are added and removed (cart dynamic updates).
    """
    logger.info("Starting test_update_cart")
    products_page = logged_in_cart_test_setup
    
    # Initial count
    assert products_page.get_cart_badge_count() == 0
    
    # Add 1 item
    products_page.add_product_to_cart("Sauce Labs Backpack")
    assert products_page.get_cart_badge_count() == 1
    
    # Remove it
    products_page.remove_product_from_cart("Sauce Labs Backpack")
    assert products_page.get_cart_badge_count() == 0

@pytest.mark.cart
@pytest.mark.regression
def test_remove_product_from_cart_page(logged_in_cart_test_setup, driver):
    """
    Test Case: Remove Product from Cart Page
    Verifies that a product can be removed directly from the Cart Page, and the cart updates.
    """
    logger.info("Starting test_remove_product_from_cart_page")
    products_page = logged_in_cart_test_setup
    
    # Add item
    products_page.add_product_to_cart("Sauce Labs Backpack")
    
    # Go to cart
    products_page.go_to_cart()
    cart_page = CartPage(driver)
    assert "Sauce Labs Backpack" in cart_page.get_cart_item_names()
    
    # Remove item from cart page
    cart_page.remove_product_from_cart("Sauce Labs Backpack")
    
    # Verify cart is empty
    assert cart_page.is_cart_empty(), "Cart was not empty after removing the only item from the cart page"
    assert "Sauce Labs Backpack" not in cart_page.get_cart_item_names(), "Item still present in cart list"

@pytest.mark.cart
@pytest.mark.regression
def test_continue_shopping(logged_in_cart_test_setup, driver):
    """
    Test Case: Continue Shopping
    Verifies that clicking 'Continue Shopping' redirects the user back to the products catalog.
    """
    logger.info("Starting test_continue_shopping")
    products_page = logged_in_cart_test_setup
    
    # Go to cart
    products_page.go_to_cart()
    cart_page = CartPage(driver)
    
    # Click continue shopping
    cart_page.click_continue_shopping()
    
    # Verify redirect
    products_page_redirected = ProductsPage(driver)
    assert products_page_redirected.is_inventory_container_displayed(), "Inventory catalog not visible after continuing shopping"
    assert "inventory.html" in driver.current_url, "Not redirected to inventory.html page"
