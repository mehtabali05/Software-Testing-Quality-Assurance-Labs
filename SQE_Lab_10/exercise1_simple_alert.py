
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start Chrome
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    # Click the simple alert button
    driver.find_element(By.ID, "alertButton").click()

    # Wait until alert appears
    wait.until(EC.alert_is_present())

    # Switch to alert
    alert = driver.switch_to.alert

    # Read alert message
    print("Alert text:", alert.text)

    # Accept alert
    alert.accept()

    print("Alert accepted successfully.")

finally:
    driver.quit()
