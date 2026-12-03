from playwright.async_api import Page
from playwright.sync_api import expect


class Selectcountrypg:
    def __init__(self, page):
        self.page = page
        self.country = page.locator("#country")


    def get_country(self):
        country = self.page.locator("#country")
        country.click()
        country.clear()
        country.press_sequentially("india", delay=200)
        self.page.wait_for_timeout(2000)
        print("Suggestions HTML:")
        print(self.page.locator(".suggestions").evaluate(
            "(el) => el.outerHTML"
        ))
        self.page.locator(".suggestions a").click(timeout=5000)
        self.page.get_by_role("button", name="Purchase").click()
        self.page.get_by_text("Success! Thank you! Your order will be delivered in next few weeks :-).").is_visible()