import pytest
import time
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utilities.config_reader import ConfigReader
from utilities.excel_utility import ExcelUtility
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

@pytest.mark.login
@pytest.mark.regression
@pytest.mark.smoke
def test_valid_login(driver):
    """
    Test Case: Valid Login
    Verifies that a user can log in successfully with valid credentials.
    """
    logger.info("Starting test_valid_login")
    login_page = LoginPage(driver)
    login_page.load()
    
    username = ConfigReader.get_username()
    password = ConfigReader.get_password()
    
    login_page.login(username, password)
    
    products_page = ProductsPage(driver)
    assert products_page.is_inventory_container_displayed(), "Login failed: Inventory container not visible after login"
    assert "inventory.html" in products_page.get_current_url(), "URL does not contain inventory.html after successful login"
    
    # Cleanup: logout
    products_page.logout()

@pytest.mark.login
@pytest.mark.regression
@pytest.mark.parametrize("username, password, scenario", [row for row in ExcelUtility.get_sheet_data_as_list("testdata/test_data.xlsx", "LoginData") if row[2] != "valid"] + [("Standard_User", "secret_sauce", "case_sensitivity")])
def test_invalid_login_parameterized(driver, username, password, scenario):
    """
    Test Case: Parameterized Negative Logins
    Verifies proper error messages are shown for locked, wrong, or blank inputs.
    """
    logger.info(f"Starting test_invalid_login_parameterized: scenario='{scenario}'")
    login_page = LoginPage(driver)
    login_page.load()
    
    login_page.login(username, password)
    
    # Retrieve the error message displayed on the page
    error_msg = login_page.get_error_message()
    logger.info(f"Retrieved login error message: '{error_msg}'")
    
    # Validate specific error text based on the scenario
    if scenario == "locked_out":
        assert "locked out" in error_msg.lower(), f"Unexpected error message for locked out user: {error_msg}"
    elif scenario == "empty_username":
        assert "username is required" in error_msg.lower(), f"Unexpected error message for empty username: {error_msg}"
    elif scenario == "empty_password":
        assert "password is required" in error_msg.lower(), f"Unexpected error message for empty password: {error_msg}"
    else:  # invalid_username or invalid_password
        assert "do not match any user" in error_msg.lower(), f"Unexpected error message for invalid credentials: {error_msg}"

@pytest.mark.login
@pytest.mark.regression
def test_performance_glitch_user(driver):
    """
    Test Case: Performance Glitch User
    Verifies that the performance_glitch_user can login successfully,
    and measures the login response time (should complete, but takes ~5 seconds).
    """
    logger.info("Starting test_performance_glitch_user")
    login_page = LoginPage(driver)
    login_page.load()
    
    start_time = time.time()
    login_page.login("performance_glitch_user", "secret_sauce")
    end_time = time.time()
    
    elapsed_time = end_time - start_time
    logger.info(f"Login elapsed time for performance_glitch_user: {elapsed_time:.2f} seconds")
    
    products_page = ProductsPage(driver)
    assert products_page.is_inventory_container_displayed(), "Login failed for performance glitch user"
    
    # We log performance warning if it takes more than 4 seconds (standard on SauceDemo is 5s)
    if elapsed_time > 4.0:
        logger.warning(f"Performance Glitch detected: login took {elapsed_time:.2f} seconds (expected delay)")
        
    products_page.logout()

@pytest.mark.login
@pytest.mark.regression
def test_error_container_close_button(driver):
    """
    Test Case: Error Container Close Button
    Verifies that the login error container can be dismissed by clicking the close button.
    """
    logger.info("Starting test_error_container_close_button")
    login_page = LoginPage(driver)
    login_page.load()
    
    # 1. Trigger error
    login_page.login("", "")
    assert login_page.is_error_displayed(), "Error container not displayed after failed login attempt"
    
    # 2. Click close button
    login_page.click_error_close_button()
    
    # 3. Assert error container disappears
    import time
    time.sleep(0.3)
    assert not login_page.is_error_displayed(), "Error container is still visible after clicking the close button"

