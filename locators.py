from selenium.webdriver.common.by import By
from data import BUN_NAME, SAUCE_NAME

class ModalLocators:
    OVERLAY = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")


class MainPageLocators:
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")
    PERSONAL_ACCOUNT_TEXT = (By.XPATH, "//a[@href='/account']//span")

    CONSTRUCTOR_LINK = (By.XPATH, "//a[contains(., 'Конструктор')]")
    CONSTRUCTOR_TITLE = (By.CSS_SELECTOR, "h2, .Constructor_constructor__title__2l_4j")
    CONSTRUCTOR_PAGE_HEADER = (By.XPATH, "//*[contains(text(), 'Соберите бургер')]")

    ORDER_FEED_LINK = (By.XPATH, "//a[contains(@href, '/feed')]")
    FIRST_INGREDIENT_LINK = (By.CSS_SELECTOR, 'a.BurgerIngredient_ingredient__1TVf6')
    
    MODAL_OVERLAY_INGREDIENT = (By.CSS_SELECTOR, '[class*="modal_overlay"]')
    MODAL_CLOSE_BUTTON = (By.CSS_SELECTOR, 'button.close, button[aria-label="Закрыть"], button[class*="close"]')

    INGREDIENTS_CONTAINER = (By.CSS_SELECTOR, "div[class*='ingredients_menuContainer']")
    INGREDIENT_DRAG_SOURCE = (By.XPATH, f'//a[@draggable="true" and contains(., "{BUN_NAME}")]')
    SAUCE_DRAG_SOURCE = (By.XPATH, f'//a[@draggable="true" and contains(., "{SAUCE_NAME}")]')
    FILLING_DRAG_SOURCE = (By.CSS_SELECTOR, '.BurgerIngredients_ingredients__list__2A-mT a[href*="mineral"] .counter_counter__ZNLkj')

    BASKET_LIST_CONTAINER = (By.CSS_SELECTOR, ".BurgerConstructor_basket__list__l9dp_")
    BASKET_ITEM_COUNTER_NUM = (By.CSS_SELECTOR, 'div[class*="counter"] p[class*="counter__num"]')

    ORDER_BUTTON = (By.CSS_SELECTOR, 'button.button_button_type_primary__1O7Bx')
    ORDER_CONFIRM_TEXT = (By.XPATH, '//p[contains(text(), "Ваш заказ начали готовить")]')
    MODAL_WINDOW = (By.CLASS_NAME, 'Modal_modal__contentBox__sCy8X')


class BurgerIngredientsLocators:
    INGREDIENTS_CONTAINER = ".BurgerIngredients_ingredients__menuContainer__Xu3Mo"
    SECTION_HEADERS = ".BurgerIngredients_ingredients__menuContainer__Xu3Mo h2"
    INGREDIENT_ITEM = ".BurgerIngredient_ingredient__1TVf6"
    COUNTER_NUM = ".counter_counter__num__3nue1"


class AccountMenuLocators:
    HISTORY_ORDERS_ITEM = (By.XPATH, "//li[contains(@class, 'Account_listItem')]//a[contains(text(), 'История заказов')]")
    FEED_ORDERS_ITEM = (By.XPATH, "//li[contains(@class, 'Account_listItem')]//a[contains(text(), 'Лента Заказов')]")


class OrderItemLocators:
    """Локаторы для номера заказа ВНУТРИ карточки (в Ленте и Истории)"""
    ORDER_NUMBER_IN_ITEM = (By.CSS_SELECTOR, 'p.text.text_type_digits-default')


class ModalOrderLocators:
    """Локаторы для модалки ДЕТАЛЕЙ заказа (после клика по карточке)"""
    # ИСПРАВЛЕНО: номер в модалке — это <p>, а не <h2>
    # HTML: <p class="text text_type_digits-default mb-10 mt-5">#010405</p>
    # БЫЛО (неправильно):
    #MODAL_INGREDIENT_NUMBER = (By.CSS_SELECTOR, 'p.text_type_digits-default')
    # СТАЛО (правильно):
    MODAL_ORDER_NUMBER = (By.CSS_SELECTOR, '.Modal_modal__container__Wo2l_ h2.text_type_digits-large')


class FeedPageLocators:
    ORDER_ITEM_IN_FEED = (By.CSS_SELECTOR, 'li.OrderHistory_listItem__2x95r')
    ORDER_ITEM_IN_HISTORY = (By.CSS_SELECTOR, 'li.OrderHistory_listItem__2x95r')
    MODAL_CLOSE_BTN = (By.CSS_SELECTOR, 'button.Modal_modal__close__15Y9k')

    FEED_TOTAL_LABEL = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]")
    FEED_TOTAL_NUMBER = (By.XPATH, "//p[contains(text(), 'Выполнено за все время')]/following-sibling::p")

    FEED_TODAY_LABEL = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]")
    FEED_TODAY_NUMBER = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p")

    WORK_ORDERS_LIST = (By.CSS_SELECTOR, "ul.OrderFeed_orderList__cBvyi")
    WORK_ORDER_ITEM = (By.CSS_SELECTOR, "ul.OrderFeed_orderList__cBvyi > li.text.text_type_digits-default")
    STATUS_WORK_LABEL = (By.XPATH, "//p[contains(text(), 'В работе:')]")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following::input[1]")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following::input[1]")
    FORGOT_PASSWORD_LINK = (By.CSS_SELECTOR, 'a[href="/forgot-password"]')
    PASSWORD_ICON = (By.CSS_SELECTOR, "div.input__icon > svg")
    PASSWORD_CONTAINER = (By.CSS_SELECTOR, ".input.input_type_password")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")


class AccountPageLocators:
    LOGOUT_BUTTON = (By.XPATH, '//button[normalize-space()="Выход"]')
    ORDER_HISTORY_LINK = (By.CSS_SELECTOR, 'a[href="/account/order-history"]')


class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following::input[1]")
    RECOVER_BUTTON = (By.XPATH, "//button[contains(@class, 'button_button__33qZ0') and text()='Восстановить']")


class ResetPasswordPageLocators:
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following::input[1]")
    CODE_INPUT = (By.XPATH, "//label[text()='Введите код из письма']/following::input[1]")
    SAVE_BUTTON = (By.XPATH, "//button[contains(@class, 'button_button__33qZ0') and text()='Сохранить']")


class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following::input[1]")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following::input[1]")
    EMAIL_INPUT_ALT = (By.CSS_SELECTOR, "input[name='name']")
    EMAIL_INPUT_CLASS = (By.CSS_SELECTOR, "input.text.input__textfield[type='text']")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following::input[1]")
    PASSWORD_INPUT_TYPE = (By.CSS_SELECTOR, "input[type='password'].text.input__textfield")
    REGISTER_BUTTON = (By.CSS_SELECTOR, "button.button_button__33qZ0")
    LOGIN_LINK = (By.CSS_SELECTOR, "a.Auth_link__1fOlj")
