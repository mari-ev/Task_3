import allure
import pytest
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from locators import ModalLocators
from data import LOGIN_PAGE, FORGOT_PASSWORD_PAGE, RESET_PASSWORD_PAGE, RECOVERY_EMAIL


@allure.feature("Авторизация и восстановление пароля")
class TestPasswordRecoveryFlows:
    """Тесты сценариев восстановления пароля"""

    @allure.story("Переход на страницу восстановления пароля")
    def test_navigate_to_forgot_password(self, driver):
        login_page = LoginPage(driver, LOGIN_PAGE)
        forgot_password_page = ForgotPasswordPage(driver, FORGOT_PASSWORD_PAGE)

        with allure.step("Открываем страницу логина"):
            login_page.open()

        with allure.step("Ждём исчезновения оверлея"):
            login_page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)

        with allure.step("Нажимаем ссылку «Забыли пароль?»"):
            login_page.click_forgot_password_link()

        assert forgot_password_page.is_on_page(), "Не перешли на страницу восстановления пароля"


    @allure.story("Редирект после отправки формы восстановления пароля")
    def test_password_recovery_redirect(self, driver):
        login_page = LoginPage(driver, LOGIN_PAGE)
        forgot_password_page = ForgotPasswordPage(driver, FORGOT_PASSWORD_PAGE)

        with allure.step("Открываем страницу логина и переходим к восстановлению пароля"):
            login_page.open()
            login_page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)
            login_page.click_forgot_password_link()
            login_page.wait_for_url_contains(FORGOT_PASSWORD_PAGE)

        with allure.step(f"Вводим email для восстановления: {RECOVERY_EMAIL}"):
            forgot_password_page.enter_email(RECOVERY_EMAIL)

        with allure.step("Нажимаем кнопку «Восстановить»"):
            forgot_password_page.click_recover_button()

        with allure.step("Ожидаем перехода на страницу сброса пароля"):
            forgot_password_page.wait_for_url_contains(RESET_PASSWORD_PAGE)

        assert forgot_password_page.is_on_reset_password_page(), f"Редирект не произошёл. Текущий URL: {forgot_password_page.get_current_url()}"


@allure.feature("Страница логина")
class TestLoginPageInteractions:
    """Тесты взаимодействий на странице логина"""

    @allure.story("Проверка переключения видимости пароля (иконка глаза)")
    def test_toggle_password_visibility(self, driver):
        login_page = LoginPage(driver, LOGIN_PAGE)

        with allure.step("Открываем страницу логина"):
            login_page.open()

        login_page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)

        with allure.step("Кликаем по иконке «глаз», чтобы показать пароль"):
            login_page.toggle_password_visibility()

        assert login_page.is_password_input_type_text(), "Не удалось переключить видимость пароля"
