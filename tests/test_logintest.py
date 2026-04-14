import pytest

from pages.HomePage import HomePage
from pages.LoginPage import LoginPage


@pytest.mark.usefixtures("test_setup")
class TestLogin:

    def test_login_logout(self):
        driver = self.driver

        login = LoginPage(driver)
        login.enterUsername("Admin")
        login.enterPassword("admin123")
        login.clickLogin()

        home = HomePage(driver)
        home.clickWelcome()
        home.clickLogout()

        assert "OrangeHRM" in driver.title