import pytest
from playwright.sync_api import expect,Page
search_product=['laptop','Gift Card','smartphone','mointer']


@pytest.mark.parametrize("item",search_product)
def test_search_input(item,page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    page.locator("#small-searchterms").fill(item)
    page.locator("input[value='Search']").click()

    first_result=page.locator("h2 a").nth(0)
    expect(first_result).to_contain_text(item,ignore_case=True)