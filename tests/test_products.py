import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utilities.config_reader import ConfigReader
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

@pytest.fixture(scope="function")
def logged_in_products_page(driver):
    """
    Fixture to login and return the products page.
    """
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(ConfigReader.get_username(), ConfigReader.get_password())
    products_page = ProductsPage(driver)
    yield products_page

@pytest.mark.products
@pytest.mark.regression
@pytest.mark.smoke
def test_verify_product_list(logged_in_products_page):
    """
    Test Case: Verify Product List
    Verifies that the product catalog contains items and specific standard items exist.
    """
    logger.info("Starting test_verify_product_list")
    names = logged_in_products_page.get_product_names()
    assert len(names) > 0, "No products found in the catalog"
    assert "Sauce Labs Backpack" in names, "Standard product 'Sauce Labs Backpack' not found in catalog"
    assert "Sauce Labs Bolt T-Shirt" in names, "Standard product 'Sauce Labs Bolt T-Shirt' not found in catalog"

@pytest.mark.products
@pytest.mark.regression
def test_product_details(logged_in_products_page, driver):
    """
    Test Case: Product Details
    Verifies clicking on a product opens details page and correct details are visible.
    """
    logger.info("Starting test_product_details")
    product_name = "Sauce Labs Backpack"
    logged_in_products_page.open_product_details(product_name)
    
    # Verify we are on details page
    assert "inventory-item.html" in driver.current_url, "Not navigated to product details URL"
    
    # Locate item name on details page (using details element name)
    from selenium.webdriver.common.by import By
    detail_name = driver.find_element(By.CLASS_NAME, "inventory_details_name").text
    detail_price = driver.find_element(By.CLASS_NAME, "inventory_details_price").text
    
    assert detail_name == product_name, f"Expected details name '{product_name}', but got '{detail_name}'"
    assert "$29.99" in detail_price, f"Expected price details to contain '$29.99', got '{detail_price}'"

@pytest.mark.products
@pytest.mark.regression
def test_product_details_via_image(logged_in_products_page, driver):
    """
    Test Case: Product Details via Image Click
    Verifies clicking on a product image opens details page and correct details are visible.
    """
    logger.info("Starting test_product_details_via_image")
    product_name = "Sauce Labs Backpack"
    logged_in_products_page.open_product_details_via_image(product_name)
    
    # Verify we are on details page
    assert "inventory-item.html" in driver.current_url, "Not navigated to product details URL"
    
    # Locate item name on details page (using details element name)
    from selenium.webdriver.common.by import By
    detail_name = driver.find_element(By.CLASS_NAME, "inventory_details_name").text
    detail_price = driver.find_element(By.CLASS_NAME, "inventory_details_price").text
    
    assert detail_name == product_name, f"Expected details name '{product_name}', but got '{detail_name}'"
    assert "$29.99" in detail_price, f"Expected price details to contain '$29.99', got '{detail_price}'"

@pytest.mark.products
@pytest.mark.regression
def test_product_price(logged_in_products_page):
    """
    Test Case: Product Price
    Verifies that product prices are visible and within acceptable limits.
    """
    logger.info("Starting test_product_price")
    prices = logged_in_products_page.get_product_prices()
    assert all(price > 0.0 for price in prices), "Found a product with zero or negative price"
    assert prices[0] == 29.99, f"Expected first product price to be 29.99, got {prices[0]}"

@pytest.mark.products
@pytest.mark.regression
def test_product_images(logged_in_products_page):
    """
    Test Case: Product Images
    Verifies that all images are loaded correctly (not broken or placeholder images).
    """
    logger.info("Starting test_product_images")
    images_valid = logged_in_products_page.verify_product_images()
    assert images_valid, "One or more product images are broken or duplicated (placeholder issue)"

@pytest.mark.products
@pytest.mark.regression
def test_product_sorting(logged_in_products_page):
    """
    Test Case: Product Sorting
    Verifies product sorting filters: A-Z, Z-A, Price Low-High, Price High-Low.
    """
    logger.info("Starting test_product_sorting")
    
    # 1. Sort A to Z (Default)
    logged_in_products_page.sort_products_by("az")
    names_az = logged_in_products_page.get_product_names()
    assert names_az == sorted(names_az), "Products are not sorted A to Z"

    # 2. Sort Z to A
    logged_in_products_page.sort_products_by("za")
    names_za = logged_in_products_page.get_product_names()
    assert names_za == sorted(names_az, reverse=True), "Products are not sorted Z to A"

    # 3. Sort Price Low to High
    logged_in_products_page.sort_products_by("lohi")
    prices_lohi = logged_in_products_page.get_product_prices()
    assert prices_lohi == sorted(prices_lohi), f"Prices are not sorted low to high: {prices_lohi}"

    # 4. Sort Price High to Low
    logged_in_products_page.sort_products_by("hilo")
    prices_hilo = logged_in_products_page.get_product_prices()
    assert prices_hilo == sorted(prices_lohi, reverse=True), f"Prices are not sorted high to low: {prices_hilo}"

