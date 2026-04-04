from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGIN_REGISTRATION_BUTTON = (By.XPATH, "//*[text()='Вход и регистрация']")
    CREATE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    USER_AVATAR = (By.XPATH, "//button[@class='circleSmall']")
    USER_PROFILE_NAME = (By.CLASS_NAME, "profileText")
    LOGOUT_BUTTON = (By.XPATH, "//*[text()='Выйти']")

class LoginModalLocators:
    MODAL = (By.XPATH, "//form[@class='popUp_shell__LuyqR']") 
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    NO_ACCOUNT_LINK = (By.XPATH, "//*[text()='Нет аккаунта']")

class RegistrationModalLocators:
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    PASSWORD_REPEAT_INPUT = (By.NAME, "submitPassword") 
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//*[text()='Создать аккаунт']")
    ERROR_FIELD = (By.XPATH, "//div[contains(@class, 'input_inputError__')]//input")
    EMAIL_ERROR_MESSAGE = (By.XPATH, "//div[.//input[@name='email']]/following-sibling::span[text()='Ошибка']")

class CreateAdModalLocators:
    MODAL = (By.XPATH, "//form[@class='popUp_shell__LuyqR']")
    MODAL_TITLE = (By.XPATH, ".//h1[contains(text(), 'авторизуйтесь')]") 
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    NO_ACCOUNT_LINK = (By.XPATH, "//*[text()='Нет аккаунта']")

class CreateAdPageLocators:
    TITLE_INPUT = (By.XPATH, "//input[@placeholder='Название']")
    DESCRIPTION_INPUT = (By.XPATH, "//textarea[@placeholder='Описание товара']")
    PRICE_INPUT = (By.XPATH, "//input[@placeholder='Стоимость']")
    CATEGORY_DROPDOWN_BUTTON = (By.XPATH, "//div[./input[@name='category']]//button")
    CITY_DROPDOWN_BUTTON = (By.XPATH, "//div[./input[@name='city']]//button")
    CATEGORY_OPTIONS = (By.XPATH, "//div[contains(@class, 'dropDownMenu_dropMenu__')][1]//button[.//span]")
    CITY_OPTIONS = (By.XPATH, "//div[contains(@class, 'dropDownMenu_dropMenu__')][2]//button[.//span]")
    DROPDOWN_OPTIONS = (By.XPATH, "//div[contains(@class, 'dropDownMenu_dropMenu__')]//button[contains(@class, 'dropDownMenu_btn__')]")
    CONDITION_USED = (By.XPATH, "//div[./label[text()='Б/У']]/div[@class='radioUnput_inputRegular__FbVbr']")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' and contains(text(), 'Опубликовать')]")

class ProfilePageLocators:
    AD_CARDS = (By.CSS_SELECTOR, "div.card")
    AD_TITLE = (By.CSS_SELECTOR, "h2") 
    AD_PRICE = (By.CSS_SELECTOR, "div.price h2")
    AD_CITY = (By.CSS_SELECTOR, "h3")
    NEXT_PAGE_BUTTON = (By.CSS_SELECTOR, "button.arrowButton--right:not([disabled])")
    CURRENT_PAGE_TEXT = (By.XPATH, "//div[@class='pagination_shell__c6Llq']/p[@class='spanGlobal']")
  