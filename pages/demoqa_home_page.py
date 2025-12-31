from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DemoQAPage(BasePage):
    URL = "https://demoqa.com"

    ELEMENTS_CARD = (By.XPATH, "//h5[text()='Elements']")
    FORMS_CARD = (By.XPATH, "//h5[text()='Forms']")
    ALERTS_CARD = (By.XPATH, "//h5[text()='Alerts, Frame & Windows']")

    def open_home_page(self):
        self.open(self.URL)

    def is_elements_card_visible(self):
        return self.find(self.ELEMENTS_CARD).is_displayed()

    def is_forms_card_visible(self):
        return self.find(self.FORMS_CARD).is_displayed()

    def is_alerts_card_visible(self):
        return self.find(self.ALERTS_CARD).is_displayed()

    def go_to_forms(self):
        self.click(self.FORMS_CARD)