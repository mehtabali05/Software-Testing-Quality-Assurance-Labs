
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Start Chrome
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

# Enter your name here
student_name = "Mehtab Ali"

try:
    # Open DemoQA Alerts
    driver.maximize_window()
    driver.get("https://demoqa.com/alerts")

    # =================================
    # 1. SIMPLE ALERT
    # =================================

    driver.find_element(By.ID, "alertButton").click()

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert

    print("1. SIMPLE ALERT")
    print("Alert message:", alert.text)

    alert.accept()
    print("Alert accepted successfully.\n")

    # =================================
    # 2. CONFIRM DIALOG
    # =================================

    driver.find_element(By.ID, "confirmButton").click()

    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert

    print("2. CONFIRM DIALOG")
    print("Confirm message:", confirm.text)

    # Dismiss means click Cancel
    confirm.dismiss()

    confirm_result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "confirmResult")
        )
    )

    print("Confirm result:", confirm_result.text)
    print()

    # =================================
    # 3. PROMPT DIALOG
    # =================================

    driver.find_element(By.ID, "promtButton").click()

    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert

    print("3. PROMPT DIALOG")
    print("Prompt message:", prompt.text)

    prompt.send_keys(student_name)
    prompt.accept()

    prompt_result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "promptResult")
        )
    )

    print("Prompt response:", prompt_result.text)

finally:
    # Close Chrome
    driver.quit()
    print("\nBrowser closed successfully.")
