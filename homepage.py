from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    def __init__(self, driver):
        self.driver = driver
  
        self.services_link = (By.LINK_TEXT, "Services")

    def open_website(self, url="https://mindriserstech.com/"):
        self.driver.get(url)



    def click_services(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.services_link)
        ).click()



