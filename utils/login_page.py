import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://authorized-partner.vercel.app"


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_login_page(self):
        self.driver.get(f"{BASE_URL}/login")
        time.sleep(2)
        self.driver.save_screenshot("reports/login_page.png")
        print("\n Login page opened")

    def fill_login_form(self, email, password):
        # Fill email
        self._fill("input[name='email']", email)
        print(f" Email filled: {email}")

        # Fill password
        self._fill("input[name='password']", password)
        print(" Password filled")

        time.sleep(1)

    def click_login_button(self):
        login_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Log In']")
            )
        )
        login_btn.click()
        print("✔ Log In button clicked")
        time.sleep(3)
        self.driver.save_screenshot("reports/login_result.png")

    def is_login_successful(self):
        time.sleep(3)
        current_url = self.driver.current_url
        print(f"  Login final URL: {current_url}")

        # After login it redirects to /admin/profile
        if "/admin" in current_url or "/profile" in current_url:
            print(" Login successful — redirected to admin!")
            return True

        # If redirected away from login page
        if "/login" not in current_url:
            print("Login successful — redirected away from login!")
            return True

        return False

    def verify_dashboard(self):
        """Visit dashboard """
        print("\nVisiting dashboard...")

        # Go to dashboard
        self.driver.get(f"{BASE_URL}/admin/dashboard")
        time.sleep(3)
        self.wait.until(
            EC.url_contains("/admin/dashboard")
        )
        
        self.driver.save_screenshot("reports/dashboard.png")
        print(f"  Dashboard URL: {self.driver.current_url}")
        return True

        

    def _fill(self, css_selector, value):
        try:
            el = self.wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, css_selector)
                )
            )
            el.clear()
            el.send_keys(value)
        except Exception:
            print(f"Field not found: {css_selector} — skipping")