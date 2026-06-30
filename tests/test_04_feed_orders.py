import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, FeedPageLocators, OrderItemLocators, ModalOrderLocators, AccountMenuLocators, ModalLocators
from pages.base_page import BasePage
from data import BASE_URL, FEED_PAGE, MAIN_PAGE
from test_data_helpers import login_user, collect_order_numbers, extract_order_numbers_from_elements


@allure.feature("Лента заказов и проверка статусов заказов")
class TestFeedAndOrderChecks:

    @allure.story("Пользователь может открыть детали заказа в ленте")
    def test_logged_user_can_open_order_details(self, driver, registered_user):
        page = BasePage(driver, FEED_PAGE)

        with allure.step("Авторизуемся и открываем Ленту заказов"):
            login_user(driver, registered_user)
            page.open()
            wait = page.wait
            wait.until(EC.presence_of_all_elements_located(FeedPageLocators.ORDER_ITEM_IN_FEED))

        with allure.step("Открываем детали заказа из ленты"):
            page.safe_click(FeedPageLocators.ORDER_ITEM_IN_FEED, modal_locator=ModalLocators.OVERLAY)

        modal_number_element = wait.until(
            EC.visibility_of_element_located(OrderItemLocators.ORDER_NUMBER_IN_ITEM)
        )
        number_text = modal_number_element.text.strip()

        assert number_text.startswith("#"), (
            f"Ожидался номер заказа, начинающийся с '#', но получили: '{number_text}'"
        )


    @allure.story("Созданный заказ отображается в Истории и в Ленте заказов")
    def test_created_order_appears_in_history_and_feed(self, driver, registered_user):
        page = BasePage(driver, MAIN_PAGE)

        with allure.step("Авторизуемся, добавляем ингредиент и оформляем заказ"):
            login_user(driver, registered_user)
            page.drag_and_drop_via_js(
                MainPageLocators.INGREDIENT_DRAG_SOURCE,
                MainPageLocators.BASKET_LIST_CONTAINER
            )
            page.safe_click(MainPageLocators.ORDER_BUTTON, modal_locator=ModalLocators.OVERLAY)
            # Закрываем модалку подтверждения — это часть оформления заказа
            page.safe_click(
                MainPageLocators.MODAL_CLOSE_BUTTON,
                hover_before_click=True
            )
            page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)

        with allure.step("Переходим в Историю заказов и собираем номера"):
            page.safe_click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
            history_btn = page.wait.until(
                EC.element_to_be_clickable(AccountMenuLocators.HISTORY_ORDERS_ITEM)
            )
            history_btn.click()
            page.wait_for_url_contains('/account/order-history')
            history_numbers = collect_order_numbers(
                page.wait,
                FeedPageLocators.ORDER_ITEM_IN_HISTORY,
                OrderItemLocators.ORDER_NUMBER_IN_ITEM
            )

        with allure.step("Переходим в Ленту заказов и собираем номера"):
            page.safe_click(MainPageLocators.ORDER_FEED_LINK, modal_locator=ModalLocators.OVERLAY)
            page.wait_for_url_contains('/feed')
            feed_numbers = collect_order_numbers(
                page.wait,
                FeedPageLocators.ORDER_ITEM_IN_FEED,
                OrderItemLocators.ORDER_NUMBER_IN_ITEM
            )

        assert (
            len(history_numbers) > 0 and
            len(feed_numbers) > 0 and
            not history_numbers.isdisjoint(feed_numbers)
        ), (
            f"Проверка не пройдена: История={history_numbers}, Лента={feed_numbers}. "
            f"Общих номеров: {len(history_numbers & feed_numbers)}"
        )


    @allure.story("Счётчик «Всего» увеличивается после оформления нового заказа")
    def test_total_orders_counter_increases_after_new_order(self, driver, registered_user):
        page = BasePage(driver, MAIN_PAGE)

        with allure.step("Авторизуемся и переходим в Ленту, фиксируем счётчик «Всего» до"):
            login_user(driver, registered_user)
            page.safe_click(MainPageLocators.ORDER_FEED_LINK, modal_locator=ModalLocators.OVERLAY)
            page.wait_for_url_contains('/feed')

            el_before = page.wait.until(
                EC.visibility_of_element_located(FeedPageLocators.FEED_TOTAL_NUMBER)
            )
            total_before = int(''.join(filter(str.isdigit, el_before.text.strip())))

        with allure.step("Оформляем новый заказ на главной странице"):
            page.open()
            page.drag_and_drop_via_js(
                MainPageLocators.INGREDIENT_DRAG_SOURCE,
                MainPageLocators.BASKET_LIST_CONTAINER
            )
            page.safe_click(MainPageLocators.ORDER_BUTTON, modal_locator=ModalLocators.OVERLAY)
            page.safe_click(
                MainPageLocators.MODAL_CLOSE_BUTTON,
                hover_before_click=True
            )

        with allure.step("Возвращаемся в Ленту и проверяем, что счётчик увеличился"):
            page.safe_click(MainPageLocators.ORDER_FEED_LINK, modal_locator=ModalLocators.OVERLAY)
            page.wait_for_url_contains('/feed')

            el_after = page.wait.until(
                EC.visibility_of_element_located(FeedPageLocators.FEED_TOTAL_NUMBER)
            )
            total_after = int(''.join(filter(str.isdigit, el_after.text.strip())))

        assert total_after == total_before + 1, (
            f"Счётчик 'Всего' не увеличился корректно. До={total_before}, После={total_after}. "
            f"Ожидается: До + 1."
        )


    @allure.story("Счётчик «Сегодня» увеличивается после оформления нового заказа")
    def test_today_orders_counter_increases_after_new_order(self, driver, registered_user):
        page = BasePage(driver, MAIN_PAGE)

        with allure.step("Авторизуемся и переходим в Ленту, фиксируем счётчик «Сегодня» до"):
            login_user(driver, registered_user)
            page.safe_click(MainPageLocators.ORDER_FEED_LINK, modal_locator=ModalLocators.OVERLAY)
            page.wait_for_url_contains('/feed')

            el_before = page.wait.until(
                EC.visibility_of_element_located(FeedPageLocators.FEED_TODAY_NUMBER)
            )
            total_before = int(''.join(filter(str.isdigit, el_before.text.strip())))

        with allure.step("Оформляем новый заказ на главной странице"):
            page.open()
            page.drag_and_drop_via_js(
                MainPageLocators.INGREDIENT_DRAG_SOURCE,
                MainPageLocators.BASKET_LIST_CONTAINER
            )
            page.safe_click(MainPageLocators.ORDER_BUTTON, modal_locator=ModalLocators.OVERLAY)
            page.safe_click(
                MainPageLocators.MODAL_CLOSE_BUTTON,
                hover_before_click=True
            )

        with allure.step("Возвращаемся в Ленту и проверяем, что счётчик «Сегодня» увеличился"):
            page.safe_click(MainPageLocators.ORDER_FEED_LINK, modal_locator=ModalLocators.OVERLAY)
            page.wait_for_url_contains('/feed')

            el_after = page.wait.until(
                EC.visibility_of_element_located(FeedPageLocators.FEED_TODAY_NUMBER)
            )
            total_after = int(''.join(filter(str.isdigit, el_after.text.strip())))

        assert total_after == total_before + 1, (
            f"Счётчик не увеличился корректно. До={total_before}, После={total_after}. "
            f"Ожидается: До + 1."
        )


    @allure.story("Новый заказ появляется в рабочей ленте заказов")
    def test_new_order_appears_in_work_section(self, driver, registered_user):
        page = BasePage(driver, BASE_URL)

        with allure.step("Авторизуемся и оформляем заказ с двумя ингредиентами"):
            login_user(driver, registered_user)
            page.drag_and_drop_via_js(
                MainPageLocators.INGREDIENT_DRAG_SOURCE,
                MainPageLocators.BASKET_LIST_CONTAINER
            )
            page.drag_and_drop_via_js(
                MainPageLocators.SAUCE_DRAG_SOURCE,
                MainPageLocators.BASKET_LIST_CONTAINER
            )
            page.safe_click(MainPageLocators.ORDER_BUTTON, modal_locator=ModalLocators.OVERLAY)

            new_order_number_str = page.wait_for_element_text_not_equal(
                ModalOrderLocators.MODAL_ORDER_NUMBER,
                forbidden_text="9999",
                timeout=45
            )
            new_order_number = int(new_order_number_str)

            page.safe_click(
                MainPageLocators.MODAL_CLOSE_BUTTON,
                hover_before_click=True
            )

        with allure.step("Переходим в Ленту и ищем новый заказ в рабочей секции"):
            page.safe_click(MainPageLocators.ORDER_FEED_LINK, modal_locator=ModalLocators.OVERLAY)
            page.wait_for_url_contains('/feed')

            work_list_element = page.wait.until(
                EC.presence_of_element_located(FeedPageLocators.WORK_ORDERS_LIST)
            )
            order_items = work_list_element.find_elements(*FeedPageLocators.WORK_ORDER_ITEM)

            all_work_numbers = extract_order_numbers_from_elements(order_items)

        assert new_order_number in all_work_numbers, (
            f"Заказ №{new_order_number} не найден в ленте. Список: {all_work_numbers}"
        )
