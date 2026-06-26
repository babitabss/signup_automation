import time
import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://authorized-partner.vercel.app"


class SignupPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_register_page(self):
        self.driver.get(f"{BASE_URL}/register")
        time.sleep(2)

    def accept_terms_and_continue(self):
        checkbox = self.wait.until(
            EC.element_to_be_clickable((By.ID, "remember"))
        )
        checkbox.click()
        time.sleep(1)

        continue_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Continue']"))
        )
        continue_btn.click()
        time.sleep(2)

    def fill_agency_details(self, data):
        time.sleep(2)

        self._fill("input[name='firstName']",       data["first_name"])
        self._fill("input[name='lastName']",        data["last_name"])
        self._fill("input[name='email']",           data["email"])
        self._fill("input[name='phoneNumber']",     data["phone"])
        self._fill("input[name='password']",        data["password"])
        self._fill("input[name='confirmPassword']", data["confirm_password"])

        time.sleep(1)

        next_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Next']"))
        )
        next_btn.click()
        time.sleep(3)

    def get_verification_code_from_mailinator(self, email):
        inbox = email.split("@")[0]
        print(f"\nChecking Mailinator for inbox: {inbox}")

        # Remember original tab
        original_tab = self.driver.current_window_handle

        # Open Mailinator in new tab
        self.driver.execute_script("window.open('');")
        time.sleep(1)

        all_tabs = self.driver.window_handles
        self.driver.switch_to.window(all_tabs[-1])

        self.driver.get(f"https://www.mailinator.com/v4/public/inboxes.jsp?to={inbox}")
        time.sleep(5)

        self.driver.save_screenshot("reports/mailinator_inbox.png")

        code = None

        try:
            email_row = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//td[contains(@onclick,'showTheMessage')]")
                )
            )
            email_row.click()
            time.sleep(3)

            self.driver.save_screenshot("reports/mailinator_email_opened.png")

            body_text = ""
            iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
            print(f"Found {len(iframes)} iframes")

            for iframe in iframes:
                try:
                    self.driver.switch_to.frame(iframe)
                    iframe_text = self.driver.find_element(By.TAG_NAME, "body").text
                    print(f"Iframe text: {iframe_text[:300]}")
                    body_text += iframe_text
                    self.driver.switch_to.default_content()
                except Exception:
                    self.driver.switch_to.default_content()

            if not body_text.strip():
                body_text = self.driver.find_element(By.TAG_NAME, "body").text

            print(f"\nFull text: {body_text[:500]}")

            codes = re.findall(r'\b\d{6}\b', body_text)
            print(f"Codes found: {codes}")

            if codes:
                code = codes[0]
                print(f"Using code: {code}")

        except Exception as e:
            print(f"Error: {e}")

        # Close Mailinator tab and return to original
        self.driver.close()
        self.driver.switch_to.window(original_tab)
        time.sleep(2)

        return code

    def enter_verification_code(self, code):
        time.sleep(2)

        otp_input = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[data-input-otp='true']")
            )
        )
        otp_input.click()
        otp_input.send_keys(code)
        time.sleep(1)

        verify_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Verify Code']")
            )
        )
        verify_btn.click()
        time.sleep(5)

    def fill_step2_agency_details(self, data):
        time.sleep(2)
        print("\nFilling Step 2 — Agency Details...")

        self._fill("input[name='agency_name']",    data["agency_name"])
        self._fill("input[name='role_in_agency']", data["role_in_agency"])
        self._fill("input[name='agency_email']",   data["agency_email"])
        self._fill("input[placeholder='Enter Your Agency Website']",
                   data["agency_website"])
        self._fill("input[name='agency_address']", data["agency_address"])

        # Click Region of Operation dropdown
        region_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[@role='combobox']")
            )
        )
        region_btn.click()
        time.sleep(1)

        # Select Nepal
        nepal_option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(),'Nepal')]")
            )
        )
        nepal_option.click()
        time.sleep(1)

        next_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Next']")
            )
        )
        next_btn.click()
        time.sleep(5)

    def fill_step3_professional_experience(self, data):
        time.sleep(2)
        print("\nFilling Step 3 — Professional Experience...")

        # Click Years of Experience dropdown
        # Use aria-controls to find the exact dropdown
        experience_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[@role='combobox' and @data-placeholder='']")
            )
        )
        experience_btn.click()
        time.sleep(1)

        # Select 1 year option
        experience_option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@role='option'][contains(.,'1 year')]")
            )
        )
        experience_option.click()
        time.sleep(1)

        # Fill number of students
        self._fill(
            "input[name='number_of_students_recruited_annually']",
            data["number_of_students"]
        )

        # Fill focus area
        self._fill("input[name='focus_area']", data["focus_area"])

        # Fill success metrics
        self._fill("input[name='success_metrics']", data["success_metrics"])

        # Tick all Services Provided checkboxes
        services = [
            "Career Counseling",
            "Admission Applications",
            "Visa Processing",
            "Test Prepration"
        ]
        for service in services:
            try:
                label = self.wait.until(
                    EC.element_to_be_clickable(
                        (By.XPATH, f"//*[contains(text(),'{service}')]")
                    )
                )
                label.click()
                time.sleep(0.5)
                print(f"  Checked: {service}")
            except Exception as e:
                print(f"  Could not check: {service} — {e}")

        time.sleep(1)

        # Click Next
        next_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Next']")
            )
        )
        next_btn.click()
        time.sleep(3)

    def fill_step4_verification_preferences(self, data):
        time.sleep(2)
        print("\nFilling Step 4 — Verification and Preferences...")

        # Fill Business Registration Number
        self._fill(
            "input[name='business_registration_number']",
            data["business_registration_number"]
        )

        # Click Preferred Countries dropdown
        countries_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(.,'Select Your Preferred Countries')]")
            )
        )
        countries_btn.click()
        time.sleep(1)

        # Select Nepal from countries
        nepal_option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//*[contains(text(),'Nepal')]")
            )
        )
        nepal_option.click()
        time.sleep(1)

        # Close dropdown by pressing Escape
        from selenium.webdriver.common.keys import Keys
        self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        time.sleep(1)

        # Tick Preferred Institution Types checkboxes
        institution_types = ["Universities", "Colleges"]
        for institution in institution_types:
            try:
                label = self.wait.until(
                    EC.element_to_be_clickable(
                        (By.XPATH, f"//*[contains(text(),'{institution}')]")
                    )
                )
                label.click()
                time.sleep(0.5)
                print(f"  Checked: {institution}")
            except Exception as e:
                print(f"  Could not check: {institution} — {e}")

        # Fill Certification Details (optional)
        self._fill(
            "input[name='certification_details']",
            data["certification_details"]
        )

        time.sleep(1)

        # Upload dummy document
        import os
        dummy_file = os.path.abspath("reports/dummy_document.png")
        try:
            file_input = self.driver.find_element(
                By.CSS_SELECTOR, "input[type='file']"
            )
            file_input.send_keys(dummy_file)
            print("  Document uploaded")
            time.sleep(2)
        except Exception as e:
            print(f"  File upload error: {e}")

        # Click Submit button
        submit_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='Submit']")
            )
        )
        submit_btn.click()
        time.sleep(3)

    def _fill(self, css_selector, value):
        try:
            el = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, css_selector))
            )
            el.clear()
            el.send_keys(value)
        except Exception:
            print(f"Field not found: {css_selector} — skipping")

    def is_signup_successful(self):
        time.sleep(3)
        current_url = self.driver.current_url
        self.driver.save_screenshot("reports/final_result.png")
        print(f"\nFinal URL: {current_url}")

        try:
            body_text = self.driver.find_element(By.TAG_NAME, "body").text
            success_keywords = [
                "Registration completed",
                "successfully",
                "Success",
                "completed",
                "thank you",
                "Thank you"
            ]
            for keyword in success_keywords:
                if keyword.lower() in body_text.lower():
                    print(f"  Success keyword found: '{keyword}'")
                    return True
        except Exception as e:
            print(f"  Error checking page text: {e}")

        if "/register" not in current_url:
            return True
        return False