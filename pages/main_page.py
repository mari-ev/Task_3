
from .base_page import BasePage
from data import BASE_URL
from locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class MainPage(BasePage):
    def __init__(self, driver, url=None):
        super().__init__(driver, url or BASE_URL)
    
    def get_ingredient_counter(self):
        element = self.wait.until(EC.visibility_of_element_located(MainPageLocators.BASKET_ITEM_COUNTER_NUM))
        text = element.text.strip()
        try:
            return int(text)
        except ValueError:
            return 0
    
    def drag_and_drop_fast(self, source_locator, target_locator):
        source = self.wait.until(EC.element_to_be_clickable(source_locator))
        target = self.wait.until(EC.presence_of_element_located(target_locator))

        actions = ActionChains(self.driver)
        actions.click_and_hold(source)
        actions.move_to_element(target)
        actions.release()
        actions.perform()
        return True

    def add_ingredient_to_basket(self, ingredient_locator):
        INGREDIENTS_CONTAINER = MainPageLocators.INGREDIENTS_CONTAINER 
        self.scroll_element_into_view(ingredient_locator, scroll_parent_locator=INGREDIENTS_CONTAINER)
        self.drag_and_drop_via_js(ingredient_locator, MainPageLocators.BASKET_LIST_CONTAINER)
    