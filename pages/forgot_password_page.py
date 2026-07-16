from .base_page import BasePage
from locators import ForgotPasswordPageLocators
from data import FORGOT_PASSWORD_PAGE, RESET_PASSWORD_PAGE

class ForgotPasswordPage(BasePage):
    def __init__(self, driver, url):
        super().__init__(driver, url)

    def is_on_page(self):
        self.wait_for_url_contains(FORGOT_PASSWORD_PAGE)
        return True

    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    def click_recover_button(self):
        self.safe_click(ForgotPasswordPageLocators.RECOVER_BUTTON)

    def is_on_reset_password_page(self):
        return RESET_PASSWORD_PAGE in self.get_current_url()
