import allure
import pytest
from locators import MainPageLocators, ModalLocators
from data import FEED_PAGE, MAIN_PAGE
from pages.base_page import BasePage
from test_data_helpers import login_user, wait_until_value_increases
from pages.main_page import MainPage


@allure.feature("Навигация по страницам")
class TestNavigationFlows:
    """Тесты на переходы между страницами"""

    @allure.story("Переход в Ленту заказов")
    def test_navigate_to_order_feed(self, driver):
        page = MainPage(driver)

        with allure.step("Открываем главную страницу и ждём исчезновения оверлея"):
            page.open()
            page.wait_for_main_modal_to_disappear()

        with allure.step("Переходим в Ленту заказов"):
            feed_page = page.go_to_feed()

        assert FEED_PAGE in feed_page.get_current_url(), (
        f"Ошибка: ожидался URL с '{FEED_PAGE}', но получен: '{feed_page.get_current_url()}'"
    )

    @allure.story("Переход из Ленты в Конструктор бургеров")
    def test_navigate_from_feed_to_constructor(self, driver):
        main_page = MainPage(driver)

        with allure.step("Открываем главную страницу и ждём исчезновения оверлея"):
            main_page.open()
            main_page.wait_for_main_modal_to_disappear()

        feed_page = main_page.go_to_feed()

        with allure.step("Переходим в Конструктор бургеров"):
            returned_to_main = feed_page.go_to_constructor()

        header_element = returned_to_main.find_visible_element(MainPageLocators.CONSTRUCTOR_PAGE_HEADER)
        
        assert header_element.text == "Соберите бургер", f"Ожидался заголовок 'Соберите бургер', но был: '{header_element.text}'"



@allure.feature("Модальные окна")
class TestModalWindows:
    """Тесты модальных окон (ингредиенты, крестик)"""

    @allure.story("Открытие модального окна ингредиента")
    def test_click_ingredient_opens_modal(self, driver):
        page = MainPage(driver)

        with allure.step("Открываем главную и ждём исчезновения оверлея"):
            page.open()
            page.wait_for_main_modal_to_disappear()

        with allure.step("Открываем модальное окно ингредиента"):
            page.open_first_ingredient_modal()

        assert page.is_element_visible(MainPageLocators.MODAL_OVERLAY_INGREDIENT), "Модальное окно не открылось"

    @allure.story("Закрытие модального окна по крестику")
    def test_close_modal_by_cross(self, driver):
        page = MainPage(driver)

        with allure.step("Открываем главную, ждём оверлей и открываем модалку"):
            page.open()
            page.wait_for_main_modal_to_disappear()
            page.open_first_ingredient_modal()

        with allure.step("Закрываем модальное окно по крестику"):
            page.close_modal_by_cross()

        assert not page.is_element_visible(MainPageLocators.MODAL_OVERLAY_INGREDIENT), "Модальное окно всё ещё видно!"



@allure.feature("Оформление заказа и работа с ингредиентами")
class TestOrderCreation:
    """Тесты создания заказа и добавления ингредиентов"""

    @allure.story("Drag-and-drop работает в Chrome")
    def test_add_ingredient_via_drag_and_drop_chrome(self, chrome_driver):
        driver = chrome_driver
        page = MainPage(driver)

        with allure.step("Открываем главную страницу"):
            page.open()

        initial_count = page.get_ingredient_counter()

        with allure.step("Добавляем ингредиент через drag-and-drop"):
            page.add_ingredient_via_drag_and_drop()

        final_count = wait_until_value_increases(
            driver=driver,
            value_func=page.get_ingredient_counter,
            initial_value=initial_count,
            timeout=15,
            message="Счётчик ингредиентов не увеличился после драга"
        )

        assert final_count > initial_count, (
            f"Драг не сработал в Chrome. Было: {initial_count}, стало: {final_count}"
        )

    @allure.story("Drag-and-drop нестабилен в Firefox (xfail)")
    @pytest.mark.xfail(reason="Known instability of drag-and-drop in Firefox")
    def test_add_ingredient_via_drag_and_drop_firefox(self, firefox_driver):
        driver = firefox_driver
        page = MainPage(driver)

        with allure.step("Открываем главную страницу"):
            page.open()

        initial_count = page.get_ingredient_counter()

        with allure.step("Добавляем ингредиент через drag-and-drop"):
            page.add_ingredient_via_drag_and_drop()

        final_count = wait_until_value_increases(
            driver=driver,
            value_func=page.get_ingredient_counter,
            initial_value=initial_count,
            timeout=15,
            message="Счётчик ингредиентов не увеличился после драга"
        )

        assert final_count > initial_count, (
            f"Драг не сработал в Firefox. Было: {initial_count}, стало: {final_count}"
        )

    @allure.story("Авторизованный пользователь может оформить заказ")
    def test_logged_user_can_place_order(self, driver, registered_user):
        with allure.step("Авторизуемся под тестовым пользователем"):
            login_user(driver, registered_user)

        page = MainPage(driver)

        with allure.step("Нажимаем кнопку оформления заказа"):
            confirm_text_element = page.place_order_and_get_confirmation()

        assert confirm_text_element.text.strip() == "Ваш заказ начали готовить", (
            f"Ожидался текст подтверждения, но получили: '{confirm_text_element.text}'"
        )
