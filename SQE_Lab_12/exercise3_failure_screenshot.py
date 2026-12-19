"""Exercise 3: Save a timestamped screenshot when a unittest fails."""
from datetime import datetime
from pathlib import Path
import unittest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

BASE_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


class ScreenshotOnFailureTest(unittest.TestCase):
    def setUp(self) -> None:
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://www.saucedemo.com/")
        WebDriverWait(self.driver, 20).until(
            lambda browser: browser.execute_script("return document.readyState") == "complete"
        )

    def test_example_failure(self) -> None:
        """Intentional wrong expected title to demonstrate failure evidence."""
        self.assertEqual(self.driver.title, "This is an intentionally incorrect title")

    def tearDown(self) -> None:
        try:
            # unittest records test-method exceptions in _outcome.errors before tearDown.
            outcome = getattr(self, "_outcome", None)
            errors = getattr(outcome, "errors", []) if outcome is not None else []
            test_failed = any(test is self for test, _error in errors)

            if test_failed and self.driver:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_file = SCREENSHOT_DIR / f"failure_{timestamp}.png"
                if self.driver.save_screenshot(str(output_file)):
                    print(f"Failure screenshot saved: {output_file.resolve()}")
                else:
                    print(f"WARNING: Could not save failure screenshot: {output_file}")
        finally:
            if getattr(self, "driver", None):
                self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
