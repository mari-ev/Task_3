import allure
import pytest
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from data import LOGIN_PAGE, FORGOT_PASSWORD_PAGE
from locators import LoginPageLocators, ModalLocators
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Авторизация и восстановление пароля")
class TestPasswordRecoveryFlows:
    """Тесты сценариев восстановления пароля"""

    @allure.story("Переход на страницу восстановления пароля")
    def test_navigate_to_forgot_password(self, driver):
        login_page = LoginPage(driver, LOGIN_PAGE)
        forgot_password_page = ForgotPasswordPage(driver, FORGOT_PASSWORD_PAGE)

        with allure.step("Открываем страницу логина"):
            login_page.open()

        # Оверлей ждём, но в шаг не выносим — это внутренняя подготовка страницы
        login_page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)

        with allure.step("Нажимаем ссылку «Забыли пароль?»"):
            login_page.safe_click(LoginPageLocators.FORGOT_PASSWORD_LINK)

        assert forgot_password_page.is_on_page(), "Не перешли на страницу восстановления пароля"


    @allure.story("Редирект после отправки формы восстановления пароля")
    def test_password_recovery_redirect(self, driver):
        login_page = LoginPage(driver, LOGIN_PAGE)
        forgot_password_page = ForgotPasswordPage(driver, FORGOT_PASSWORD_PAGE)

        with allure.step("Открываем страницу логина и переходим к восстановлению пароля"):
            login_page.open()
            login_page.wait_for_modal_overlay_to_disappear(ModalLocators.OVERLAY)
            login_page.safe_click(LoginPageLocators.FORGOT_PASSWORD_LINK)
            login_page.wait_for_url_contains("/forgot-password")

        test_email = "test+recovery@example.com"

        with allure.step(f"Вводим email для восстановления: {test_email}"):
            forgot_password_page.enter_email(test_email)

        current_url_before = driver.current_url

        with allure.step("Нажимаем кнопку «Восстановить»"):
            forgot_password_page.click_recover_button()

        wait = login_page.wait
        with allure.step("Ожидаем перехода на страницу сброса пароля"):
            wait.until(lambda d: d.current_url != current_url_before)

        assert "/reset-password" in driver.current_url, f"Редирект не произошёл. Текущий URL: {driver.current_url}"


@allure.feature("Страница логина")
class TestLoginPageInteractions:
    """Тесты взаимодействий на странице логина"""

    @allure.story("Проверка переключения видимости пароля (иконка глаза)")
    def test_toggle_password_visibility(self, driver):
        login_page = LoginPage(driver, LOGIN_PAGE)

        with allure.step("Открываем страницу логина"):
            login_page.open()

        # Опять же: ждём оверлей, но не делаем из этого отдельный шаг
        login_page.wait.until(EC.invisibility_of_element_located(ModalLocators.OVERLAY))

        password_input = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
        eye_icon = login_page.find_element(LoginPageLocators.PASSWORD_ICON)

        with allure.step("Кликаем по иконке «глаз», чтобы показать пароль"):
            eye_icon.click()

        wait = login_page.wait
        with allure.step("Проверяем, что пароль стал видимым (type=text)"):
            wait.until(lambda d: d.find_element(*LoginPageLocators.PASSWORD_INPUT).get_attribute("type") == "text")

        assert password_input.get_attribute("type") == "text", "Не удалось переключить видимость пароля"
