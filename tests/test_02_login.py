import time
from utils.login_page import LoginPage
from conftest import load_credentials


def test_login_flow(driver):
    """
    Test login flow using credentials saved by signup test.

    Steps:
    1. Open login page
    2. Fill email and password
    3. Click Log In
    4. Verify redirected to admin/profile
    5. Visit dashboard and verify elements
    """

    # Load credentials saved by signup test
    credentials = load_credentials()

    if not credentials:
        import pytest
        pytest.skip("No credentials found — run signup test first!")

    email    = credentials["email"]
    password = credentials["password"]

    print(f"\n Loaded credentials: {email}")

    page = LoginPage(driver)

    # Step 1  Open login page
    page.open_login_page()

    # Step 2 Fill credentials
    page.fill_login_form(email, password)

    # Step 3 Click Log In
    page.click_login_button()

    # Step 4  Verify login success
    login_ok = page.is_login_successful()
    assert login_ok, "Login failed — check reports/login_result.png"
    print(" Login successful!")

    # Step 5  Visit  dashboard
    time.sleep(5)
    dashboard_ok = page.verify_dashboard()
    assert dashboard_ok
    print(" Dashboard open successfully! ")
    print(f" Final URL: {driver.current_url}")