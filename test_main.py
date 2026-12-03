import json
import os
import time

import pytest
from playwright.sync_api import Playwright

from pageObjects.login import Loginpg

file_path = os.path.join(os.path.dirname(__file__), "data" , "cred.json")
with open(file_path) as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_cred']

##annotaion
@pytest.mark.parametrize("user_cred", user_credentials_list)

# def test_main(playwright : Playwright):
#     browser = playwright.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()
#
#     #goto
#     page.goto("https://rahulshettyacademy.com/loginpagePractise/")
#
#     #Login
#     page.get_by_label("username").fill("a")
#     page.get_by_label("password").fill("b")
#     page.locator("#terms").check()
#     page.get_by_role("button", name="Sign In").click()
#     page.get_by_role("link", name="terms and conditions").click()
#
#     #add to cart
#     iphoneProduct = page.locator("app-card").filter(has_text="iphone X")
#     iphoneProduct.get_by_role("button").click()
#     page.locator("a.nav-link.btn.btn-primary").click()      #Checkout button on top of dashboard page
#
#     ##checkout
#     page.get_by_role("button", name="Checkout").click()
#     print("CHECKEDDDOUTTTT")
#
#     #select country
#     country = page.locator("#country")
#     country.click()
#     country.clear()
#     country.press_sequentially("india", delay=200)
#     page.wait_for_timeout(2000)
#     print("Suggestions HTML:")
#     print(page.locator(".suggestions").evaluate(
#         "(el) => el.outerHTML"
#     ))
#     page.locator(".suggestions a").click(timeout=5000)
#     page.get_by_role("button", name="Purchase").click()
#     page.get_by_text("Success! Thank you! Your order will be delivered in next few weeks :-).").is_visible()
#     time.sleep(5)



def test_main2(playwright : Playwright, browserInstance, user_cred):     #for this to run you need to comment the above method test_main

    username = user_cred["email"]
    pwd = user_cred["password"]

    # browser = playwright.chromium.launch(headless=False)
    # context = browser.new_context()                                  commented as its triggered from conftest
    # page = context.new_page()

    #goto

    #Login
    #loginpg = Loginpg(page)
    loginpg = Loginpg(browserInstance)        #used when using browser from terminal   using conftest
   ######## loginpg.navigate()                 removed as its being done from conftest url_name
    dashboardpg = loginpg.login(username , pwd)

    #add to cart
    checkoutpg = dashboardpg.addtocart()
    print("checkoutpg=")

    #select country
    selectcountrypg = checkoutpg.checkout()
    print("selectcountrypg=")
    selectcountrypg.get_country()

    time.sleep(5)