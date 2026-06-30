from faker import Faker
from pages.login_page import LoginPage
from data import  LOGIN_PAGE
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

def generate_test_user():
    fake = Faker()
    return {
        "email": fake.email(),
        "password": fake.password(length=10, special_chars=True, digits=True, upper_case=True, lower_case=True),
        "name": fake.name()
    }

def login_user(driver, user_data):
    login_page = LoginPage(driver, LOGIN_PAGE)
    login_page.open()
    login_page.login(user_data["email"], user_data["password"])

def collect_order_numbers(wait, items_locator, number_locator):
    items = wait.until(EC.presence_of_all_elements_located(items_locator))
    numbers = set()
    for item in items:
        try:
            num_el = item.find_element(*number_locator)
            txt = num_el.text.strip()
            if txt.startswith('#'):
                numbers.add(txt)
        except Exception:
            continue
    return numbers

def wait_until_value_increases(driver, value_func, initial_value, timeout=15, message="Значение не увеличилось"):
    wait = WebDriverWait(driver, timeout)

    def _condition(_):
        current = value_func()
        return current > initial_value

    try:
        wait.until(_condition)
        return value_func()
    except TimeoutException:
        raise AssertionError(message)

def extract_order_numbers_from_elements(elements):
    numbers = []
    for item in elements:
        text = item.text.strip()
        digits = ''.join(ch for ch in text if ch.isdigit())
        if digits:
            numbers.append(int(digits))
    return numbers
