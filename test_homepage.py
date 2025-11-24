import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from homepage import HomePage

@pytest.fixture
def driver():
    options = Options()
    # optional: detach so the browser doesn't close immediately
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    yield driver
    driver.quit()

def test_open_and_click_services(driver):
    home = HomePage(driver)
    home.open_website("https://mindriserstech.com/")
    time.sleep(3)  # wait for page to load (you can remove later)
    
    home.click_services()
    time.sleep(5)  # wait to see the Services page

    # Optional: assert you are on the services page (URL or title)
    assert "services" in driver.current_url.lower()



