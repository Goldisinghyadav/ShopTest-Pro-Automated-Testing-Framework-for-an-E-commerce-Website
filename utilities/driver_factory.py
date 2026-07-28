from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from utilities.config_reader import ConfigReader
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

class DriverFactory:
    @staticmethod
    def get_driver(browser_name=None, headless=None):
        """
        Initializes and returns a driver instance using Selenium's native Selenium Manager.
        """
        if browser_name is None:
            browser_name = ConfigReader.get_browser().lower()
        else:
            browser_name = browser_name.lower()
            
        if headless is None:
            headless = ConfigReader.get_headless()

        logger.info(f"Initializing driver for browser: '{browser_name}' (Headless: {headless})")

        try:
            if browser_name == "chrome":
                options = ChromeOptions()
                if headless:
                    options.add_argument("--headless=new")
                options.add_argument("--start-maximized")
                options.add_argument("--disable-gpu")
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-dev-shm-usage")
                # Selenium Manager handles the driver binary download natively
                driver = webdriver.Chrome(options=options)
                
            elif browser_name == "firefox":
                options = FirefoxOptions()
                if headless:
                    options.add_argument("-headless")
                # Selenium Manager handles GeckoDriver natively
                driver = webdriver.Firefox(options=options)
                driver.maximize_window()
                
            elif browser_name == "edge":
                options = EdgeOptions()
                if headless:
                    options.add_argument("--headless=new")
                options.add_argument("--start-maximized")
                # Selenium Manager handles Edge HTML/Chromium driver natively
                driver = webdriver.Edge(options=options)
                
            else:
                raise ValueError(f"Unsupported browser type: {browser_name}")
                
            # Set page load timeout
            driver.set_page_load_timeout(30)
            logger.info(f"Driver initialized successfully for: {browser_name}")
            return driver

        except Exception as e:
            logger.error(f"Failed to initialize driver for browser: {browser_name}. Error: {str(e)}")
            raise e
