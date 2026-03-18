from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import driver
import data
from locators import Locators


class TestLogout:
    def test_successful_logout(self, driver):
        driver.get(data.URL)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.EMAIL_INPUT))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(data.exist_user_email)
        driver.find_element(*Locators.PASSWORD).send_keys(data.exist_user_password)
        driver.find_element(*Locators.LOGIN_BUTTON_EXIST_USER).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.AVATAR))
        driver.find_element(*Locators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until_not(expected_conditions.visibility_of_element_located(Locators.AVATAR))
        assert len(driver.find_elements(*Locators.AVATAR)) == 0, f'Avatar is  displayed'
        assert len(driver.find_elements(*Locators.USER_NAME)) == 0, f'User name is displayed'
        assert driver.find_element(*Locators.LOGIN_BUTTON).is_displayed(), f'"Вход и регистрация" button is not displayed'
