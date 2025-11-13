from pages.homepage import HomePage
from playwright.sync_api import expect

def test_Verify_search_product_from_homepage(page, test_data):
    homePage = HomePage(page)
    homePage.navigate_to_nopecomerce()
    expect(homePage.all_products()).to_have_count(4)
    assert homePage.all_products().count() == 4
    productResult = homePage.searchProduct(test_data["Product1"])
    assert productResult.inner_text() == test_data["Product1"]
    page.wait_for_timeout(3000)