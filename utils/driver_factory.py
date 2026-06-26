from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def get_driver(headless=False):
    """
    Opens and returns a Chrome browser.
    headless=False means you WILL see the browser open.
    headless=True means browser runs invisibly in background.
    """
    options = Options()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)  # wait up to 10 seconds for elements to appear
    return driver