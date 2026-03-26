from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from playwright.sync_api import expect
from config import Config


def test_product_search(page):
    home_page=HomePage(page)
    search_page=SearchResultsPage(page)
    product_name=Config.product_name

    home_page.enter_product_name(product_name)
    home_page.click_search()

    expect(search_page.get_search_results_page_header()).to_be_visible(timeout=3000)
    #expect(search_page.is_product_exist(product_name)).to_be_visible(timeout=2000)
