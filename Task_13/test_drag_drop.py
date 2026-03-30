import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
import time

URL = "https://jqueryui.com/droppable/"


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def switch_to_iframe(driver):
    # switch to iframe where draggable element exists
    iframe = driver.find_element(By.CLASS_NAME, "demo-frame")
    driver.switch_to.frame(iframe)


# Positive Test
def test_drag_and_drop_success(driver):
    driver.get(URL)
    switch_to_iframe(driver)

    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")

    # perform drag and drop
    ActionChains(driver).drag_and_drop(source, target).perform()
    time.sleep(2)

    # verify drop success
    assert "Dropped!" in target.text


# Negative Test
def test_drag_and_drop_fail(driver):
    driver.get(URL)
    switch_to_iframe(driver)

    source = driver.find_element(By.ID, "draggable")
    wrong_target = driver.find_element(By.TAG_NAME, "body")

    # attempt drop on wrong target
    ActionChains(driver).drag_and_drop(source, wrong_target).perform()
    time.sleep(2)

    correct_target = driver.find_element(By.ID, "droppable")

    # verify drop did not happen
    assert "Dropped!" not in correct_target.text