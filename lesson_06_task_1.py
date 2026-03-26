from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.implicitly_wait(20)

driver.get("http://uitestingplayground.com/ajax")
driver.find_element(By.ID, "ajaxButton").click()

green_banner = driver.find_element(By.CSS_SELECTOR, "p.bg-success")
    
print(green_banner.text)

driver.quit()