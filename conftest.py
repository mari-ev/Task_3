import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from test_data_helpers import generate_test_user
from selenium.webdriver.support import expected_conditions as EC
import requests
from data import BASE_URL

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        service = ChromeService(ChromeDriverManager().install())
        options = Options()
        driver = webdriver.Chrome(service=service, options=options)
    elif request.param == "firefox":
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)

    driver.maximize_window()

    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def chrome_driver():
    service = ChromeService(ChromeDriverManager().install())
    options = Options()
    driver = webdriver.Chrome(service=service, options=options)

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def firefox_driver():
    service = FirefoxService(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def registered_user(driver):
    user_credentials = generate_test_user()
    create_response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json={
            "email": user_credentials["email"],
            "password": user_credentials["password"],
            "name": user_credentials["name"]
        }
    )

    try:
        create_json = create_response.json()
        if create_response.status_code != 200: 
            raise Exception(f"Не удалось создать пользователя: {create_json}")
    except ValueError:
        raise Exception(f"Некорректный ответ от API: {create_response.text}")

    user_info = create_json["user"]
    access_token = create_json["accessToken"]
    refresh_token = create_json["refreshToken"]

    user_data = {
        "email": user_info["email"],
        "password": user_credentials["password"],  # сохраняем пароль для UI‑логина
        "name": user_info["name"],
        "access_token": access_token,
        "refresh_token": refresh_token,
        "api_response": create_json
    }

    yield user_data

    requests.delete(f"{BASE_URL}/api/auth/user",headers={"Authorization": access_token})