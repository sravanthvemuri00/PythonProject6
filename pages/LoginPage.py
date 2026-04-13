from selenium.webdriver.common.by import By


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

        self.usernameTB ="//input[@placeholder='Username']"
        self.password="//input[@placeholder='Password']"
        self.loginBtn="//button[normalize-space()='Login']"

    def enterUsername(self,username):
        self.driver.find_element(By.XPATH,self.usernameTB).clear()
        self.driver.find_element(By.XPATH,self.usernameTB).send_keys(username)

    def enterPassword(self,password):
        self.driver.find_element(By.XPATH,self.password).clear()
        self.driver.find_element(By.XPATH,self.password).send_keys(password)

    def clickLogin(self):
        self.driver.find_element(By.XPATH,self.loginBtn).click()

