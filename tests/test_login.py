from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import driver
import data
from locators import Locators


class TestLogin:
    def test_successful_login(self, driver):
        driver.get(data.URL)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.EMAIL_INPUT))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(data.exist_user_email)
        driver.find_element(*Locators.PASSWORD).send_keys(data.exist_user_password)
        driver.find_element(*Locators.LOGIN_BUTTON_EXIST_USER).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.AVATAR))
        assert driver.current_url == 'https://qa-desk.stand.praktikum-services.ru/', f'Wrong URL after Login'
        assert driver.find_element(*Locators.AVATAR).is_displayed(), f'Avatar is not displayed'
        assert driver.find_element(*Locators.USER_NAME).text == 'User.', f'Wrong User Name'
