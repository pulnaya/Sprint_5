from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginModalLocators, CreateAdModalLocators, CreateAdPageLocators, ProfilePageLocators
import data
import helpers


class TestCreateAdvertisement:
    def test_create_ad_for_unauthorized_user(self, driver, wait):
        driver.get(data.URL)
        driver.find_element(*MainPageLocators.CREATE_AD_BUTTON).click()
        
        wait.until(EC.visibility_of_element_located(CreateAdModalLocators.MODAL))
        modal_title = driver.find_element(*CreateAdModalLocators.MODAL_TITLE)        
        assert modal_title.text == "Чтобы разместить объявление, авторизуйтесь"
                                                    
    def test_create_ad_for_authorized_user(self, driver, wait):
        driver.get(data.URL)
        driver.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()
        wait.until(EC.visibility_of_element_located(LoginModalLocators.EMAIL_INPUT))

        driver.find_element(*LoginModalLocators.EMAIL_INPUT).send_keys(data.EXISTING_USER_EMAIL)
        driver.find_element(*LoginModalLocators.PASSWORD_INPUT).send_keys(data.EXISTING_USER_PASSWORD)
        driver.find_element(*LoginModalLocators.LOGIN_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        
        create_ad_button = wait.until(EC.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON))
        create_ad_button.click()

        title = helpers.create_title()
        description = helpers.create_description()
        price = helpers.create_price()

        wait.until(EC.visibility_of_element_located(CreateAdPageLocators.TITLE_INPUT)).send_keys(title)
        driver.find_element(*CreateAdPageLocators.DESCRIPTION_INPUT).send_keys(description)
        driver.find_element(*CreateAdPageLocators.PRICE_INPUT).send_keys(str(price))

        selected_category = helpers.select_random_dropdown_option(driver, wait, CreateAdPageLocators.CATEGORY_DROPDOWN_BUTTON, CreateAdPageLocators.DROPDOWN_OPTIONS)
        selected_city = helpers.select_random_dropdown_option(driver, wait, CreateAdPageLocators.CITY_DROPDOWN_BUTTON, CreateAdPageLocators.DROPDOWN_OPTIONS)
        
        driver.find_element(*CreateAdPageLocators.CONDITION_USED).click()

        driver.find_element(*CreateAdPageLocators.SUBMIT_BUTTON).click()
        wait.until(EC.url_changes(driver.current_url))
    
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR)).click()

        wait.until(EC.visibility_of_element_located(ProfilePageLocators.AD_CARDS))
        helpers.scroll_to_last_ad_page(driver, wait)
        
        ad_info = helpers.get_last_ad_info(driver, wait)
        title_in_ad = ad_info['title']
        price_in_ad = ad_info['price']
        city_in_ad = ad_info['city']
        
        assert title_in_ad == title, f"Заголовок не совпадает. Ожидалось: '{title}', найдено: '{title_in_ad}'"
        assert price_in_ad == str(price), f"Цена не совпадает. Ожидалось: '{price}', найдено: '{price_in_ad}'"
        assert city_in_ad == selected_city,  f"Город не совпадает. Ожидалось: '{selected_city}', найдено: '{city_in_ad}'"
        