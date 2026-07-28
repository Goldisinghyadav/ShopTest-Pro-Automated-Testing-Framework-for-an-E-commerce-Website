import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.wait_utility import WaitUtility
from utilities.logger_utility import LoggerUtility

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtility(driver)
        self.logger = LoggerUtility.get_logger(self.__class__.__name__)

    def open_url(self, url):
        self.logger.info(f"Navigating to URL: {url}")
        self.driver.get(url)

    def find_element(self, locator):
        return self.wait.wait_for_element_visible(locator)

    def find_elements(self, locator):
        self.wait.wait_for_element_present(locator)
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.logger.info(f"Clicking on element with locator: {locator}")
        element = self.wait.wait_for_element_clickable(locator)
        try:
            element.click()
        except Exception as e:
            self.logger.warning(f"Standard click failed, attempting JS click. Error: {str(e)}")
            self.driver.execute_script("arguments[0].click();", element)

    def js_click(self, locator):
        """
        Clicks an element using JavaScript. Extremely reliable for bypassing layout shifts,
        overlapping elements, or React hydration lags.
        """
        self.logger.info(f"JS Clicking on element with locator: {locator}")
        # Wait for element to be present in DOM
        element = self.wait.wait_for_element_present(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def enter_text(self, locator, text):
        self.logger.info(f"Entering text '{text}' into element: {locator}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        element = self.find_element(locator)
        text = element.text
        self.logger.debug(f"Retrieved text '{text}' from element: {locator}")
        return text

    def is_element_displayed(self, locator, timeout=1):
        """
        Checks if an element is visible, waiting up to `timeout` seconds (default 1s).
        Allows fast presence verification without triggering long hangs on empty states.
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def select_dropdown_by_value(self, locator, value):
        self.logger.info(f"Selecting dropdown {locator} value: {value}")
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_value(value)

    def select_dropdown_by_text(self, locator, text):
        self.logger.info(f"Selecting dropdown {locator} text: {text}")
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)

    def get_current_url(self):
        url = self.driver.current_url
        self.logger.debug(f"Current page URL: {url}")
        return url

    def get_title(self):
        title = self.driver.title
        self.logger.debug(f"Current page Title: {title}")
        return title
