from .base_page import BasePage
from locators import ForgotPasswordPageLocators

class ForgotPasswordPage(BasePage):
    def __init__(self, driver, url):
        super().__init__(driver, url)

    def is_on_page(self):
        self.wait_for_url_contains("/forgot-password")
        return "/forgot-password" in self.get_current_url()

    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    def click_recover_button(self):
        self.click_element(ForgotPasswordPageLocators.RECOVER_BUTTON)
