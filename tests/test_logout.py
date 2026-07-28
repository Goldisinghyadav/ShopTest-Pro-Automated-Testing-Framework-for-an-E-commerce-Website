import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utilities.config_reader import ConfigReader
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

@pytest.mark.login
@pytest.mark.regression
@pytest.mark.smoke
def test_logout_successfully(driver):
    """
    Test Case: Logout Successfully
    Verifies that a user can securely logout from the application side menu.
    """
    logger.info("Starting test_logout_successfully")
    login_page = LoginPage(driver)
    login_page.load()
    
    # 1. Login
    login_page.login(ConfigReader.get_username(), ConfigReader.get_password())
    products_page = ProductsPage(driver)
    assert products_page.is_inventory_container_displayed(), "Failed to login before logout test"
    
    # 2. Logout
    products_page.logout()
    
    # 3. Verify we are back on login page
    assert login_page.is_login_form_displayed(), "Login form is not displayed after logging out"
    assert "index.html" in driver.current_url or driver.current_url == "https://www.saucedemo.com/" or "saucedemo.com" in driver.current_url, \
        f"URL does not represent login screen after logout. Current URL: {driver.current_url}"
    
    # 4. Attempt to navigate back directly to inventory.html and verify block
    logger.info("Attempting unauthorized direct navigation back to inventory.html")
    driver.get("https://www.saucedemo.com/inventory.html")
    
    # Verify redirected back or blocked (Saucedemo redirects back to '/' with an error message)
    error_msg = login_page.get_error_message()
    logger.info(f"Retrieved error message on unauthorized back access: '{error_msg}'")
    assert "you can only access" in error_msg.lower() or login_page.is_login_form_displayed(), \
        "User was able to access catalog or did not see validation error on direct access attempt after logout"
