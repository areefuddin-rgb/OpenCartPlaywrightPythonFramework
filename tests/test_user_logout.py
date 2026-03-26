import time

from openpyxl.styles.builtins import title

from pages.home_page import HomePage
from pages.my_account_page import MyAccountPage
from pages.login_page import LoginPage
from pages.logout_page import LogoutPage
from playwright.sync_api import expect
from config import Config


def test_user_logout(page):
    home_page=HomePage(page)
    login_page=LoginPage(page)
    my_account=MyAccountPage(page)
    logut_page=LogoutPage(page)


    home_page.click_my_account()
    home_page.click_login()
    login_page.set_email(Config.email)
    login_page.set_password(Config.password)
    login_page.click_login()
    print(page.title)
    expect(my_account.get_my_account_page_heading()).to_be_visible(timeout=2000)

    time.sleep(3)
    my_account.click_logout()

    expect(logut_page.get_continue_button()).to_be_visible(timeout=2000)

    logut_page.click_continue()

    print(page.title)

    expect(page).to_have_title("Your Store")

