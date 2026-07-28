import os
import pytest
import allure
from utilities.driver_factory import DriverFactory
from utilities.config_reader import ConfigReader
from utilities.screenshot_utility import ScreenshotUtility
from utilities.logger_utility import LoggerUtility

try:
    import pytest_html
except ImportError:
    pytest_html = None

logger = LoggerUtility.get_logger(__name__)

def pytest_addoption(parser):
    """
    Register command-line arguments for browser and headless selections.
    """
    parser.addoption("--browser", action="store", default=None, help="Browser name: chrome, firefox, edge")
    parser.addoption("--headless", action="store", default=None, help="Headless mode: true, false")

@pytest.fixture(scope="function")
def driver(request):
    """
    Webdriver setup and teardown fixture. Initializes browser based on CLI flags or config.ini defaults.
    """
    # 1. Parse command-line parameters or fetch config fallback
    cli_browser = request.config.getoption("--browser")
    cli_headless = request.config.getoption("--headless")

    browser_name = cli_browser if cli_browser is not None else ConfigReader.get_browser()
    
    if cli_headless is not None:
        headless = cli_headless.lower() == "true"
    else:
        headless = ConfigReader.get_headless()

    logger.info(f"Fixture: spinning up driver. Browser='{browser_name}', Headless={headless}")

    # 2. Spin up driver
    driver_instance = DriverFactory.get_driver(browser_name=browser_name, headless=headless)
    
    # 3. Provide driver instance to test case
    yield driver_instance

    # 4. Teardown
    logger.info("Fixture: tearing down driver session.")
    try:
        driver_instance.quit()
    except Exception as e:
        logger.error(f"Error during driver teardown: {str(e)}")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook that executes after a test step. If the test fails, 
    captures a screenshot and attaches it to Allure/HTML reports.
    """
    outcome = yield
    report = outcome.get_result()
    
    # Trigger screenshot only on actual execution failure (not setup/teardown)
    if report.when == "call" and report.failed:
        # Check if the test has a driver instance
        if "driver" in item.fixturenames:
            try:
                driver_instance = item.funcargs["driver"]
                test_name = item.name
                
                # Capture screenshot on disk
                screenshot_path = ScreenshotUtility.capture_screenshot(driver_instance, test_name)
                
                if screenshot_path and os.path.exists(screenshot_path):
                    # Attach to Allure report if running
                    try:
                        with open(screenshot_path, "rb") as image_file:
                            allure.attach(
                                image_file.read(),
                                name=f"Failure_Screenshot_{test_name}",
                                attachment_type=allure.attachment_type.PNG
                            )
                        logger.info(f"Attached screenshot to Allure for failed test: {test_name}")
                    except Exception as ae:
                        logger.warning(f"Failed to attach screenshot to Allure. Error: {str(ae)}")
                        
                    # Also write path to html report if using pytest-html
                    if pytest_html:
                        try:
                            extras = getattr(report, "extra", [])
                            html = f'<div><img src="../screenshots/{os.path.basename(screenshot_path)}" alt="screenshot" style="width:304px;height:228px;" ' \
                                   f'onclick="window.open(this.src)" align="right"/></div>'
                            extras.append(pytest_html.extras.html(html))
                            report.extra = extras
                        except Exception:
                            pass
            except Exception as e:
                logger.error(f"Failed to execute screenshot on failure logic: {str(e)}")
