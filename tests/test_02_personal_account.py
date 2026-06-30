import allure
import pytest
from pages.main_page import MainPage
from locators import MainPageLocators, AccountPageLocators
from data import ACCOUNT_BASE, LOGIN_PAGE, ORDER_HISTORY_PAGE
from test_data_helpers import login_user


@allure.feature("Личный кабинет и навигация")
class TestPersonalAccountNavigation:

    @allure.story("Переход в личный кабинет из главной страницы")
    def test_navigate_to_personal_account(self, driver, registered_user):
        main_page = MainPage(driver)

        with allure.step("Авторизуемся под тестовым пользователем"):
            login_user(driver, registered_user)

        with allure.step("Переходим в личный кабинет через кнопку в шапке"):
            main_page.safe_click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        assert ACCOUNT_BASE in main_page.get_current_url(), (
            f"[{driver.name}] Не удалось перейти в раздел личного кабинета. "
            f"Ожидаемая часть URL: {ACCOUNT_BASE}, текущий URL: {main_page.get_current_url()}"
        )


    @allure.story("Переход из личного кабинета в «Историю заказов»")
    def test_navigate_to_order_history(self, driver, registered_user):
        main_page = MainPage(driver)

        with allure.step("Авторизуемся под тестовым пользователем"):
            login_user(driver, registered_user)

        with allure.step("Открываем личный кабинет"):
            main_page.safe_click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        with allure.step("Переходим к разделу «История заказов»"):
            main_page.safe_click(AccountPageLocators.ORDER_HISTORY_LINK)

        assert ORDER_HISTORY_PAGE in driver.current_url, (
            f"Ожидался URL с {ORDER_HISTORY_PAGE}, но получили {driver.current_url}"
        )


    @allure.story("Выход из аккаунта (Logout)")
    def test_logout_user(self, driver, registered_user):
        main_page = MainPage(driver)

        with allure.step("Авторизуемся под тестовым пользователем"):
            login_user(driver, registered_user)

        with allure.step("Открываем личный кабинет"):
            main_page.safe_click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        with allure.step("Выполняем выход из аккаунта"):
            main_page.safe_click(AccountPageLocators.LOGOUT_BUTTON)
            main_page.wait.until(lambda d: LOGIN_PAGE in d.current_url)

        assert LOGIN_PAGE in driver.current_url, (
            f"Ожидался редирект на страницу логина {LOGIN_PAGE}, но получили {driver.current_url}"
        )
