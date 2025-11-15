from pages.basepage import BasePage
from playwright.sync_api import Page

class ProductDetails(BasePage):
    def __init__(self, page: Page, productName):
        super().__init__(page)
        self.productTitle = page.get_by_text(productName, exact=True)   

    def product_title(self):
        return self.productTitle.inner_text().strip()