import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://www.guvi.in/"


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def go_to_login_page(driver):
    driver.get(URL)

    # click Login button on homepage
    login_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "login-btn"))
    )
    login_btn.click()

    # wait for login page
    WebDriverWait(driver, 10).until(
        EC.url_contains("sign-in")
    )


#   Validate login page URL
def test_login_page_url(driver):
    go_to_login_page(driver)
    assert "https://www.guvi.in/sign-in/" in driver.current_url


#   Validate input fields
def test_login_fields(driver):
    go_to_login_page(driver)

    username = driver.find_element(By.ID, "email")
    password = driver.find_element(By.ID, "password")

    assert username.is_displayed() and username.is_enabled()
    assert password.is_displayed() and password.is_enabled()


#   Validate submit button
def test_submit_button(driver):
    go_to_login_page(driver)

    login_button = driver.find_element(By.ID, "login-btn")
    assert login_button.is_enabled()


#   Positive login (REQUIRED by question)
def test_valid_login(driver):
    go_to_login_page(driver)

    driver.find_element(By.ID, "email").send_keys("senthil123@gmail.com") # Wrong Credentials
    driver.find_element(By.ID, "password").send_keys("Password.123")

    driver.find_element(By.ID, "login-btn").click()

    # wait for successful login (URL change)
    WebDriverWait(driver, 20).until(
        lambda d: "sign-in" not in d.current_url
    )

    assert "sign-in" not in driver.current_url


#    Negative login
def test_invalid_login(driver):
    go_to_login_page(driver)

    driver.find_element(By.ID, "email").send_keys("senthil123@gmail.com")
    driver.find_element(By.ID, "password").send_keys("Password.123")

    driver.find_element(By.ID, "login-btn").click()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "invalid-feedback"))
    )

    assert "invalid" in driver.page_source.lower()