import time

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.checkout_page import CheckoutPage

from playwright.sync_api import expect
from config import Config

def test_add_to_cart(page):
    home_page=HomePage(page)
    search_results=SearchResultsPage(page)
    check_out=CheckoutPage(page)
    product_name=Config.product_name


    home_page.enter_product_name(product_name)
    home_page.click_search()

    product_page = search_results.select_product(product_name)
    time.sleep(5)