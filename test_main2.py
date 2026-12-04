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