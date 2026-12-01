from playwright.sync_api import Page, expect
import json
import pytest
from pathlib import Path

file_path_1=Path(__file__).parent /"test_data/login_details_odoo.json"

with open(file_path_1) as f:
    test_data_1=json.load(f)
    
@pytest.mark.parametrize("test_item_data_1",test_data_1)
def test_login_data_with_odoo(page: Page,test_item_data_1):
    email=test_item_data_1["username"]
    password=test_item_data_1["password"]
    validity=test_item_data_1["validity"]
    
    
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    
    #page.locator(".o_nav_link_btn.nav-link.border.px-3").click()
    page.locator("#userEmail").fill(email)
    page.locator("#userPassword").fill(password)
    page.locator("#login").click()
    
    if validity=="valid":
        expect(page).to_have_url("https://rahulshettyacademy.com/client/#/dashboard/dash")
    else:
        expect(page.locator("div[aria-label='Incorrect email or password.']")).to_be_visible()
