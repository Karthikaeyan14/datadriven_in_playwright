import pytest
from playwright.sync_api import Page,expect

login_in_details=[('laura.taylor1234@example.com','test123','valid'),
                  ('laura@gmail.com','test123','invalid'),
                  ('','','invalid')]


@pytest.mark.parametrize("email,password,validation",login_in_details)
def test_login_details(email,password,validation,page:Page):
    page.goto("https://demowebshop.tricentis.com/login")
    page.locator("#Email").fill(email)
    page.locator("#Password").fill(password)
    page.locator("input[value='Log in']").click()

    if validation=='valid':
      
        expect(page).to_have_url("https://demowebshop.tricentis.com/")

    else:
        error_message=page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=5000)
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")
