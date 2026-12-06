
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Start Chrome
driver = webdriver.Chrome()

try:
    # Open DemoQA Dynamic Properties
    driver.get("https://demoqa.com/dynamic-properties")

    # Create explicit wait
    wait = WebDriverWait(driver, 15)

    # Start timer
    start_time = time.perf_counter()

    # Wait until button becomes clickable
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    # Print waiting time
    elapsed = time.perf_counter() - start_time

    print("Button text:", btn.text)
    print("Button clickable:", btn.is_enabled())
    print("Wait time:", round(elapsed, 2), "seconds")

    # Click button
    btn.click()

    print("Button clicked successfully.")

    # Wait until color-change element is visible
    elem = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "colorChange")
        )
    )

    # Print element information
    print("Color change element visible:", elem.text)

finally:
    # Close browser
    driver.quit()
