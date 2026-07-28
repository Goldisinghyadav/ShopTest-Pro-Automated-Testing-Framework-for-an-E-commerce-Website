import time
from pages.base_page import BasePage
from locators.locators import LoginPageLocators
from utilities.config_reader import ConfigReader

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = ConfigReader.get_url()

    def load(self):
        self.open_url(self.url)
        self.wait.wait_for_element_visible(LoginPageLocators.USERNAME_FIELD)
        # Verify password field masking (type="password") to cover TC_LOG_09
        password_el = self.find_element(LoginPageLocators.PASSWORD_FIELD)
        assert password_el.get_attribute("type") == "password", "Password input is not masked (missing type='password')"
        # React Hydration Synchronization
        time.sleep(0.3)
        return self

    def login(self, username, password):
        self.logger.info(f"Executing login with username: '{username}'")
        self.enter_text(LoginPageLocators.USERNAME_FIELD, username)
        self.enter_text(LoginPageLocators.PASSWORD_FIELD, password)
        # Use JS click for navigation transition
        self.js_click(LoginPageLocators.LOGIN_BUTTON)

    def get_error_message(self):
        self.logger.info("Retrieving login error message")
        if self.is_element_displayed(LoginPageLocators.ERROR_CONTAINER):
            return self.get_text(LoginPageLocators.ERROR_CONTAINER)
        return ""

    def click_error_close_button(self):
        self.logger.info("Clicking login error close button")
        self.click(LoginPageLocators.ERROR_CLOSE_BUTTON)

    def is_error_displayed(self):
        return self.is_element_displayed(LoginPageLocators.ERROR_CONTAINER)

    def is_login_form_displayed(self):
        return (self.is_element_displayed(LoginPageLocators.USERNAME_FIELD) and
                self.is_element_displayed(LoginPageLocators.PASSWORD_FIELD) and
                self.is_element_displayed(LoginPageLocators.LOGIN_BUTTON))
