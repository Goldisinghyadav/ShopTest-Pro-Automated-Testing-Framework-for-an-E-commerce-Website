import os
import datetime
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

class ScreenshotUtility:
    @staticmethod
    def capture_screenshot(driver, test_name):
        """
        Captures a screenshot of the current page and saves it to the screenshots/ folder.
        """
        # Create screenshots folder if it doesn't exist
        current_dir = os.path.dirname(os.path.abspath(__file__))
        screenshots_dir = os.path.join(current_dir, "..", "screenshots")
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)

        # Generate unique filename with timestamp
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{test_name}_{timestamp}.png"
        filepath = os.path.join(screenshots_dir, filename)

        try:
            logger.info(f"Attempting to capture screenshot for test: {test_name}")
            driver.save_screenshot(filepath)
            logger.info(f"Screenshot successfully saved to: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Failed to capture screenshot. Error: {str(e)}")
            return None
