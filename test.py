from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup driver (correct way)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Open LinkedIn login page
driver.get("https://www.linkedin.com/login")
time.sleep(3)

# Enter login details
driver.find_element(By.ID, "username").send_keys("vyshnaviandharika@gmail.com")
driver.find_element(By.ID, "password").send_keys("vyshhari")

# Click login button
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(5)

# Check login success
if "feed" in driver.current_url:
    print("Login Successful")

    # Get posts
    posts = driver.find_elements(By.XPATH, "//span[@dir='ltr']")
    
    print("\nTop 5 Posts:\n")
    for i in range(min(5, len(posts))):
        print(posts[i].text)

else:
    print("Login Failed")
    driver.save_screenshot("error.png")

# Close browser
driver.quit()