"""Exercise 1: Capture browser screenshots from three websites."""
from pathlib import Path
from time import sleep

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)

WEBSITES = [
    ("wikipedia", "https://www.wikipedia.org/"),
    ("python", "https://www.python.org/"),
    ("selenium", "https://www.selenium.dev/"),
]


def main() -> None:
    driver = webdriver.Chrome()  # Selenium Manager handles the compatible driver.
    try:
        driver.maximize_window()

        for name, url in WEBSITES:
            print(f"Opening: {url}")
            driver.get(url)
            WebDriverWait(driver, 20).until(
                lambda browser: browser.execute_script("return document.readyState") == "complete"
            )
            sleep(2)  # Allow visible content to settle before capture.

            output_file = SCREENSHOT_DIR / f"{name}.png"
            if not driver.save_screenshot(str(output_file)):
                raise RuntimeError(f"Screenshot was not saved: {output_file}")
            print(f"Saved: {output_file.resolve()}")

        # Demonstrate the additional screenshot-return methods from the lab theory.
        base64_file = SCREENSHOT_DIR / "selenium_screenshot_base64.txt"
        base64_file.write_text(driver.get_screenshot_as_base64(), encoding="utf-8")
        png_file = SCREENSHOT_DIR / "selenium_screenshot_bytes.png"
        png_file.write_bytes(driver.get_screenshot_as_png())
        print(f"Saved Base64 data: {base64_file.resolve()}")
        print(f"Saved PNG bytes: {png_file.resolve()}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
