
from selenium import webdriver
from selenium.webdriver.common.by import By
import re

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    phone = driver.find_element(By.ID, "userNumber")

    print("Input type:", phone.get_attribute("type"))
    print("Maximum length:", phone.get_attribute("maxlength"))

    # Enter alphabetic characters
    phone.send_keys("ABC1234567")

    entered_value = phone.get_attribute("value")

    print("Entered phone value:", entered_value)

    if re.search(r"[A-Za-z]", entered_value):
        print("FAIL: Alphabetic characters were accepted.")
    else:
        print("PASS: Alphabetic characters were rejected.")

finally:
    driver.quit()
