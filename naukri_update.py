import shutil, os
from datetime import date
from playwright.sync_api import sync_playwright

EMAIL = os.environ["NAUKRI_EMAIL"]
PASSWORD = os.environ["NAUKRI_PASSWORD"]

new_path = f"shreyansh_agrawal_{date.today():%Y-%m-%d}.pdf"
shutil.copy("resume.pdf", new_path)

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"],
    )
    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        viewport={"width": 1366, "height": 768},
        locale="en-IN",
        timezone_id="Asia/Kolkata",
    )
    page = context.new_page()
    try:
        page.goto("https://www.naukri.com/nlogin/login", wait_until="domcontentloaded")
        page.wait_for_timeout(5000)
        print("TITLE:", page.title())
        print("URL:", page.url)
        page.screenshot(path="debug.png", full_page=True)

        page.get_by_placeholder("Enter your active Email ID / Username").fill(EMAIL)
        page.get_by_placeholder("Enter your password").fill(PASSWORD)
        page.click("button[type=submit]")
        page.wait_for_url("**/mnjuser/**", timeout=30000)

        page.goto("https://www.naukri.com/mnjuser/profile")
        page.wait_for_selector("input[type=file]", state="attached")
        page.set_input_files("input[type=file]", new_path)
        page.wait_for_timeout(5000)
        page.screenshot(path="debug_after.png")
    except Exception:
        page.screenshot(path="debug_error.png", full_page=True)
        print(page.content()[:3000])
        raise
    finally:
        browser.close()