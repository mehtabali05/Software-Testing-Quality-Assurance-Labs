
"""Exercise 3: Save a timestamped screenshot whenever a unittest fails."""

from datetime import datetime
from pathlib import Path
import unittest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait


BASE_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


class ScreenshotOnFailureTest(unittest.TestCase):

    def setUp(self):
        self.driver = None
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://www.saucedemo.com/")

        WebDriverWait(self.driver, 20).until(
            lambda browser: browser.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    def test_example_failure(self):
        """Intentionally fail to demonstrate automatic screenshot capture."""

        self.assertEqual(
            self.driver.title,
            "This is an intentionally incorrect title"
        )

    def run(self, result=None):
        """Capture a screenshot if this test fails, then close the browser."""

        if result is None:
            result = self.defaultTestResult()

        try:
            return super().run(result)

        finally:
            driver = getattr(self, "driver", None)

            if driver is not None:
                try:
                    test_failed = (
                        any(test is self for test, _ in result.failures)
                        or any(test is self for test, _ in result.errors)
                    )

                    if test_failed:
                        timestamp = datetime.now().strftime(
                            "%Y%m%d_%H%M%S_%f"
                        )

                        output_file = (
                            SCREENSHOT_DIR
                            / f"failure_{timestamp}.png"
                        )

                        if driver.save_screenshot(str(output_file)):
                            print(
                                f"\nFailure screenshot saved: "
                                f"{output_file.resolve()}"
                            )
                        else:
                            print("\nWARNING: Screenshot could not be saved.")

                except Exception as error:
                    print(f"\nScreenshot error: {error}")

                finally:
                    driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
