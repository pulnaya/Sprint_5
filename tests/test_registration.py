from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginModalLocators, RegistrationModalLocators
import data
import helpers


class TestRegistration:
    def test_registration(self, driver, wait):
        driver.get(data.URL)

        driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()
        wait.until(EC.visibility_of_element_located(LoginModalLocators.NO_ACCOUNT_LINK))
        
        driver.find_element(*LoginModalLocators.NO_ACCOUNT_LINK).click()

        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT))
        
        email = helpers.create_email()
        password = helpers.create_password()
        driver.find_element(*RegistrationModalLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationModalLocators.PASSWORD_REPEAT_INPUT).send_keys(password)
    
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()
        
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        profile_name_element = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_PROFILE_NAME))
        assert profile_name_element.text == 'User.', f"Ожидалось имя 'User.', но было получено '{profile_name_element.text}'"


    def test_registration_with_invalid_email(self, driver, wait):
        driver.get(data.URL)
        driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()

        wait.until(EC.visibility_of_element_located(LoginModalLocators.NO_ACCOUNT_LINK))
        driver.find_element(*LoginModalLocators.NO_ACCOUNT_LINK).click()

        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT))

        email = data.INVALID_EMAIL
        password = helpers.create_password()

        driver.find_element(*RegistrationModalLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationModalLocators.PASSWORD_REPEAT_INPUT).send_keys(password)
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.ERROR_FIELD))

        email_error_message = wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_ERROR_MESSAGE))
        assert email_error_message.text == "Ошибка"

    def test_registration_with_existing_user_email(self, driver, wait):
        driver.get(data.URL)
        driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()
        wait.until(EC.visibility_of_element_located(LoginModalLocators.NO_ACCOUNT_LINK))
        driver.find_element(*LoginModalLocators.NO_ACCOUNT_LINK).click()

        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT))

        email = data.EXISTING_USER_EMAIL
        password = data.EXISTING_USER_PASSWORD

        email_field = wait.until(EC.element_to_be_clickable(RegistrationModalLocators.EMAIL_INPUT))
        email_field.send_keys(email)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationModalLocators.PASSWORD_REPEAT_INPUT).send_keys(password)
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.ERROR_FIELD))
        email_error_message = wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_ERROR_MESSAGE))
        assert email_error_message.text == "Ошибка"
