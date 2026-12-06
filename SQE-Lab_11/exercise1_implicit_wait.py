
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Start Chrome
driver = webdriver.Chrome()

try:
    # Set global implicit wait
    driver.implicitly_wait(10)

    # Open DemoQA Dynamic Properties
    driver.get("https://demoqa.com/dynamic-properties")

    # Locate button
    start_time = time.perf_counter()

    btn = driver.find_element(By.ID, "enableAfter")

    end_time = time.perf_counter()

    # Print button information
    print("Button text:", btn.text)
    print("Button enabled:", btn.is_enabled())

    # Print locating time
    print("Time taken:", round(end_time - start_time, 2), "seconds")

finally:
    # Close browser
    driver.quit()
