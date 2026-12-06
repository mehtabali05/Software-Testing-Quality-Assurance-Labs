
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start Chrome
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # Open DemoQA Alerts
    driver.get("https://demoqa.com/alerts")

    # Click confirmation button
    driver.find_element(By.ID, "confirmButton").click()

    # Wait for confirmation dialog
    wait.until(EC.alert_is_present())

    # Switch to confirmation dialog
    confirm = driver.switch_to.alert

    # Print confirmation message
    print("Confirm text:", confirm.text)

    # Click Cancel
    confirm.dismiss()

    # Find the result displayed on webpage
    result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "confirmResult")
        )
    )

    # Print webpage result
    print("Page result:", result.text)

finally:
    driver.quit()
