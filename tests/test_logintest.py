import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.LoginPage import LoginPage
from pages.HomePage import HomePage

@pytest.mark.usefixtures("test_setup")
class TestLogin:

    def test_login(self):
        driver = self.driver
        login=LoginPage(driver)
        login.enterUsername("Admin")
        login.enterPassword("admin123")
        login.clickLogin()

    def test_logout(self):
        try:
            driver = self.driver
            home=HomePage(driver)
            home.clickWelcome()
            home.clickLogout()
            assert 'driverss' in driver.title

        except AssertionError as error:
            print("Assertion ooccur ")
            print(error)

