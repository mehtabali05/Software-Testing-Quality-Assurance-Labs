
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

url = "https://demoqa.com/dynamic-properties"

# =====================================
# IMPLICIT WAIT
# =====================================

driver1 = webdriver.Chrome()

try:
    driver1.implicitly_wait(10)

    driver1.get(url)

    print("IMPLICIT WAIT")

    start = time.perf_counter()

    btn1 = driver1.find_element(
        By.ID, "enableAfter"
    )

    implicit_time = time.perf_counter() - start

    print("Button found:", btn1.text)
    print("Button enabled:", btn1.is_enabled())
    print("Time taken:", round(implicit_time, 2), "seconds")

finally:
    driver1.quit()


# =====================================
# EXPLICIT WAIT
# =====================================

driver2 = webdriver.Chrome()

try:
    driver2.get(url)

    wait = WebDriverWait(driver2, 15)

    print("\nEXPLICIT WAIT")

    start = time.perf_counter()

    btn2 = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "enableAfter")
        )
    )

    explicit_time = time.perf_counter() - start

    print("Button found:", btn2.text)
    print("Button enabled:", btn2.is_enabled())
    print("Time taken:", round(explicit_time, 2), "seconds")

    btn2.click()

    print("Button clicked successfully.")

finally:
    driver2.quit()


# =====================================
# COMPARISON
# =====================================

print("\nWAIT COMPARISON")
print("Implicit Wait:", round(implicit_time, 2), "seconds")
print("Explicit Wait:", round(explicit_time, 2), "seconds")

print("\nComparison completed.")
