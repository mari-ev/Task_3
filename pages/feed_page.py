from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators import MainPageLocators, AccountMenuLocators, FeedPageLocators, OrderItemLocators, ModalLocators, ModalOrderLocators
from test_data_helpers import collect_order_numbers
from data import ORDER_HISTORY_PAGE


class FeedPage(BasePage):
    def open_and_wait_orders(self):
        self.open()
        self.find_element(FeedPageLocators.ORDER_ITEM_IN_FEED)
        return self

    def click_first_order_to_open_details(self):
        self.safe_click(
            FeedPageLocators.ORDER_ITEM_IN_FEED,
            modal_locator=ModalLocators.OVERLAY
        )
        return self

    def get_order_number_in_modal(self):
        el = self.find_visible_element(OrderItemLocators.ORDER_NUMBER_IN_ITEM)
        number_text = el.text.strip()
        clean_number = number_text.replace('#', '').strip()
        return clean_number, number_text
    
    def go_to_history(self):
        self.safe_click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON, modal_locator=ModalLocators.OVERLAY)
        history_btn = self.find_clickable_element(AccountMenuLocators.HISTORY_ORDERS_ITEM)
        history_btn.click()
        self.wait_for_url_contains(ORDER_HISTORY_PAGE)
        return self

    def go_to_history_and_collect_order_numbers(self) -> set[int]:
        self.go_to_history()
        return collect_order_numbers(
            self.wait,
            FeedPageLocators.ORDER_ITEM_IN_HISTORY,
            OrderItemLocators.ORDER_NUMBER_IN_ITEM
        )

    def go_to_feed_and_collect_order_numbers(self) -> set[int]:
        return collect_order_numbers(
            self.wait,
            FeedPageLocators.ORDER_ITEM_IN_FEED,
            OrderItemLocators.ORDER_NUMBER_IN_ITEM
        )
    
    def go_to_constructor(self):
        self.safe_click(MainPageLocators.CONSTRUCTOR_LINK)
        self.wait_for_url_contains("/")
        return self
    
    def get_total_orders_count(self) -> int:
        el = self.find_visible_element(FeedPageLocators.FEED_TOTAL_NUMBER)
        text = el.text.strip()
        return int(''.join(filter(str.isdigit, text)))
    
    def get_today_orders_count(self) -> int:
        el = self.find_visible_element(FeedPageLocators.FEED_TODAY_NUMBER)
        text = el.text.strip()
        return int(''.join(filter(str.isdigit, text)))
    
    def get_order_number_from_modal(self, forbidden_text="9999", timeout=45) -> int:
        self.wait_for_element_text_not_equal(ModalOrderLocators.MODAL_ORDER_NUMBER, forbidden_text, timeout=timeout)
        elem = self.find_visible_element(ModalOrderLocators.MODAL_ORDER_NUMBER)
        return int(elem.text.replace('#', '').strip())


    def get_work_section_order_numbers(self) -> list[int]:
        parent = self.find_element(FeedPageLocators.WORK_ORDERS_LIST)
        items = parent.find_elements(*FeedPageLocators.WORK_ORDER_ITEM)
        return [
            int(digits)
            for item in items
            if (digits := ''.join(filter(str.isdigit, item.text)))
        ]
