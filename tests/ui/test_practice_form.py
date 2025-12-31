from pages.demoqa_home_page import DemoQAPage
from pages.forms_page import FormsPage


def test_fill_practice_form(driver):
    home = DemoQAPage(driver)
    home.open_home_page()
    home.go_to_forms()

    form = FormsPage(driver)
    form.open_practice_form()

    form.fill_first_name("Gregory")
    form.fill_last_name("QA")
    form.fill_email("test@test.com")
    form.fill_phone("1234567890")

    form.select_gender()
    form.select_hobby()
    form.submit_form()

    assert form.get_submitted_name() == "Gregory QA"
    assert form.get_submitted_email() == "test@test.com"
    assert form.get_submitted_mobile() == "1234567890"