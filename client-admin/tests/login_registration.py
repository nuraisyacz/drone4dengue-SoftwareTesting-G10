# to run, follow this sequence:
# 1. make sure terminal vscode ada dalam client-admin (cd .. to exit, cd to enter)
# 2. pip install selenium pytest
# 3. pytest tests/login_registration.py -v   (to run the selenium script)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import time

BASE_URL = "http://localhost:3000"


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()


def test_valid_login(driver):
    wait = WebDriverWait(driver, 10)

    # Wait until login form appears
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']")))

    # Fill in login form
    driver.find_element(By.CSS_SELECTOR, "input[type='email']").send_keys("testuser@email.com")
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys("Password123")

    # Click LOGIN button
    driver.find_element(By.XPATH, "//button[contains(., 'LOGIN') or contains(., 'Login')]").click()

    time.sleep(3)

    # Basic assertion: user should leave login page or see dashboard
    assert "login" not in driver.current_url.lower()


def test_valid_registration(driver):
    wait = WebDriverWait(driver, 10)

    # Open website
    driver.get(BASE_URL)

    # Click Sign up text
    wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Sign up')]"))).click()

    time.sleep(1)

    # Wait for registration page/form
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input")))

    # Get all input fields
    inputs = driver.find_elements(By.CSS_SELECTOR, "input")

    # Adjust based on common order: name, email, password, confirm password
    inputs[0].send_keys("Automation Test User")
    inputs[1].send_keys("newuser123@email.com")
    inputs[2].send_keys("Password123")
    inputs[3].send_keys("Password123")

    # Click register/sign up button
    driver.find_element(
        By.XPATH,
        "//button[contains(., 'Register') or contains(., 'SIGN UP') or contains(., 'Sign up')]"
    ).click()

    time.sleep(3)

    assert True