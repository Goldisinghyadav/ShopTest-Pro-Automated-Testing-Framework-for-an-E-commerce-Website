import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_complete_page import CheckoutCompletePage
from utilities.config_reader import ConfigReader
from utilities.random_data_generator import RandomDataGenerator
from utilities.excel_utility import ExcelUtility
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

@pytest.fixture(scope="function")
def cart_with_item_setup(driver):
    """
    Fixture to login and place 'Sauce Labs Backpack' ($29.99) and 'Sauce Labs Bolt T-Shirt' ($15.99) in the cart.
    """
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(ConfigReader.get_username(), ConfigReader.get_password())
    
    products_page = ProductsPage(driver)
    products_page.add_product_to_cart("Sauce Labs Backpack")
    products_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    products_page.go_to_cart()
    
    cart_page = CartPage(driver)
    cart_page.click_checkout()
    
    checkout_page = CheckoutPage(driver)
    yield checkout_page

@pytest.mark.checkout
@pytest.mark.regression
@pytest.mark.smoke
def test_checkout_valid_flow(cart_with_item_setup, driver):
    """
    Test Case: Valid Checkout & Payment Flow
    Verifies filling form, checking totals/tax, finishing order, and seeing success message.
    """
    logger.info("Starting test_checkout_valid_flow")
    checkout_page = cart_with_item_setup
    
    # Generate dynamic random details
    first_name = RandomDataGenerator.generate_first_name()
    last_name = RandomDataGenerator.generate_last_name()
    postal_code = RandomDataGenerator.generate_postal_code()
    
    # Fill checkout form
    checkout_page.enter_checkout_info(first_name, last_name, postal_code)
    checkout_page.click_continue()
    
    # Verify we are on Checkout Overview page (instantiate now)
    overview_page = CheckoutOverviewPage(driver)
    assert "checkout-step-two.html" in overview_page.get_current_url(), "Failed to reach checkout overview screen"
    
    # Validate items in overview
    items = overview_page.get_item_names()
    assert "Sauce Labs Backpack" in items
    assert "Sauce Labs Bolt T-Shirt" in items
    
    # Verify financial calculations (Backpack: 29.99, Bolt T-Shirt: 15.99)
    calculations_valid = overview_page.verify_order_calculations([29.99, 15.99])
    assert calculations_valid, "Checkout calculations (subtotal, tax, or total) are incorrect"
    
    # Finish Order
    overview_page.click_finish()
    
    # Verify Checkout Complete (instantiate now)
    complete_page = CheckoutCompletePage(driver)
    assert complete_page.is_success_header_displayed(), "Order completion header is not visible"
    assert "Thank you for your order!" in complete_page.get_complete_header(), "Successful order message was incorrect"
    
    # Back home
    complete_page.click_back_home()

@pytest.mark.checkout
@pytest.mark.regression
@pytest.mark.parametrize("first, last, zip_code, missing_field", [row for row in ExcelUtility.get_sheet_data_as_list("testdata/test_data.xlsx", "CheckoutData") if row[3] != "valid"])
def test_checkout_negative_validations(cart_with_item_setup, first, last, zip_code, missing_field):
    """
    Test Case: Checkout Negative Form Validations
    Verifies error notifications when first name, last name, or postal code is empty.
    """
    logger.info(f"Starting test_checkout_negative_validations: missing='{missing_field}'")
    checkout_page = cart_with_item_setup
    
    checkout_page.enter_checkout_info(first, last, zip_code)
    checkout_page.click_continue()
    
    error_msg = checkout_page.get_error_message()
    logger.info(f"Retrieved checkout error: '{error_msg}'")
    
    if "first" in missing_field:
        assert "first name is required" in error_msg.lower(), f"Unexpected error for missing first name: {error_msg}"
    elif "last" in missing_field:
        assert "last name is required" in error_msg.lower(), f"Unexpected error for missing last name: {error_msg}"
    elif "postal" in missing_field or "zip" in missing_field:
        assert "postal code is required" in error_msg.lower(), f"Unexpected error for missing postal code: {error_msg}"

@pytest.mark.checkout
@pytest.mark.regression
def test_cancel_checkout_step_one(cart_with_item_setup, driver):
    """
    Test Case: Cancel Checkout at Customer Details Page
    Verifies that clicking cancel at customer details form redirects back to Cart page.
    """
    logger.info("Starting test_cancel_checkout_step_one")
    checkout_page = cart_with_item_setup
    
    checkout_page.click_cancel()
    
    # Should redirect back to the cart.html page
    assert "cart.html" in driver.current_url, f"Expected redirect to cart.html, but URL is: {driver.current_url}"

@pytest.mark.checkout
@pytest.mark.regression
def test_cancel_checkout_step_two(cart_with_item_setup, driver):
    """
    Test Case: Cancel Checkout at Order Overview Page
    Verifies that clicking cancel at order overview page redirects back to Products catalog.
    """
    logger.info("Starting test_cancel_checkout_step_two")
    checkout_page = cart_with_item_setup
    
    # Proceed past step 1
    checkout_page.enter_checkout_info("John", "Doe", "12345")
    checkout_page.click_continue()
    
    # Cancel at step 2 (overview)
    overview_page = CheckoutOverviewPage(driver)
    overview_page.click_cancel()
    
    # Should redirect back to inventory.html
    products_page = ProductsPage(driver)
    assert products_page.is_inventory_container_displayed(), "Catalog was not displayed after cancelling checkout"
    assert "inventory.html" in driver.current_url, f"Expected redirect to inventory.html, but URL is: {driver.current_url}"
