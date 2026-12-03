from playwright.sync_api import Page

from pageObjects.selectcountry import Selectcountrypg


class Checkoutpg:
    def __init__(self, page):
        self.page = page


    def checkout(self):
        self.page.get_by_role("button", name="Checkout").click()

        selectcountrypg = Selectcountrypg(self.page)
        return selectcountrypg
