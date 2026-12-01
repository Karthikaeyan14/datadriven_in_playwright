import openpyxl
import pytest
from playwright.sync_api import Page, expect

login_data=[]
workbook=openpyxl.load_workbook("./test_data/result.xlsx")
sheet=workbook.active

#iter_rows() method returns an iterator that yields rows from the worksheet. Each row is represented as a tuple of cell values.
#optional arguments min_row and values_only can be used to specify the starting row and to return only the cell values, respectively.
#values_only=True means that only the cell values will be returned, without the cell objects themselves.
for row in sheet.iter_rows(min_row=2,values_only=True):
    email,password,validity=row
    #convert into string because the excel file have excel data type
    login_data.append((str(email or ""), str(password or ""), str(validity or "")))
workbook.close()


@pytest.mark.parametrize("email,password,validity", login_data)
def test_login_details_with_excel(page: Page, email, password, validity):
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