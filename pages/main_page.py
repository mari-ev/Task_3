
from .base_page import BasePage
from .feed_page import FeedPage
from .account_page import AccountPage
from data import BASE_URL
from locators import MainPageLocators, ModalOrderLocators, AccountPageLocators, ModalLocators
from selenium.webdriver.common.action_chains import ActionChains
from data import LOGIN_PAGE, ORDER_HISTORY_PAGE, ACCOUNT_BASE, FEED_PAGE

class MainPage(BasePage):
    def __init__(self, driver, url=None):
        super().__init__(driver, url or BASE_URL)
    
    def get_ingredient_counter(self):
        element = self.find_visible_element(MainPageLocators.BASKET_ITEM_COUNTER_NUM)
        text = element.text.strip()
        try:
            return int(text)
        except ValueError:
            return 0
    
    def drag_and_drop_fast(self, source_locator, target_locator):
        source = self.find_clickable_element(source_locator)
        target = self.find_element(target_locator)

        actions = ActionChains(self.driver)
        actions.click_and_hold(source)
        actions.move_to_element(target)
        actions.release()
        actions.perform()

    def add_ingredient_to_basket(self):
        self.drag_and_drop_via_js(
            MainPageLocators.INGREDIENT_DRAG_SOURCE,
            MainPageLocators.BASKET_LIST_CONTAINER
        )

    def place_order(self):
        self.safe_click(MainPageLocators.ORDER_BUTTON, modal_locator=ModalLocators.OVERLAY)
        return self
    
    def get_order_number(self, forbidden_text="9999", timeout=45) -> int:
        self.wait_for_element_text_not_equal(ModalOrderLocators.MODAL_ORDER_NUMBER, forbidden_text, timeout=timeout)
        element = self.find_visible_element(ModalOrderLocators.MODAL_ORDER_NUMBER)
        return int(element.text.replace('#', '').strip())

            
    def is_on_login_page(self):
        return LOGIN_PAGE in self.get_current_url()
    
    def is_on_order_history_page(self):
        return ORDER_HISTORY_PAGE in self.get_current_url()
    
    def is_on_personal_account_page(self):
        return ACCOUNT_BASE in self.get_current_url()
    
    def wait_until_authorized(self, timeout=30):
        self.wait_for_element_visible(AccountPageLocators.LOGOUT_BUTTON, timeout=timeout)

    def go_to_personal_account(self):
        self.safe_click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.wait_for_url_contains(ACCOUNT_BASE)
        return AccountPage(self.driver)
    
    def go_to_feed(self):
        self.safe_click(MainPageLocators.ORDER_FEED_LINK, modal_locator=ModalLocators.OVERLAY)
        self.wait_for_url_contains(FEED_PAGE)
        return FeedPage(self.driver, FEED_PAGE)
    
    def open_first_ingredient_modal(self):
        self.safe_click(MainPageLocators.FIRST_INGREDIENT_LINK)
        self.find_visible_element(MainPageLocators.MODAL_OVERLAY_INGREDIENT)
        return self

    def close_modal_by_cross(self):
        self.safe_click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_element_invisible(MainPageLocators.MODAL_OVERLAY_INGREDIENT)
        return self
    
    def add_ingredient_via_drag_and_drop(self):
        self.drag_and_drop_fast(
            MainPageLocators.INGREDIENT_DRAG_SOURCE,
            MainPageLocators.BASKET_LIST_CONTAINER
        )
        return self
    
    def place_order_and_get_confirmation(self):
        self.safe_click(MainPageLocators.ORDER_BUTTON)
        return self.find_visible_element(MainPageLocators.ORDER_CONFIRM_TEXT)
    
    def wait_for_main_modal_to_disappear(self):
        self.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)
        return self



