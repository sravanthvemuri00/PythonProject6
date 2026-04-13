from selenium.webdriver.common.by import By
from selenium.webdriver.support import select
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.welcomeID="//p[@class='oxd-userdropdown-name']"
        self.logoutID="//a[normalize-space()='Logout']"

    def clickWelcome(self):
        self.wait.until(EC.presence_of_element_located((By.XPATH,self.welcomeID)))
        self.driver.find_element(By.XPATH,self.welcomeID).click()

    def clickLogout(self):
        self.wait.until(EC.presence_of_element_located((By.XPATH,self.logoutID))).click()
        print('Logout')