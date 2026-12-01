from h11 import Data
import pytest
from playwright.sync_api import Page, expect
import csv
from pathlib import Path


login_data=[]
CSV_FILE = Path(__file__).parent / "test_data" / "result.csv"
#DictReader is key
reader=csv.DictReader(CSV_FILE)
for row in reader:
    login_data.append((row['email'],row['password'],row['validity']))


@pytest.mark.parametrize("email,password,validity",[
    (data["email"], data["password"], data["validity"]) for data in login_data
])

def test_login_details_with_csv(test_list_item,page:Page):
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