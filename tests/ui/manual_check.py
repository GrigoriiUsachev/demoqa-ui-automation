from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.demoqa_home_page import DemoQAPage


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://demoqa.com")

wait = WebDriverWait(driver, 15)

logo = wait.until(
    EC.visibility_of_element_located(DemoQAPage.LOGO)
)

assert logo.is_displayed(), "Logo is not visible"
print("✅ Logo found")

logo.click()
print("✅ Click performed")

driver.quit()