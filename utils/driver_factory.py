from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def get_driver(browser):
    if browser.lower() == "chrome":
        options = Options()
        options.add_argument("--start-maximized")

        # ✅ FORCE correct Chrome (Program Files version 147)
        options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

        service = Service(ChromeDriverManager().install())

        driver = webdriver.Chrome(
            service=service,
            options=options
        )
    else:
        raise Exception("Only Chrome supported currently")

    driver.implicitly_wait(5)
    return driver