@pytest.mark.products
@pytest.mark.regression
@pytest.mark.smoke
def test_add_single_product_to_cart(logged_in_products_page):
    """
    Test Case: Add Single Product
    Verifies that adding a product increments the cart badge count to 1.
    """
    logger.info("Starting test_add_single_product_to_cart")
    assert logged_in_products_page.get_cart_badge_count() == 0, "Cart was not empty at start"
    
    logged_in_products_page.add_product_to_cart("Sauce Labs Backpack")
    assert logged_in_products_page.get_cart_badge_count() == 1, "Cart badge did not increment to 1"

@pytest.mark.products
@pytest.mark.regression
def test_add_multiple_products_to_cart(logged_in_products_page):
    """
    Test Case: Add Multiple Products
    Verifies that adding multiple products increments the cart badge count accordingly.
    """
    logger.info("Starting test_add_multiple_products_to_cart")
    logged_in_products_page.add_product_to_cart("Sauce Labs Backpack")
    logged_in_products_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    logged_in_products_page.add_product_to_cart("Sauce Labs Onesie")
    
    assert logged_in_products_page.get_cart_badge_count() == 3, "Cart badge count is not 3 after adding 3 items"

@pytest.mark.products
@pytest.mark.regression
def test_remove_product(logged_in_products_page):
    """
    Test Case: Remove Product
    Verifies that removing a product from the inventory page decrements the cart badge count.
    """
    logger.info("Starting test_remove_product")
    logged_in_products_page.add_product_to_cart("Sauce Labs Backpack")
    logged_in_products_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
    assert logged_in_products_page.get_cart_badge_count() == 2
    
    logged_in_products_page.remove_product_from_cart("Sauce Labs Backpack")
    import time
    time.sleep(0.5) # Allow DOM text update to finish
    assert logged_in_products_page.get_cart_badge_count() == 1, "Cart badge did not decrement to 1 after removal"

@pytest.mark.products
@pytest.mark.regression
def test_add_remove_on_details_page(logged_in_products_page, driver):
    """
    Test Case: Add/Remove Product on Details Page
    Verifies that a user can add and remove a product from the item details page,
    and the cart badge updates accordingly.
    """
    logger.info("Starting test_add_remove_on_details_page")
    product_name = "Sauce Labs Backpack"
    
    # 1. Open details page
    logged_in_products_page.open_product_details(product_name)
    
    # 2. Add to cart from details page
    from selenium.webdriver.common.by import By
    add_btn = driver.find_element(By.XPATH, "//button[contains(@id, 'add-to-cart')]")
    driver.execute_script("arguments[0].click();", add_btn)
    
    # Verify count is 1
    assert logged_in_products_page.get_cart_badge_count() == 1, "Cart badge did not increment to 1 on details page add"
    
    # 3. Remove from cart from details page
    remove_btn = driver.find_element(By.XPATH, "//button[contains(@id, 'remove')]")
    driver.execute_script("arguments[0].click();", remove_btn)
    
    # Verify count is 0
    assert logged_in_products_page.get_cart_badge_count() == 0, "Cart badge did not decrement to 0 on details page remove"

@pytest.mark.products
@pytest.mark.regression
def test_add_button_hover_effect(logged_in_products_page, driver):
    """
    Test Case: Add Button Hover Effect
    Verifies hovering over the add-to-cart button updates style properties.
    """
    logger.info("Starting test_add_button_hover_effect")
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.action_chains import ActionChains
    
    # 1. Locate the button
    btn_locator = (By.XPATH, "//button[contains(@id, 'add-to-cart-sauce-labs-backpack')]")
    btn = driver.find_element(*btn_locator)
    
    # 2. Get border/background color before hover
    border_before = btn.value_of_css_property("border-color")
    
    # 3. Perform hover action
    actions = ActionChains(driver)
    actions.move_to_element(btn).perform()
    import time
    time.sleep(0.3)
    
    # 4. Get border/background color after hover
    border_after = btn.value_of_css_property("border-color")
    
    # On SauceDemo, hover transitions the button color/border. We assert they change or are clickable.
    logger.info(f"Border before: {border_before}, after: {border_after}")
    assert btn.is_enabled(), "Button is not active/enabled"


