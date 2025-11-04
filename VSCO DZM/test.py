from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Set up the WebDriver (using Chrome in this example)
driver = webdriver.Chrome()

# Open the website
driver.get("https://invu.ge")

# Wait for the login link to be present, then click it
try:
    desktop_login = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//a[@class="desktop-login"]'))
    )
    desktop_login.click()
    print("Clicked the login link.")

    # Wait for the email input to be present, then enter the email
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@id="email"]'))
    )
    email_input.send_keys("mumladzeana.2003@gmail.com")
    print("Entered email.")

    # Wait for the password input to be present, then enter the password
    password_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@id="password"]'))
    )
    password_input.send_keys("Niklaus123")
    print("Entered password.")

    # Wait for the submit button to be present, then click it
    submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@type="submit"]'))
    )
    submit_button.click()
    print("Clicked submit button.")

    # Wait for the 'დაიწყეთ შექმნა' link and click it
    create_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//a[@href="/templates"]'))
    )
    create_link.click()
    print("Clicked 'დაიწყეთ შექმნა' link.")

    # Wait for the first template card and click it
    first_template_card = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '(//div[contains(@class, "template-card")])[1]'))
    )
    first_template_card.click()
    print("Clicked the first template card.")

    # Wait for the input with the specific placeholder for event name
    event_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="text" and @placeholder="მაგალითად, ემა და ნოას ქორწილი"]'))
    )
    event_input.send_keys("Test Event Name")
    print("Entered event name.")

    # Wait for the date input and enter a date
    date_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="date" and contains(@class, "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent text-base")]'))
    )
    date_input.send_keys("2025-10-17")
    print("Entered date.")

    # Wait for the time input and enter a time
    time_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="time" and contains(@class, "w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent text-base")]'))
    )
    time_input.send_keys("12:00")
    print("Entered time.")

    # Wait for the input with the specific placeholder for location
    location_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="text" and @placeholder="მაგალითად, ცენტრალური პარკი, ნიუ-იორკი"]'))
    )
    location_input.send_keys("Test Location")
    print("Entered location.")

    # Wait for the textarea with the specific placeholder and enter a message
    message_textarea = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//textarea[@placeholder="დაამატეთ პერსონალური შეტყობინება თქვენი სტუმრებისთვის..."]'))
    )
    message_textarea.send_keys("Welcome to our event!")
    print("Entered personal message.")

    # Wait for the final submit button and click it
    final_submit_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@class="flex-1 bg-gradient-to-r from-primary-500 to-secondary-500 hover:from-primary-600 hover:to-secondary-600 disabled:from-gray-400 disabled:to-gray-500 text-white font-semibold py-3 px-6 rounded-lg transition-all duration-200 transform hover:scale-105 disabled:hover:scale-100 disabled:cursor-not-allowed"]'))
    )
    final_submit_button.click()
    print("Clicked the final submit button.")

    # Wait for the input with type, id, required, class, and placeholder attributes
    custom_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="text" and @id="your_id" and @required and contains(@class, "your_class") and @placeholder="your_placeholder"]'))
    )
    custom_input.send_keys("Test Value")
    print("Entered value in custom input.")
except Exception as e:
    print(f"Error: {e}")

# Keep the browser open for a while (optional)
input("Press Enter to close the browser...")

# Close the browser
driver.quit()