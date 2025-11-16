from selenium.webdriver.common.by import By

class MainPageLocators:

    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
    SCOOTER_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")

    ORDER_BUTTON_HEADER = (By.XPATH, "//button[text()='Заказать']")
    ORDER_BUTTON_FOOTER = (By.XPATH, "(//button[text()='Заказать'])[2]")

    ACCORDION_HEADING_0 = (By.ID, "accordion__heading-0")
    ACCORDION_HEADING_1 = (By.ID, "accordion__heading-1")
    ACCORDION_HEADING_2 = (By.ID, "accordion__heading-2")
    ACCORDION_HEADING_3 = (By.ID, "accordion__heading-3")
    ACCORDION_HEADING_4 = (By.ID, "accordion__heading-4")
    ACCORDION_HEADING_5 = (By.ID, "accordion__heading-5")
    ACCORDION_HEADING_6 = (By.ID, "accordion__heading-6")
    ACCORDION_HEADING_7 = (By.ID, "accordion__heading-7")

    ACCORDION_PANEL_0 = (By.ID, "accordion__panel-0")
    ACCORDION_PANEL_1 = (By.ID, "accordion__panel-1")
    ACCORDION_PANEL_2 = (By.ID, "accordion__panel-2")
    ACCORDION_PANEL_3 = (By.ID, "accordion__panel-3")
    ACCORDION_PANEL_4 = (By.ID, "accordion__panel-4")
    ACCORDION_PANEL_5 = (By.ID, "accordion__panel-5")
    ACCORDION_PANEL_6 = (By.ID, "accordion__panel-6")
    ACCORDION_PANEL_7 = (By.ID, "accordion__panel-7")

    ACCEPT_COOKIE = (By.ID, "rcc-confirm-button")

    DZEN_BUTTON = (By.XPATH, "//button[text()='Найти']")

