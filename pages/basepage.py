from playwright.sync_api import Page
from config.settings import settings

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(settings.default_timeout_ms)

    def goto(self):
        self.page.goto(settings.base_url)
        self.page.wait_for_load_state(state="networkidle")

    def safe_fill(self, locator, text):
        self.page.wait_for_selector(locator, state="visible")
        locator.fill(text)

    def safe_click(self, locator):
        self.page.wait_for_selector(locator, state="visible")
        locator.click()