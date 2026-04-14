from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    usernameTB = "//input[@placeholder='Username']"
    passwordTB = "//input[@placeholder='Password']"
    loginBTN = "//button[@type='submit']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def enterUsername(self, username):
        self.wait.until(EC.visibility_of_element_located((By.XPATH, self.usernameTB))).send_keys(username)

    def enterPassword(self, password):
        self.wait.until(EC.visibility_of_element_located((By.XPATH, self.passwordTB))).send_keys(password)

    def clickLogin(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.loginBTN))).click()