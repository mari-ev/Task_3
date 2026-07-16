from .base_page import BasePage
from locators import AccountPageLocators
from data import ACCOUNT_BASE, ORDER_HISTORY_PAGE, LOGIN_PAGE


class AccountPage(BasePage):
    def __init__(self, driver, url=None):
        super().__init__(driver, url or ACCOUNT_BASE)

    def is_on_profile(self):
        current = self.get_current_url()
        return ACCOUNT_BASE in current and ORDER_HISTORY_PAGE not in current

    def is_on_order_history(self):
        return self.wait_for_url_contains(ORDER_HISTORY_PAGE)

    def is_on_login_page(self):
        return self.wait_for_url_contains(LOGIN_PAGE)
    
    def go_to_order_history(self):
        self.safe_click(AccountPageLocators.ORDER_HISTORY_LINK)
        return self.wait_for_url_contains(ORDER_HISTORY_PAGE)

    def logout(self):
        self.safe_click(AccountPageLocators.LOGOUT_BUTTON)
        return self.wait_for_url_contains(LOGIN_PAGE)

