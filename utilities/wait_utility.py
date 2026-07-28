from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.config_reader import ConfigReader
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

class WaitUtility:
    def __init__(self, driver, timeout=None):
        self.driver = driver
        self.timeout = timeout if timeout is not None else ConfigReader.get_timeout()

    def wait_for_element_visible(self, locator):
        """
        Waits for the element to be visible in the DOM.
        """
        logger.debug(f"Waiting for element {locator} to be visible")
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except Exception as e:
            logger.error(f"Element {locator} was not visible within {self.timeout} seconds. Error: {str(e)}")
            raise e

    def wait_for_element_clickable(self, locator):
        """
        Waits for the element to be clickable (visible and enabled).
        """
        logger.debug(f"Waiting for element {locator} to be clickable")
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except Exception as e:
            logger.error(f"Element {locator} was not clickable within {self.timeout} seconds. Error: {str(e)}")
            raise e

    def wait_for_element_present(self, locator):
        """
        Waits for the element to be present in the DOM.
        """
        logger.debug(f"Waiting for element {locator} to be present in DOM")
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(locator)
            )
        except Exception as e:
            logger.error(f"Element {locator} was not present in DOM within {self.timeout} seconds. Error: {str(e)}")
            raise e

    def wait_for_element_invisible(self, locator):
        """
        Waits for the element to be invisible or not present in the DOM.
        """
        logger.debug(f"Waiting for element {locator} to be invisible")
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.invisibility_of_element_located(locator)
            )
        except Exception as e:
            logger.error(f"Element {locator} did not become invisible within {self.timeout} seconds. Error: {str(e)}")
            raise e

    def wait_for_text_present_in_element(self, locator, text):
        """
        Waits for specific text to be present in the element.
        """
        logger.debug(f"Waiting for text '{text}' in element {locator}")
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.text_to_be_present_in_element(locator, text)
            )
        except Exception as e:
            logger.error(f"Text '{text}' was not present in {locator} within {self.timeout} seconds. Error: {str(e)}")
            raise e
