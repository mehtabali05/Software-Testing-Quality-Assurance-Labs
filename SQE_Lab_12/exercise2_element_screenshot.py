"""Exercise 2: Capture only the header element from SauceDemo."""
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


def main() -> None:
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)
    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")

        wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Capture the visible application header, not the entire browser window.
        header = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".header_container"))
        )
        output_file = SCREENSHOT_DIR / "saucedemo_header.png"
        if not header.screenshot(str(output_file)):
            raise RuntimeError(f"Element screenshot was not saved: {output_file}")

        print(f"Saved element screenshot: {output_file.resolve()}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
