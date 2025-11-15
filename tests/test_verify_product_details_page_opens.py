from pages.homepage import HomePage
from pages.product_details import ProductDetails

def test_verify_product_details_page_opens(page, test_data):
    homePage = HomePage(page)
    homePage.navigate_to_nopecomerce()
    name = homePage.select_product(test_data["Product1"])
    productDetails = ProductDetails(page, name)
    expectedProductName = productDetails.product_title()
    assert name == expectedProductName, f"Looking for the {name}, but found {expectedProductName}"