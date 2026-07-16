import allure
import pytest
from pages.main_page import MainPage
from pages.feed_page import FeedPage
from data import FEED_PAGE, MAIN_PAGE
from test_data_helpers import login_user



@allure.feature("Лента заказов и проверка статусов заказов")
class TestFeedAndOrderChecks:
    
    @allure.story("Пользователь может открыть детали заказа в ленте")
    def test_logged_user_can_open_order_details(self, driver, registered_user):
        feed_page = FeedPage(driver, FEED_PAGE)

        with allure.step("Авторизуемся и открываем Ленту, ждём появления заказов"):
            login_user(driver, registered_user)
            feed_page.open_and_wait_orders()

        with allure.step("Открываем детали первого заказа из ленты"):
            feed_page.click_first_order_to_open_details()

        clean_number, full_number_text = feed_page.get_order_number_in_modal()

        assert full_number_text.startswith("#"), (
            f"Ожидался номер заказа, начинающийся с '#', но получили: '{full_number_text}'"
        )
    
    @allure.story("Созданный заказ отображается в Истории и в Ленте заказов")
    def test_created_order_appears_in_history_and_feed(self, driver, registered_user):
        main_page = MainPage(driver, MAIN_PAGE)
        feed_page = FeedPage(driver, FEED_PAGE)

        with allure.step("Авторизуемся и оформляем заказ"):
            login_user(driver, registered_user)
            main_page.add_ingredient_to_basket()
            main_page.place_order()
            main_page.get_order_number()
            main_page.close_modal_by_cross()

        with allure.step("Переходим в Историю заказов и собираем номера"):
            history_numbers = feed_page.go_to_history_and_collect_order_numbers()

        with allure.step("Переходим в Ленту заказов и собираем номера"):
            feed_numbers = feed_page.go_to_feed_and_collect_order_numbers()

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
        main_page = MainPage(driver, MAIN_PAGE)
        feed_page = FeedPage(driver, FEED_PAGE)

        with allure.step("Авторизуемся и переходим в Ленту, фиксируем счётчик «Всего» до"):
            login_user(driver, registered_user)
            main_page.go_to_feed()
            total_before = feed_page.get_total_orders_count()

        with allure.step("Оформляем новый заказ на главной странице"):
            main_page.open()
            main_page.add_ingredient_to_basket()
            main_page.place_order()
            main_page.get_order_number()
            main_page.close_modal_by_cross()

        with allure.step("Возвращаемся в Ленту и проверяем, что счётчик увеличился"):
            main_page.go_to_feed()
            total_after = feed_page.get_total_orders_count()

        assert total_after == total_before + 1, (
            f"Счётчик 'Всего' не увеличился корректно. До={total_before}, После={total_after}. "
            f"Ожидается: До + 1."
        )
    
    @allure.story("Счётчик «Сегодня» увеличивается после оформления нового заказа")
    def test_today_orders_counter_increases_after_new_order(self, driver, registered_user):
        main_page = MainPage(driver, MAIN_PAGE)
        feed_page = FeedPage(driver, FEED_PAGE)

        with allure.step("Авторизуемся и переходим в Ленту, фиксируем счётчик «Сегодня» до"):
            login_user(driver, registered_user)
            main_page.go_to_feed()
            total_before = feed_page.get_today_orders_count()

        with allure.step("Оформляем новый заказ на главной странице"):
            main_page.open()
            main_page.add_ingredient_to_basket()
            main_page.place_order()
            main_page.get_order_number()
            main_page.close_modal_by_cross()

        with allure.step("Возвращаемся в Ленту и проверяем, что счётчик «Сегодня» увеличился"):
            main_page.go_to_feed()
            total_after = feed_page.get_today_orders_count()

        assert total_after == total_before + 1, (
            f"Счётчик не увеличился корректно. До={total_before}, После={total_after}. "
            f"Ожидается: До + 1."
        )

    def test_new_order_appears_in_work_section(self, driver, registered_user):
        main_page = MainPage(driver, MAIN_PAGE)
        feed_page = FeedPage(driver, FEED_PAGE)

        with allure.step("Авторизуемся и оформляем заказ"):
            login_user(driver, registered_user)
            main_page.wait_for_main_modal_to_disappear()
            main_page.add_ingredient_to_basket()
            main_page.place_order()

            new_order_number = main_page.get_order_number()
            allure.attach(str(new_order_number), "Номер нового заказа", allure.attachment_type.TEXT)

            main_page.close_modal_by_cross()

        with allure.step("Проверяем, что заказ есть в секции «В работе»"):
            feed_page.open()
            work_order_numbers = feed_page.get_work_section_order_numbers()
            allure.attach("\n".join(map(str, work_order_numbers)), "Заказы в секции «В работе»", allure.attachment_type.TEXT)

        assert new_order_number in work_order_numbers, (
            f"Ожидался заказ №{new_order_number} в секции «В работе», "
            f"но он не найден. Список: {work_order_numbers}"
        )
