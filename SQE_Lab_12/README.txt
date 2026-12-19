STQA LAB 06 - SELENIUM SCREENSHOTS

FILES
1. exercise1_browser_screenshots.py
   Opens Wikipedia, Python and Selenium websites and saves one browser screenshot per site.
   Also demonstrates Base64 and PNG-byte screenshot methods from the lab theory.

2. exercise2_element_screenshot.py
   Logs in to the public SauceDemo practice site and saves only its header element.

3. exercise3_failure_screenshot.py
   Runs a unittest with an intentionally incorrect expected page title. The test is expected to FAIL,
   and tearDown saves a timestamped screenshot before closing the browser.

SETUP (Windows CMD)
1. Open CMD in this folder.
2. (Optional) Create a virtual environment:
   py -m venv .venv
   .venv\Scripts\activate
3. Install Selenium:
   py -m pip install --upgrade selenium
4. Run each script:
   py exercise1_browser_screenshots.py
   py exercise2_element_screenshot.py
   py exercise3_failure_screenshot.py

REQUIREMENTS
- Python installed
- Google Chrome installed
- Internet connection
- Selenium 4.6+ recommended (Selenium Manager can obtain a compatible driver)

OUTPUT
All generated screenshots and screenshot data are saved in the screenshots folder.
The screenshots are viewport captures, not guaranteed full-page scrolling captures.

EXPECTED RESULT FOR EXERCISE 3
The unittest output should show FAIL because the expected title is deliberately incorrect.
A file such as failure_YYYYMMDD_HHMMSS.png should appear in screenshots.
This failure is intentional and demonstrates screenshot capture on test failure.

SUBMISSION
Submit the three Python scripts, the generated PNG files, and terminal screenshots/output showing the saved file names.
Do not submit a claimed test result unless you actually ran the script.



STQA_Lab06/
│
├── exercise1_browser_screenshots.py
├── exercise2_element_screenshot.py
├── exercise3_failure_screenshot.py
│
└── screenshots/
    ├── wikipedia.png
    ├── python.png
    ├── selenium.png
    ├── saucedemo_header.png
    ├── selenium_screenshot_bytes.png
    └── failure_TIMESTAMP.png