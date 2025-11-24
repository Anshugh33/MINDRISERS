from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.services_link = (By.XPATH, "/html/body/header/nav/div/ul/li[2]/a")

        self.portfolio_link = (By.XPATH, "/html/body/header/nav/div/ul/li[3]/a")


    def open_website(self, url="https://mindriserstech.com/"):
        self.driver.get(url)



    def click_services(self):
        WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable(self.services_link)
        ).click()

    def click_portfolio(self):
        element = WebDriverWait(self.driver,5 ).until(
           EC.element_to_be_clickable(self.portfolio_link)
        )




