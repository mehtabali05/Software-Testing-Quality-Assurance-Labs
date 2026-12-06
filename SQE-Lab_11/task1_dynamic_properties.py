
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    url = "https://demoqa.com/dynamic-properties"

    # =====================================
    # 1. BUTTON ENABLED AFTER A DELAY
    # =====================================

    driver.get(url)

    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    print("1. Enable After Button:")
    print("Button is now clickable:", btn.is_enabled())

    btn.click()

    print("Enable After button clicked.\n")

    # =====================================
    # 2. BUTTON COLOR CHANGES AFTER A DELAY
    # =====================================

    driver.get(url)

    color_btn = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "colorChange")
        )
    )

    # Store original color
    original_color = color_btn.value_of_css_property("color")

    # Wait until button color changes
    wait.until(
        lambda d: d.find_element(
            By.ID, "colorChange"
        ).value_of_css_property("color") != original_color
    )

    # Get updated button
    color_btn = driver.find_element(By.ID, "colorChange")

    new_color = color_btn.value_of_css_property("color")

    print("2. Color Change Button:")
    print("Original color:", original_color)
    print("New color:", new_color)

    color_btn.click()

    print("Color Change button clicked.\n")

    # =====================================
    # 3. BUTTON BECOMES VISIBLE
    # =====================================

    driver.get(url)

    visible_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )

    print("3. Visible After Button:")
    print("Button is now visible:", visible_btn.is_displayed())

    visible_btn.click()

    print("Visible After button clicked.")

finally:
    driver.quit()
    print("\nBrowser closed successfully.")
