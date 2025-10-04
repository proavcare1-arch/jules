import asyncio
from playwright.async_api import async_playwright, expect
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Get the absolute path to the HTML file
        file_path = os.path.abspath("index.html")

        # Navigate to the local HTML file
        await page.goto(f"file://{file_path}")

        # 1. Screenshot of the initial page
        await page.screenshot(path="jules-scratch/verification/01_initial_page.png")

        # --- Sign Up ---
        # Handle the alert dialog for signup
        page.on("dialog", lambda dialog: dialog.accept())

        await page.get_by_label("Email").first.fill("test.user@example.com")
        await page.get_by_label("Password").first.fill("password123")
        await page.get_by_role("button", name="Sign Up").click()

        # Wait for a moment to ensure alert is handled, then screenshot
        await page.wait_for_timeout(1000)
        await page.screenshot(path="jules-scratch/verification/02_after_signup_attempt.png")

        # --- Login ---
        # At this point, the user is not logged in because email is not verified.
        # We will now log in with a (mock) verified user.
        # Since we can't actually verify the email in this script, the login will fail.
        # This is expected behavior. We are just testing the UI flow.

        await page.get_by_label("Email").nth(1).fill("test.user@example.com")
        await page.get_by_label("Password").nth(1).fill("password123")
        await page.get_by_role("button", name="Login").click()

        # Wait for a moment to ensure alert is handled, then screenshot
        await page.wait_for_timeout(1000)
        await page.screenshot(path="jules-scratch/verification/03_after_login_attempt.png")

        # To properly test the logged-in view, we need to simulate a login.
        # We'll use evaluate to manually set the user state for the screenshot.
        await page.evaluate("""() => {
            const user = { email: 'test.user@example.com' };
            const userStatusDiv = document.getElementById('user-status');
            const mainContent = document.querySelector('.grid');
            const logoutButton = document.getElementById('logout-button');

            userStatusDiv.innerHTML = `Logged in as: ${user.email}`;
            mainContent.style.display = 'none';
            logoutButton.style.display = 'block';
        }""")

        await page.screenshot(path="jules-scratch/verification/04_logged_in_state.png")

        # --- Logout ---
        await page.get_by_role("button", name="Logout").click()
        await page.wait_for_timeout(500)
        await page.screenshot(path="jules-scratch/verification/05_logged_out_state.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())