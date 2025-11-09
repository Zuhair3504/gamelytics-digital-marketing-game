from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
import time

# Initialize the data
postLengths = [1000, 15000, 250, 10000, 500, 500, 5000, 1000, 1500, 250, 10000, 500, 500, 5000, 1000, 15000, 250, 10000, 500, 500, 5000, 1000, 15000, 250, 10000, 500, 500, 5000, 1000, 15000]
mediaTypes = ["image", "image", "image", "image", "video", "image", "image", "image", "image", "image", "image", "video", "image", "image", "image", "image", "image", "image", "video", "image", "image", "image", "image", "image", "image", "video", "image", "image", "image", "image"]
postingTimes = ["afternoon", "evening", "evening", "evening", "evening", "morning", "evening", "afternoon", "evening", "evening", "evening", "evening", "morning", "evening", "afternoon", "evening", "evening", "evening", "evening", "morning", "evening", "afternoon", "evening", "evening", "evening", "evening", "morning", "evening", "afternoon", "evening"]

# Set up the Chrome WebDriver
service = Service("Your chromedriver path")  # Make sure to have the correct path to your chromedriver
driver = webdriver.Chrome(service=service)

# Open the web page
driver.get("http://gamelytics.net/digital-marketing-game.html")

# Wait for page to load
time.sleep(2)  # Adjust this depending on how long the page takes to load

# Perform login
email_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "login-email"))
)
password_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "login-password"))
)

# Enter login credentials
email_input.send_keys("Your email")  # Replace with actual email
password_input.send_keys("Your password")  # Replace with actual password

# Click the login button
login_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-formid="membership-login-form"]'))
)
login_button.click()

# Optional delay to allow the page to load after login
time.sleep(5)

# Iterate through the data for 30 days
for i in range(30):
    # Set Post Length
    post_length_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "post_length"))
    )
    post_length_input.clear()
    post_length_input.send_keys(postLengths[i])

    # Select Media Type
    if mediaTypes[i] == "text":
        driver.find_element(By.ID, "text").click()
    elif mediaTypes[i] == "image":
        driver.find_element(By.ID, "image").click()
    elif mediaTypes[i] == "video":
        driver.find_element(By.ID, "video").click()
    elif mediaTypes[i] == "poll":
        driver.find_element(By.ID, "poll").click()

    # Set Posting Time
    if postingTimes[i] == "morning":
        driver.find_element(By.ID, "morning").click()
    elif postingTimes[i] == "afternoon":
        driver.find_element(By.ID, "afternoon").click()
    elif postingTimes[i] == "evening":
        driver.find_element(By.ID, "evening").click()

    # Submit the form
    submit_button = driver.find_element(By.CSS_SELECTOR, 'input[onclick="submit()"]')
    submit_button.click()

    # Optional delay between actions (adjust as needed)
    time.sleep(0)

time.sleep(3)

# Close the browser after the loop completes
driver.quit()
