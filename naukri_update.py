import shutil, os
from datetime import date
from playwright.sync_api import sync_playwright

EMAIL = os.environ["NAUKRI_EMAIL"]
PASSWORD = os.environ["NAUKRI_PASSWORD"]

new_path = f"shreyansh_agrawal_{date.today():%Y-%m-%d}.pdf"
shutil.copy("resume.pdf", new_path)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://www.naukri.com/nlogin/login")
    page.fill("#usernameField", EMAIL)
    page.fill("#passwordField", PASSWORD)
    page.click("button[type=submit]")
    page.wait_for_url("**/mnjuser/**", timeout=30000)

    page.goto("https://www.naukri.com/mnjuser/profile")
    page.wait_for_selector("input[type=file]", state="attached")
    page.set_input_files("input[type=file]", new_path)
    page.wait_for_timeout(5000)
    browser.close()