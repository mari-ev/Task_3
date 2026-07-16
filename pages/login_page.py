from .base_page import BasePage
from locators import LoginPageLocators

class LoginPage(BasePage):
    def __init__(self, driver, url):
        super().__init__(driver, url)  

    def toggle_password_visibility(self):
         self.safe_click(LoginPageLocators.PASSWORD_ICON)
    
    def login(self, email, password):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON)
        self.wait_for(lambda d: d.current_url != self.url)
    
    def click_forgot_password_link(self):
        self.safe_click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    def is_password_input_type_text(self):
        self.wait_for(lambda d: 
            self.find_element(LoginPageLocators.PASSWORD_INPUT).get_attribute("type") == "text"
        )
        return True
