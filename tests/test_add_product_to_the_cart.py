from pages.homepage import HomePage

def test_add_product_to_the_cart(page):
    homePage = HomePage(page)
    homePage.navigate_to_nopecomerce()
    homePage.add_product_to_cart("Build your own computer")
    page.wait_for_timeout(15000)