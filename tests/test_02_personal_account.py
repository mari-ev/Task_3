import allure
import pytest
from pages.main_page import MainPage
from pages.account_page import AccountPage
from data import ACCOUNT_BASE, LOGIN_PAGE, ORDER_HISTORY_PAGE
from test_data_helpers import login_user


@allure.feature("Личный кабинет и навигация")
class TestPersonalAccountNavigation:

    @allure.story("Переход в личный кабинет из главной страницы")
    def test_navigate_to_personal_account(self, driver, registered_user):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step("Авторизуемся под тестовым пользователем"):
            login_user(driver, registered_user)

        with allure.step("Переходим в личный кабинет"):
            main_page.go_to_personal_account()

        assert account_page.is_on_profile(), (
            f"[{driver.name}] Не удалось перейти в раздел личного кабинета. "
            f"Ожидаемая часть URL: {ACCOUNT_BASE}, текущий URL: {account_page.get_current_url()}"
        )


    @allure.story("Переход из личного кабинета в «Историю заказов»")
    def test_navigate_to_order_history(self, driver, registered_user):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step("Авторизуемся и переходим в личный кабинет"):
            login_user(driver, registered_user)
            main_page.go_to_personal_account()

        with allure.step("Переходим в раздел «История заказов»"):
            account_page.go_to_order_history()

        assert account_page.is_on_order_history(), (
            f"Ожидался URL с {ORDER_HISTORY_PAGE}, но получили {account_page.get_current_url()}"
        )

    @allure.story("Выход из аккаунта (Logout)")
    def test_logout_user(self, driver, registered_user):
        main_page = MainPage(driver)
        account_page = AccountPage(driver)

        with allure.step("Авторизуемся и переходим в личный кабинет"):
            login_user(driver, registered_user)
            main_page.go_to_personal_account()

        with allure.step("Выполняем выход из аккаунта"):
            account_page.logout()

        assert account_page.is_on_login_page(), (
            f"Ожидался редирект на страницу логина {LOGIN_PAGE}, но получили {account_page.get_current_url()}"
        )
