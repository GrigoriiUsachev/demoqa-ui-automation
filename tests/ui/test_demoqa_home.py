from pages.demoqa_home_page import DemoQAPage


def test_demoqa_home_page(driver):
    page = DemoQAPage(driver)
    page.open_home_page()

    assert page.is_elements_card_visible()
    assert page.is_forms_card_visible()
    assert page.is_alerts_card_visible()
