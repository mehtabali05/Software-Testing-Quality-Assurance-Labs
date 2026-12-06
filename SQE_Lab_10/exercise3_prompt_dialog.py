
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

    # Click Prompt button
    driver.find_element(By.ID, "promtButton").click()

    # Wait for prompt dialog
    wait.until(EC.alert_is_present())

    # Switch to prompt
    prompt = driver.switch_to.alert

    # Print prompt message
    print("Prompt message:", prompt.text)

    # Enter your name
    prompt.send_keys("Mehtab Ali")

    # Accept prompt
    prompt.accept()

    # Find webpage response
    result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "promptResult")
        )
    )

    # Print response
    print("Prompt response:", result.text)

finally:
    driver.quit()
