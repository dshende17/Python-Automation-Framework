from playwright.sync_api import Page

from pageObjects.checkout import Checkoutpg


class Dashboardpg:
    def __init__(self,page):
       self.page = page


    def addtocart(self):
        iphoneProduct = self.page.locator("app-card").filter(has_text="iphone X")
        iphoneProduct.get_by_role("button").click()
        self.page.locator("a.nav-link.btn.btn-primary").click()

        checkoutpg = Checkoutpg(self.page)
        return checkoutpg
