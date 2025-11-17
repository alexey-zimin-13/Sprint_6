from selenium.webdriver.common.by import By

class OrderPageLocators:

    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_SELECTOR = (By.XPATH, "//input[@placeholder='* Станция метро']") 
    METRO_OPTION = (By.XPATH, "//div[contains(@class, 'Order_Text__2broi') and text()='{metro}']/parent::button/parent::li")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']") 
    DATE_OPTION = (By.XPATH,  "//div[text()='{date}']")

    PERIOD_SELECTOR = (By.CLASS_NAME, "Dropdown-arrow") 
    PERIOD_ONE = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='сутки']")
    PERIOD_TWO = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='двое суток']")
    COLOR_INPUT_BLACK = (By.XPATH, "//input[@id='black']") 
    COLOR_INPUT_GREY = (By.XPATH, "//input[@id='grey']") 
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")  

    SUBMIT_BUTTON = (By.XPATH, "(//button[text()='Заказать'])[2]") 
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']") 

    SUCCESS_TITLE = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and starts-with(text(), 'Заказ оформлен')]")
    VIEW_BUTTON = (By.XPATH, "//button[text()='Посмотреть статус']") 

