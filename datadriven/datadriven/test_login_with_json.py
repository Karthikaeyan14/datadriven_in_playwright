import pytest
from playwright.sync_api import Page, expect
import json
from pathlib import Path

file_path = Path(__file__).parent / "test_data" / "login_Details.json"
with open(file_path, "r", encoding="utf-8") as f:
    test_list = json.load(f)


@pytest.mark.parametrize("test_list_item",test_list)

def test_login_details_with_json(test_list_item,page:Page):
    email=test_list_item["email"]
    password=test_list_item["password"]
    validity=test_list_item["validity"]
    page.goto("https://demowebshop.tricentis.com/login")
    page.locator("#Email").fill(email)
    page.locator("#Password").fill(password)
    page.locator("input[value='Log in']").click()


    if validity=='valid':
      
        expect(page).to_have_url("https://demowebshop.tricentis.com/")

    else:
        error_message=page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=5000)
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")
    
file_path_2=Path(__file__).parent /"test_data"/"login_details_odoo.json"      
with open(file_path_2, "r", encoding="utf-8") as f:
    test_list_2=json.load(f)

def test_login_with_odoo(page:Page):
    email=test_list_2["email"]
    password=test_list_2["password"]
    validity=test_list_2["validity"]
    page.goto("https://134499829-19-0-all.runbot109.odoo.com/odoo/login")
    page.locator("a[class='o_nav_link_btn nav-link border px-3']")  