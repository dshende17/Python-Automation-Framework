from playwright.async_api import Page

from conftest import user_cred
from pageObjects.dashboard import Dashboardpg


class Loginpg:
    def __init__(self,page):
       self.page = page

   ##### def navigate(self):
        ####self.page.goto("https://rahulshettyacademy.com/loginpagePractise/").       removed as its being done from conftest url_name

    def login(self, username, pwd):
        #self.page.get_by_label("username").fill("a")
        self.page.get_by_label("username").fill(username)
        #self.page.get_by_label("password").fill("b")
        self.page.get_by_label("password").fill(pwd)
        self.page.locator("#terms").check()
        self.page.get_by_role("button", name="Sign In").click()
        self.page.get_by_role("link", name="terms and conditions").click()

        dashboardpg = Dashboardpg(self.page)
        return dashboardpg
