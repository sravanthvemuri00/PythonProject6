from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest

@pytest.fixture(scope="class")
def test_setup(request):

    chrome_options = Options()
    chrome_options.add_argument("--headless=new")   # IMPORTANT
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=chrome_options)

    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    request.cls.driver = driver
    yield
    driver.quit()