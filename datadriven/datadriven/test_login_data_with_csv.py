from h11 import Data
import pytest
from playwright.sync_api import Page, expect
import csv
from pathlib import Path


CSV_FILE = Path(__file__).parent / "test_data" / "result.csv"
login_data=[]

#DictReader is key
with open(CSV_FILE, newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    
    for row in reader:
        print("ROW:", row)
        login_data.append((row["email"], row["password"], row["validity"]))


@pytest.mark.parametrize("email,password,validity", login_data)
def test_login_details_with_csv(page: Page, email, password, validity):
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