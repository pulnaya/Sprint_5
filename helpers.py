from random import randint, choice
import time
from locators import ProfilePageLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

def create_email():
    return f'pulnaya{int(time.time())}@yandex.ru'

def create_password(length=8):
    return ''.join(chr(randint(32, 126)) for _ in range(length))

def create_title():
    words = ["Продам", "Отдам", "Отличный", "Новый", "Б/у"]
    items = ["ноутбук", "телефон", "стол", "стул", "диван", "велосипед"]
    
    return f"{choice(words)} {choice(items)} {randint(1, 1000)}"

def create_description():
    descriptions = [
        "Отличное состояние, все работает",
        "Новый, в упаковке",
        "Срочная продажа, торг уместен",
        "Б/у, но в идеальном состоянии",
        "Продаю по причине переезда"
    ]
    return choice(descriptions)

def create_price():
    return str(randint(100, 10000))

def select_random_dropdown_option(driver, wait, dropdown_button_locator, options_locator):

    dropdown_button = wait.until(EC.element_to_be_clickable(dropdown_button_locator))
    dropdown_button.click()
    
    options = wait.until(EC.visibility_of_any_elements_located(options_locator))
    

    random_option = choice(options)
    option_text = random_option.text
    random_option.click()
    
    return option_text


def scroll_to_last_ad_page(driver, wait):
    while True:
        try:
            page_info = driver.find_element(*ProfilePageLocators.CURRENT_PAGE_TEXT).text
            current_page, total_pages = map(int, page_info.split(' из '))
            
            if current_page >= total_pages:
                break
                
            next_buttons = driver.find_elements(*ProfilePageLocators.NEXT_PAGE_BUTTON)
            if not next_buttons:
                break
                
            next_button = next_buttons[0]
            next_button.click()
            
            wait.until(lambda driver: driver.find_element( *ProfilePageLocators.CURRENT_PAGE_TEXT).text != page_info)
            wait.until(EC.visibility_of_element_located(ProfilePageLocators.AD_CARDS))
            
        except Exception as e:
            print(f"Завершение прокрутки: {e}")
            break


def get_last_ad_info(driver, wait):
    try:
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.AD_CARDS))
        all_ads = driver.find_elements(*ProfilePageLocators.AD_CARDS)
        
        if not all_ads:
            return None
            
        last_ad = all_ads[-1]
        
        title = last_ad.find_element(*ProfilePageLocators.AD_TITLE).text
        price = last_ad.find_element(*ProfilePageLocators.AD_PRICE).text
        city = last_ad.find_element(*ProfilePageLocators.AD_CITY).text
        
        return {
            'title': title,
            'price': normalize_price(price),
            'city': city
        }
    except StaleElementReferenceException:
        print("Элемент устарел при получении информации, повторяем...")
        return get_last_ad_info(driver, wait) 

def normalize_price(price_text):
    return ''.join(c for c in price_text if c.isdigit())

