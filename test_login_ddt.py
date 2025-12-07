import sys
import os

# Get the directory where the test file resides
current_dir = os.path.dirname(os.path.abspath(__file__))

# Add the directory to Python's search path
sys.path.append(current_dir)

# --- The rest of your imports follow ---
from excel_reader import get_test_data
# ... rest of the file ...




import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from excel_reader import get_test_data

# --- Test Data Source ---
# This calls the utility function to read the data from D:\Python\DataDriven\Login.xlsx
test_data = get_test_data()
URL = "https://www.saucedemo.com/"


# --- WebDriver Fixture ---
@pytest.fixture(scope="module")
def setup_driver():
    """Sets up and tears down the Chrome WebDriver for the test module."""
    try:
        # Initialize the WebDriver (make sure chromedriver is in your PATH)
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.implicitly_wait(10)
        yield driver  # Pass the driver object to the test function
    finally:
        # Teardown: Quit the driver after all tests are complete
        if 'driver' in locals() and driver:
            driver.quit()


# --- Data-Driven Test Function ---
@pytest.mark.parametrize("username, password, expected_result", test_data)
def test_saucedemo_login(setup_driver, username, password, expected_result):
    driver = setup_driver
    print(f"\n--- Running Test: User='{username}', Pass='{password}', Expected='{expected_result}' ---")

    # 1. Navigate to the login page
    driver.get(URL)

    # 2. Enter credentials
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)

    # 3. Click login
    driver.find_element(By.ID, "login-button").click()

    # 4. Assertions based on the Expected Result from the Excel file

    if expected_result == "Success":
        # Wait for the product page to load (Max 5 seconds)
        WebDriverWait(driver, 5).until(
            EC.url_to_be("https://www.saucedemo.com/inventory.html")
        )
        # Final assertion for successful login
        assert driver.current_url == "https://www.saucedemo.com/inventory.html", \
            f"❌ FAILED: Expected successful login for {username}, but stayed on {driver.current_url}"
        print(f"✅ PASSED: Successful login verified for user: {username}.")

    elif expected_result == "Failure":
        # Check for the generic invalid credential error message
        error_element = driver.find_element(By.CSS_SELECTOR, 'h3[data-test="error"]')
        error_text = error_element.text
        assert "Username and password do not match" in error_text, \
            f"❌ FAILED: Expected generic error for {username}, but got: {error_text}"
        print(f"✅ PASSED: Expected failure message verified for user: {username}.")

    elif expected_result == "Locked":
        # Check for the specific 'locked out' user error message
        error_element = driver.find_element(By.CSS_SELECTOR, 'h3[data-test="error"]')
        error_text = error_element.text
        assert "Sorry, this user has been locked out" in error_text, \
            f"❌ FAILED: Expected 'locked out' error for {username}, but got: {error_text}"
        print(f"✅ PASSED: Expected 'locked out' message verified for user: {username}.")

    else:
        # Handle unexpected values in the Excel file
        pytest.fail(f"Invalid 'expected_result' in Excel for user {username}: {expected_result}")