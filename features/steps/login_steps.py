from behave import given, when, then
from utilities.browser_manager import BrowserManager
from pages.login_page import LoginPage

browser_manager = BrowserManager()

@given("I open the login page")
def step_impl(context):
    context.driver = browser_manager.start_browser()
    context.login_page = LoginPage(context.driver)
    context.login_page.open()

@when("I enter valid username and password")
def step_impl(context):
    context.login_page.login("student", "Password123")

@when("I click login")
def step_impl(context):
    # Already clicked in login()
    pass

@then("I should see the success message")
def step_impl(context):
    msg = context.login_page.success_message()
    assert "logged" in msg.lower()
    browser_manager.quit_browser()
