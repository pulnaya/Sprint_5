from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginModalLocators
import data


class TestLogin:
    def test_login_user(self, driver, wait):
        driver.get(data.URL)
        driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()
        wait.until(EC.visibility_of_element_located(LoginModalLocators.EMAIL_INPUT))

        driver.find_element(*LoginModalLocators.EMAIL_INPUT).send_keys(data.EXISTING_USER_EMAIL)
        driver.find_element(*LoginModalLocators.PASSWORD_INPUT).send_keys(data.EXISTING_USER_PASSWORD)
        driver.find_element(*LoginModalLocators.LOGIN_BUTTON).click()
        wait.until(EC.invisibility_of_element_located(LoginModalLocators.LOGIN_BUTTON))

        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        profile_name_element = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_PROFILE_NAME))
        assert profile_name_element.text == 'User.'