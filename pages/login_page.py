from .base_page import BasePage
from locators import LoginPageLocators
from selenium.webdriver.support import expected_conditions as EC


from selenium.webdriver.support.ui import WebDriverWait
class LoginPage(BasePage):
    def __init__(self, driver, url):
        super().__init__(driver, url)  
        self.url = url

    def toggle_password_visibility(self):
        eye_icon = self.wait.until(
            EC.element_to_be_clickable(LoginPageLocators.PASSWORD_ICON)
        )
        eye_icon.click()
    
    def login(self, email, password):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON)
        
        self.wait.until(lambda d: self.driver.current_url != f"{self.url}")
        print(f"[DEBUG] LoginPage: Успешный редирект после логина. Новый URL: {self.driver.current_url}")
    