

import pytest


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store" , default="chrome")
    parser.addoption("--url_name", action="store", default="https://rahulshettyacademy.com/loginpagePractise/")


@pytest.fixture(scope='session')
def user_cred(request):
    return request.param



@pytest.fixture
def browserInstance(playwright, request):
    browser_name= request.config.getoption("browser_name")
    url_name = request.config.getoption("url_name")
    if browser_name == "chrome":
       browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)

    context = browser.new_context()

    # Start tracing
    context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )

    page = context.new_page()
    page.goto(url_name)
    yield page
    # Save trace after test execution
    context.tracing.stop(path="testresultsss/trace.zip")

    context.close()
