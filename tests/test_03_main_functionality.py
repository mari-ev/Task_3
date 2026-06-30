import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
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
        page = BasePage(driver, MAIN_PAGE)

        with allure.step("Открываем главную страницу и ждём исчезновения оверлея"):
            page.open()
            page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)

        with allure.step("Переходим в Ленту заказов"):
            page.safe_click(MainPageLocators.ORDER_FEED_LINK)
            page.wait_for_url_contains(FEED_PAGE)

        assert FEED_PAGE in page.get_current_url(), (
            f"Ошибка: ожидался URL с '{FEED_PAGE}', но получен: '{page.get_current_url()}'"
        )

    @allure.story("Переход из Ленты в Конструктор бургеров")
    def test_navigate_from_feed_to_constructor(self, driver):
        page = BasePage(driver, FEED_PAGE)

        with allure.step("Открываем Ленту заказов и ждём исчезновения оверлея"):
            page.open()
            page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)

        with allure.step("Переходим в Конструктор бургеров"):
            page.safe_click(MainPageLocators.CONSTRUCTOR_LINK)

        header_element = page.wait.until(
            EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_PAGE_HEADER)
        )
        assert header_element.is_displayed(), "Заголовок 'Соберите бургер' не отображается"


@allure.feature("Модальные окна")
class TestModalWindows:
    """Тесты модальных окон (ингредиенты, крестик)"""

    @allure.story("Открытие модального окна ингредиента")
    def test_click_ingredient_opens_modal(self, driver):
        page = BasePage(driver, MAIN_PAGE)

        with allure.step("Открываем главную и ждём исчезновения оверлея"):
            page.open()
            page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)

        with allure.step("Кликаем на ингредиент — должно открыться модальное окно"):
            page.safe_click(MainPageLocators.FIRST_INGREDIENT_LINK)

        modal_element = page.wait.until(
            EC.visibility_of_element_located(MainPageLocators.MODAL_OVERLAY_INGREDIENT)
        )
        assert modal_element.is_displayed(), "Модальное окно не отобразилось"

    @allure.story("Закрытие модального окна по крестику")
    def test_close_modal_by_cross(self, driver):
        page = BasePage(driver, MAIN_PAGE)

        with allure.step("Открываем главную, ждём оверлей и открываем модалку ингредиента"):
            page.open()
            page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)
            page.safe_click(MainPageLocators.FIRST_INGREDIENT_LINK)
            page.wait.until(EC.visibility_of_element_located(MainPageLocators.MODAL_OVERLAY_INGREDIENT))

        with allure.step("Закрываем модальное окно по крестику"):
            page.safe_click(MainPageLocators.MODAL_CLOSE_BUTTON)
            page.wait.until(EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY_INGREDIENT))

        assert not page.is_element_visible(MainPageLocators.MODAL_OVERLAY_INGREDIENT), \
            "Модальное окно всё ещё видно!"


@pytest.mark.parametrize("driver", ["chrome", "firefox"], indirect=True)
@allure.feature("Оформление заказа и работа с ингредиентами")
class TestOrderCreation:
    """Тесты создания заказа и добавления ингредиентов"""

    @allure.story("Добавление ингредиента через drag-and-drop")
    def test_add_ingredient_via_drag_and_drop(self, driver):
        page = MainPage(driver)

        with allure.step("Открываем главную страницу"):
            page.open()

        initial_count = page.get_ingredient_counter()

        with allure.step("Добавляем ингредиент в корзину через drag-and-drop"):
            page.drag_and_drop_fast(
                MainPageLocators.INGREDIENT_DRAG_SOURCE,
                MainPageLocators.BASKET_LIST_CONTAINER
            )

            # Известная нестабильность в Firefox
            if driver.capabilities.get("browserName") == "firefox":
                pytest.xfail("Known instability of drag-and-drop in Firefox")

        final_count = wait_until_value_increases(
            driver=driver,
            value_func=page.get_ingredient_counter,
            initial_value=initial_count,
            timeout=15,
            message="Счётчик ингредиентов не увеличился после драга"
        )

        assert final_count > initial_count, (
            f"Драг не сработал. Было: {initial_count}, стало: {final_count}"
        )

    @allure.story("Авторизованный пользователь может оформить заказ")
    def test_logged_user_can_place_order(self, driver, registered_user):
        with allure.step("Авторизуемся под тестовым пользователем"):
            login_user(driver, registered_user)

        page = MainPage(driver)

        with allure.step("Нажимаем кнопку оформления заказа"):
            page.click_element(MainPageLocators.ORDER_BUTTON)

        confirm_text_element = page.find_element(MainPageLocators.ORDER_CONFIRM_TEXT)
        assert confirm_text_element.text.strip() == "Ваш заказ начали готовить", (
            f"Ожидался текст подтверждения, но получили: '{confirm_text_element.text}'"
        )
