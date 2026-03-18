from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from conftest import driver
from locators import Locators
from helpers import generate_email

import data


class TestRegistration:
    def test_successful_registration(self, driver):
        driver.get(data.URL)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        driver.find_element(*Locators.NO_ACCOUNT_BUTTON).click()
        email = generate_email()
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*Locators.PASSWORD).send_keys('123456789')
        driver.find_element(*Locators.RE_PASSWORD).send_keys('123456789')
        driver.find_element(*Locators.SUBMIT_REGISTRATION).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.AVATAR))
        assert driver.current_url == 'https://qa-desk.stand.praktikum-services.ru/', f'Wrong URL after registration'
        assert driver.find_element(*Locators.AVATAR).is_displayed(), f'Avatar is not displayed'
        assert driver.find_element(*Locators.USER_NAME).text == 'User.', f'Wrong User Name'

    def test_wrong_email_registration_fail(self, driver):
        driver.get(data.URL)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        driver.find_element(*Locators.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*Locators.EMAIL_INPUT).send_keys('worng@email.t')
        driver.find_element(*Locators.PASSWORD).send_keys('123456789')
        driver.find_element(*Locators.RE_PASSWORD).send_keys('123456789')
        driver.find_element(*Locators.SUBMIT_REGISTRATION).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.REGISTRATION_ERROR))

        assert driver.find_element(*Locators.REGISTRATION_ERROR).is_displayed(), f'No "Ошибка" message'
        assert driver.find_element(*Locators.EMAIL_CONTAINER).value_of_css_property("border-top-color") == "rgba(255, 105, 114, 1)",f"Email not red"
        assert driver.find_element(*Locators.PASSWORD_CONTAINER).value_of_css_property("border-top-color") == "rgba(255, 105, 114, 1)", f"Password not red"
        assert driver.find_element(*Locators.RE_PASSWORD_CONTAINER).value_of_css_property("border-top-color") == "rgba(255, 105, 114, 1)", f"Re-Password not red"

    def test_registration_existing_user(self,driver):
        driver.get(data.URL)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        driver.find_element(*Locators.NO_ACCOUNT_BUTTON).click()
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(data.exist_user_email)
        driver.find_element(*Locators.PASSWORD).send_keys(data.exist_user_password)
        driver.find_element(*Locators.RE_PASSWORD).send_keys(data.exist_user_password)
        driver.find_element(*Locators.SUBMIT_REGISTRATION).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.REGISTRATION_ERROR))

        assert driver.find_element(*Locators.REGISTRATION_ERROR).is_displayed(), f'No "Ошибка" message'
        assert driver.find_element(*Locators.EMAIL_CONTAINER).value_of_css_property(
            "border-top-color") == "rgba(255, 105, 114, 1)", f"Email not red"
        assert driver.find_element(*Locators.PASSWORD_CONTAINER).value_of_css_property(
            "border-top-color") == "rgba(255, 105, 114, 1)", f"Password not red"
        assert driver.find_element(*Locators.RE_PASSWORD_CONTAINER).value_of_css_property(
            "border-top-color") == "rgba(255, 105, 114, 1)", f"Re-Password not red"
