
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    # Locate Submit button
    submit = driver.find_element(By.ID, "submit")

    # Scroll to button and submit empty form
    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        submit
    )
    submit.click()

    # Inspect required fields
    for field_id in ["firstName", "lastName", "userNumber"]:
        field = driver.find_element(By.ID, field_id)

        message = field.get_property("validationMessage")
        border = driver.execute_script(
            "return getComputedStyle(arguments[0]).borderColor",
            field
        )

        print("\nField:", field_id)
        print("Validation message:", message)
        print("Border color:", border)

    # Check gender selection
    gender = driver.find_element(By.ID, "gender-radio-1")
    print("\nGender required:", gender.get_property("required"))
    print("Gender valid:", driver.execute_script(
        "return arguments[0].checkValidity()", gender
    ))

finally:
    driver.quit()
