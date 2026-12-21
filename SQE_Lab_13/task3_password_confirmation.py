
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    password_fields = driver.find_elements(
        By.CSS_SELECTOR, "input[type='password']"
    )

    print("Password fields found:", len(password_fields))

    if len(password_fields) < 2:
        print("BLOCKED: Password and Confirm Password")
        print("fields are not available on this form.")
    else:
        print("Both password fields are available.")

finally:
    driver.quit()
