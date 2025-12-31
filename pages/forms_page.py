from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class FormsPage(BasePage):
    PRACTICE_FORM_MENU = (By.XPATH, "//span[text()='Practice Form']")

    SUBMITTED_NAME = (By.XPATH, "//td[text()='Student Name']/following-sibling::td")
    SUBMITTED_EMAIL = (By.XPATH, "//td[text()='Student Email']/following-sibling::td")
    SUBMITTED_MOBILE = (By.XPATH, "//td[text()='Mobile']/following-sibling::td")


    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")

    GENDER_MALE = (By.XPATH, "//label[text()='Male']")
    HOBBY_SPORTS = (By.XPATH, "//label[text()='Sports']")

    PHONE = (By.ID, "userNumber")

    SUBMIT_BUTTON = (By.ID, "submit")
    MODAL_TITLE = (By.ID, "example-modal-sizes-title-lg")

    def open_practice_form(self):
        self.click(self.PRACTICE_FORM_MENU)

    def fill_first_name(self, name):
        self.find(self.FIRST_NAME).send_keys(name)

    def fill_last_name(self, last_name):
        self.find(self.LAST_NAME).send_keys(last_name)

    def fill_email(self, email):
        self.find(self.EMAIL).send_keys(email)

    def select_gender(self):
        self.click(self.GENDER_MALE)

    def select_hobby(self):
        self.click(self.HOBBY_SPORTS)

    def fill_phone(self, phone):
        self.find(self.PHONE).send_keys(phone)

    def submit_form(self):
        self.click(self.SUBMIT_BUTTON)

    def is_modal_opened(self):
        return self.find(self.MODAL_TITLE).is_displayed()

    def get_submitted_name(self):
        return self.get_text(self.SUBMITTED_NAME)

    def get_submitted_email(self):
        return self.get_text(self.SUBMITTED_EMAIL)

    def get_submitted_mobile(self):
        return self.get_text(self.SUBMITTED_MOBILE)