import time


from playwright.sync_api import sync_playwright, expect

with (sync_playwright() as p):
    browser = p.chromium.launch(headless=False)
    Context =browser.new_context()
    page = Context.new_page()
    page.goto("http://localhost/opencart/upload/index.php?route=account/account")
    page.locator("span:has-text('My Account')").click()
    page.locator("li[class='dropdown open'] li:nth-child(2) a:nth-child(1)").click()
    page.locator("#input-email").fill("areef13sykes@gmail.com")
    page.locator("#input-password").fill("admin")
    page.locator("input.btn.btn-primary").click()

    print("login Successfull")
    expect(page.locator("h2:nth-child(1)")).to_contain_text("My Account")
    print("Its as per expectation")

    page.locator("input[placeholder='Search']").fill("phone")
    page.locator(".fa.fa-search").click()
    #page.screenshot(path="screenshot\phone.png", full_page=True)



    page.locator("span:has-text('My Account')").click()
    page.locator("li[class='dropdown open'] li:nth-child(5) a:nth-child(1)").click()

    print(page.title())
    actual=page.title()
    expected="Account Logout"
    assert actual == expected
    print("Pass")
    page.wait_for_timeout(2000)
    browser.close()

