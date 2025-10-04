from playwright.sync_api import sync_playwright


with sync_playwright() as playwright:
    # Launch the browser 
    browser = playwright.chromium.launch(headless=False, slow_mo=500)
    # Create a new browser context
    page = browser.new_page()
    # Navigate to the desired URL
    page.goto("https://playwright.dev/python")

    browser.close()