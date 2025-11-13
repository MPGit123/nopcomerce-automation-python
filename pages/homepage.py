from pages.basepage import BasePage
from playwright.sync_api import Page
from config.settings import settings

class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.searchBox = self.page.get_by_label("Search store")
        self.searchButton = self.page.get_by_role("button", name="Search")
        self.productItems = self.page.locator(".product-item")

    def navigate_to_nopecomerce(self):
        self.goto()

    def all_products(self):
        return self.productItems
    
    def searchProduct(self, productName: str):
        self.searchBox.fill(productName)
        words = productName.split()
        seperatedWords = "+".join(words)
        self.page.goto(settings.base_url + f"search?q={seperatedWords}")
        self.page.wait_for_load_state(state="networkidle")
        productTitle = self.productItems.locator(".product-title", has_text=productName)
        return productTitle