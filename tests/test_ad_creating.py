from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from conftest import driver
import data
from locators import Locators


class TestAdCreating:
    def test_ad_creating_unregistered_user_fail(self, driver):
        driver.get(data.URL)
        driver.find_element(*Locators.CREATING_AD_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.CREATING_AD_LOGIN_NEEDED))
        assert driver.find_element(*Locators.CREATING_AD_LOGIN_NEEDED).is_displayed(), f'No "Чтобы разместить объявление, авторизуйтесь" message'

    def test_ad_creating_registered_user_successful(self, driver):
        driver.get(data.URL)
        driver.find_element(*Locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.EMAIL_INPUT))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(data.exist_user_email)
        driver.find_element(*Locators.PASSWORD).send_keys(data.exist_user_password)
        driver.find_element(*Locators.LOGIN_BUTTON_EXIST_USER).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.AVATAR))
        driver.find_element(*Locators.CREATING_AD_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(Locators.AD_PRODUCT_NAME))
        driver.find_element(*Locators.AD_PRODUCT_NAME).send_keys(data.ad_product_name)
        driver.find_element(*Locators.AD_PRODUCT_DESCRIPTION).send_keys(data.ad_product_description)
        driver.find_element(*Locators.AD_PRODUCT_COST).send_keys(data.ad_product_cost)
        driver.get('https://qa-desk.stand.praktikum-services.ru/profile')
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(Locators.AD_IN_MY_PROFILE))
        assert driver.find_element(*Locators.AD_IN_MY_PROFILE).is_displayed(), f'Card is not displayed'
